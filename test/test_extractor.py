
import asyncio
from browser import fetch_page
from extractor import extract_clean_text


async def main():
    page = await fetch_page("https://postman.com")

    if page.get("success"):
        text = extract_clean_text(page["html"])

        print("Extracted text:")
        print(text[:2000])
        print("\nTotal characters:", len(text))
    else:
        print("Website could not be retrieved.")


asyncio.run(main())
