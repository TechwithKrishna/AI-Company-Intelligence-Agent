
from tavily import TavilyClient
from config import TAVILY_API_KEY


def search_company_leadership(domain: str) -> list[dict]:

    if not TAVILY_API_KEY:
        print("Tavily API key missing. Skipping search.")
        return []

    try:
        client = TavilyClient(api_key=TAVILY_API_KEY)

        queries = [
            f"site:{domain} founders CEO CTO leadership team",
            f"{domain} company founders CEO CTO executive leadership",
            f"site:linkedin.com/in/ {domain} founder CEO CTO"
        ]

        all_results = []

        for query in queries:
            print(f"Searching: {query}")

            response = client.search(
                query=query,
                search_depth="advanced",
                max_results=5,
                include_answer=False
            )

            for item in response.get("results", []):

                url = item.get("url", "")

                if not url:
                    continue

                all_results.append({
                    "title": item.get("title", ""),
                    "url": url,
                    "content": item.get("content", "")
                })

        # Remove duplicate URLs while preserving order.
        unique_results = {}

        for item in all_results:
            unique_results.setdefault(item["url"], item)

        results = list(unique_results.values())

        print(
            f"Leadership search completed: "
            f"{len(results)} unique results."
        )

        return results

    except Exception as error:
        print(f"Leadership search failed for {domain}: {error}")
        return []
