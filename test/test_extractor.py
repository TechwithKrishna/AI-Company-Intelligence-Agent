
from extractor import extract_clean_text, process_pages


def test_extract_clean_text():
    html = """
    <html>
        <body>
            <h1>About Our Company</h1>
            <p>We build AI-powered software solutions.</p>
        </body>
    </html>
    """

    result = extract_clean_text(html)

    assert isinstance(result, str)
    assert "AI-powered software solutions" in result


def test_extract_empty_html():
    assert extract_clean_text("") == ""


def test_process_pages():
    pages = [
        {
            "url": "https://example.com/about",
            "html": """
            <html><body>
                <p>We provide data analytics solutions.</p>
            </body></html>
            """,
            "success": True
        },
        {
            "url": "https://example.com/error",
            "success": False
        }
    ]

    result = process_pages(pages)

    assert "Source URL: https://example.com/about" in result
    assert "data analytics solutions" in result
    assert "example.com/error" not in result
