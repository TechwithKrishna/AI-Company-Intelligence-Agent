
from playwright.async_api import async_playwright, TimeoutError as PlaywrightTimeoutError


async def fetch_page(url: str) -> dict:
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)

        page = await browser.new_page(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36"
        )

        try:
            response = await page.goto(
                url,
                wait_until="domcontentloaded",
                timeout=45000
            )

            await page.wait_for_timeout(2000)

            title = await page.title()
            html = await page.content()

            return {
                "url": url,
                "title": title,
                "html": html,
                "status_code": response.status if response else None,
                "success": response.ok if response else False
            }

        except PlaywrightTimeoutError:
            return {
                "url": url,
                "error": "Page loading timeout",
                "success": False
            }

        except Exception as e:
            return {
                "url": url,
                "error": str(e),
                "success": False
            }

        finally:
            await browser.close()


