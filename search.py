
from tavily import TavilyClient
from config import TAVILY_API_KEY


def search_company_leadership(domain: str) -> list[dict]:
    if not TAVILY_API_KEY:
        print("Tavily API key missing. Skipping search.")
        return []

    try:
        client = TavilyClient(api_key=TAVILY_API_KEY)

        response = client.search(
            query=f"site:linkedin.com/in/ founder OR CEO of {domain}",
            search_depth="basic",
            max_results=5
        )

        results = []

        for item in response.get("results", []):
            results.append({
                "title": item.get("title"),
                "url": item.get("url"),
                "content": item.get("content")
            })

        return results

    except Exception as error:
        print(f"Search failed for {domain}: {error}")
        return []
