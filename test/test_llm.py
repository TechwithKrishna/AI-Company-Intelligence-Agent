
import asyncio
from browser import fetch_page
from extractor import extract_clean_text
from llm_engine import extract_company_intelligence


async def main():
    domain = "postman.com"

    page = await fetch_page(f"https://{domain}")

    if not page.get("success"):
        print("Website retrieval failed.")
        return

    content = extract_clean_text(page["html"])

    result = extract_company_intelligence(
        domain,
        content
    )

    print(result.model_dump_json(indent=4))


asyncio.run(main())
