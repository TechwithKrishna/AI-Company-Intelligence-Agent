
import trafilatura
from bs4 import BeautifulSoup


def extract_clean_text(html: str) -> str:
    if not html:
        return ""

    try:
        extracted = trafilatura.extract(
            html,
            include_links=True,
            include_tables=True,
            favor_recall=True
        )

        if extracted:
            return extracted[:12000]

        soup = BeautifulSoup(html, "html.parser")

        for tag in soup([
            "script", "style", "svg", "nav",
            "footer", "header", "noscript"
        ]):
            tag.decompose()

        return soup.get_text(
            separator="\n",
            strip=True
        )[:12000]

    except Exception as error:
        print(f"Text extraction error: {error}")
        return ""


def process_pages(pages: list[dict]) -> str:
    all_content = []

    for page in pages:
        if not page.get("success"):
            continue

        text = extract_clean_text(page.get("html", ""))

        if text:
            all_content.append(
                f"Source URL: {page['url']}\n{text}"
            )

    return "\n\n".join(all_content)
