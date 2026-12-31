# AI Company Intelligence Agent

An AI-powered Python application that automatically crawls company websites, extracts relevant information, and generates structured company intelligence using an LLM.

## Features

- **Automated Web Crawling:** Uses Playwright to browse company websites.
- **Content Extraction:** Uses BeautifulSoup and Trafilatura to extract clean website content.
- **AI-Powered Analysis:** Uses Groq API for company intelligence extraction.
- **Structured Output:** Uses Pydantic for data validation.
- **Evidence Verification:** Validates leadership information against collected website content.
- **Error Handling:** Processes multiple companies independently.
- **JSON Export:** Saves structured results to `output/output.json`.

## Test Companies

The application is configured to process:

1. postman.com
2. supabase.com
3. vapi.ai

## Project Structure

```text
AI-Company-Intelligence-Agent/
│
├── app.py
├── browser.py
├── crawler.py
├── extractor.py
├── llm_engine.py
├── schemas.py
├── search.py
├── config.py
├── utils.py
│
├── tests/
│   ├── __init__.py
│   ├── test_groq.py
│   ├── test_crawler.py
│   ├── test_extractor.py
│   └── test_pipeline.py
│
├── output/
│   └── output.json
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Technology Stack

- Python
- Playwright
- BeautifulSoup
- Trafilatura
- Groq API
- Pydantic
- python-dotenv

## Setup Instructions

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI-Company-Intelligence-Agent
```

### 2. Create a virtual environment

```bash
uv venv
```

### 3. Install dependencies

```bash
uv pip install -r requirements.txt
```

### 4. Install Playwright Chromium

```bash
uv run playwright install chromium
```

### 5. Configure environment variables

Copy `.env.example` to `.env` and add your Groq API key.

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b
```

Never commit your `.env` file or expose API keys.

### 6. Run the application

```bash
uv run python -u app.py
```

## Output

The application generates structured company intelligence in:

```text
output/output.json
```

The output includes:

- Company overview
- Target audience
- Public contact information
- Leadership information with supporting evidence
- Confidence score
- Source URLs
- Processing status
- Pages crawled
- Estimated input tokens

Information is included only when supported by the collected evidence. Some fields may be empty when the information is not publicly available or cannot be verified.

## Architecture

1. Accept company domains.
2. Crawl company homepages and relevant internal pages.
3. Extract and clean website content.
4. Send collected content to Groq for structured extraction.
5. Validate the response using Pydantic.
6. Verify leadership evidence against collected content.
7. Save the results as JSON.

## Notes

- Tavily search integration is currently disabled because the free API credits were exhausted.
- The application uses website crawling as its primary information source.
- Extraction quality depends on publicly available website content.
- API usage is subject to the configured Groq model's rate and token limits.

## License

This project was developed as part of a technical assignment.
