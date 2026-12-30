
import asyncio
from urllib.parse import urljoin, urlparse, urldefrag

from bs4 import BeautifulSoup
from browser import fetch_page


IMPORTANT_KEYWORDS = [
    "about",
    "company",
    "team",
    "leadership",
    "contact",
    "pricing",
    "careers",
    "founders"
]


def discover_links(html: str, base_url: str) -> list[str]:
    soup = BeautifulSoup(html, "html.parser")
    base_domain = urlparse(base_url).netloc

    discovered = []

    for link in soup.find_all("a", href=True):
        url = urljoin(base_url, link["href"])
        url, _ = urldefrag(url)

        parsed = urlparse(url)

        if parsed.scheme not in ("http", "https"):
            continue

        if parsed.netloc != base_domain:
            continue

        if any(keyword in url.lower() for keyword in IMPORTANT_KEYWORDS):
            discovered.append(url)

    return list(dict.fromkeys(discovered))


async def crawl_company(domain: str, max_pages: int = 6) -> list[dict]:
    homepage = f"https://{domain}"
    visited = set()
    results = []

    try:
        print(f"\nCrawling: {domain}")

        home = await fetch_page(homepage)

        if not home.get("success"):
            print(f"Homepage failed: {domain}")
            return [{
                "url": homepage,
                "success": False,
                "error": home.get("error", "Homepage unavailable")
            }]

        visited.add(homepage)
        results.append(home)

        links = discover_links(home.get("html", ""), homepage)

        for url in links:
            if len(results) >= max_pages:
                break

            if url in visited:
                continue

            visited.add(url)

            try:
                page = await fetch_page(url)
                results.append(page)
                print(f"Processed: {url}")

            except Exception as error:
                results.append({
                    "url": url,
                    "success": False,
                    "error": str(error)
                })

        print(f"Total pages collected: {len(results)}")

    except Exception as error:
        print(f"Crawling error for {domain}: {error}")

    return results


async def main():
    domains = [
        "postman.com",
        "supabase.com",
        "vapi.ai"
    ]

    for domain in domains:
        pages = await crawl_company(domain)
        print(f"{domain}: {len(pages)} pages collected")


if __name__ == "__main__":
    asyncio.run(main())
