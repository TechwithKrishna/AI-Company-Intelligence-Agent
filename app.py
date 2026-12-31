
import asyncio
from pathlib import Path

from crawler import crawl_company
from extractor import process_pages
from llm_engine import extract_company_intelligence
from search import search_company_leadership
from utils import estimate_tokens, save_json


DOMAINS = [
    "postman.com",
    "supabase.com",
    "vapi.ai"
]


async def process_company(domain: str) -> dict:

    print("\n" + "=" * 60, flush=True)
    print(f"STARTING COMPANY RESEARCH: {domain}", flush=True)
    print("=" * 60, flush=True)

    try:
        # Step 1: Crawl website
        print(f"\n[1/5] Crawling {domain}...", flush=True)

        pages = await crawl_company(domain)

        successful_pages = [
            page for page in pages if page.get("success")
        ]

        if not successful_pages:
            raise Exception("Website crawling failed")

        print(
            f"Successfully collected {len(successful_pages)} pages.",
            flush=True
        )

        # Step 2: Extract website content
        print("\n[2/5] Extracting website content...", flush=True)

        content = process_pages(pages)

        if not content.strip():
            raise Exception("No useful website content found")

        print(f"Extracted {len(content)} characters.", flush=True)

        # Step 3: Search for leadership information
        print("\n[3/5] Searching for leadership information...", flush=True)

        search_results = search_company_leadership(domain)

        search_content = "\n".join(
            f"Title: {item.get('title')}\n"
            f"URL: {item.get('url')}\n"
            f"Details: {item.get('content')}"
            for item in search_results
        )

        final_content = content[:12000]

        if search_content:
            final_content += (
                "\n\nAdditional search results:\n"
                + search_content[:3000]
            )

        print(
            f"Found {len(search_results)} search results.",
            flush=True
        )

        # Step 4: Extract intelligence using Groq
        print("\n[4/5] Sending content to Groq AI...", flush=True)

        tokens = estimate_tokens(final_content)

        print(f"Estimated input tokens: {tokens}", flush=True)

        intelligence = extract_company_intelligence(
            domain=domain,
            content=final_content
        )

        result = intelligence.model_dump()

        result["pages_crawled"] = len(successful_pages)
        result["estimated_input_tokens"] = tokens
        result["search_results_found"] = len(search_results)

        print(f"\nSUCCESS: {domain}", flush=True)

        return result

    except Exception as error:

        print(f"\nERROR processing {domain}: {error}", flush=True)

        return {
            "domain": domain,
            "status": "failed",
            "error": str(error),
            "confidence_score": 0.0
        }


async def main():

    print("\n" + "=" * 60, flush=True)
    print("       AI COMPANY INTELLIGENCE AGENT", flush=True)
    print("       Powered by Groq + Playwright", flush=True)
    print("=" * 60, flush=True)

    results = []

    for index, domain in enumerate(DOMAINS, start=1):

        print(
            f"\nCompany {index}/{len(DOMAINS)}",
            flush=True
        )

        result = await process_company(domain)

        results.append(result)

    # Step 5: Save results
    print("\n[5/5] Saving intelligence report...", flush=True)

    output_directory = Path("output")
    output_directory.mkdir(parents=True, exist_ok=True)

    output_path = output_directory / "output.json"

    save_json(results, str(output_path))

    successful = sum(
        1 for item in results
        if item.get("status") == "success"
    )

    failed = len(results) - successful

    print("\n" + "=" * 60, flush=True)
    print("           PROCESSING COMPLETED", flush=True)
    print("=" * 60, flush=True)

    print(f"Total companies : {len(results)}", flush=True)
    print(f"Successful      : {successful}", flush=True)
    print(f"Failed          : {failed}", flush=True)

    print(f"\nOutput saved at: {output_path.resolve()}", flush=True)

    print("\nAI Company Intelligence Agent finished.", flush=True)


if __name__ == "__main__":

    try:
        asyncio.run(main())

    except KeyboardInterrupt:
        print("\nProcess stopped by user.")

    except Exception as error:
        print(f"\nApplication error: {error}")
