
# AI Company Intelligence Agent

An autonomous Python-based company intelligence agent that crawls public company websites, extracts relevant information, and uses an LLM to generate structured business intelligence.

## Features

- Automated website browsing using Playwright.
- Dynamic JavaScript-rendered content retrieval.
- Automatic discovery of relevant company pages.
- Clean text extraction using BeautifulSoup and Trafilatura.
- LLM-powered company intelligence extraction.
- Structured output validation using Pydantic.
- Public leadership and LinkedIn discovery using Tavily.
- Error handling for failed websites and timeouts.
- JSON output generation.
- Token usage estimation and API cost tracking support.

## Target Companies

The project is tested against:

1. https://www.postman.com
2. https://supabase.com
3. https://vapi.ai

## Project Structure

```text
AI-Company-Intelligence-Agent/
│
├── app.py
├── config.py
├── browser.py
├── crawler.py
├── extractor.py
├── llm_engine.py
├── schemas.py
├── search.py
├── utils.py
│
├── output/
│   └── output.json
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Requirements

- Python 3.12 or 3.13 recommended.
- Ollama is NOT required when using Gemini.
- Google Gemini API key.
- Tavily API key.
- Internet connection.
- Playwright Chromium browser.

## Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI-Company-Intelligence-Agent
```

### 2. Create virtual environment

```bash
python -m venv venv
```

Activate on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

Alternatively, using uv:

```bash
uv pip install -r requirements.txt --link-mode=copy
```

### 4. Install Playwright browser

```bash
playwright install chromium
```

## Environment Configuration

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=your_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key
GEMINI_MODEL=gemini-2.5-flash
```

Get API keys:

- Gemini: https://aistudio.google.com/apikey
- Tavily: https://app.tavily.com/home

Never share or upload your actual API keys.

## Run the Project

Execute:

```bash
python app.py
```

The agent automatically processes all three target companies.

## Sample Output

The generated intelligence is saved in:

```text
output/output.json
```

Each company record contains:

- Domain
- Company overview
- Target audience / ICP
- Public contact emails
- Leadership names and roles
- LinkedIn profile URLs
- Confidence score
- Supporting source URLs
- Processing status

## Error Handling

The agent handles:

- Website connection failures.
- Page loading timeouts.
- Missing website information.
- Failed search requests.
- LLM extraction errors.
- Invalid structured responses.

One failed company does not stop the remaining companies from being processed.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Playwright | Browser automation |
| BeautifulSoup | HTML parsing |
| Trafilatura | Clean text extraction |
| Gemini | LLM intelligence extraction |
| Pydantic | Structured validation |
| Tavily | Web search integration |
| JSON | Output storage |

## Future Improvements

- LangGraph-based autonomous navigation.
- Leadership verification.
- Advanced token and API cost tracking.
- Parallel website crawling.
- CSV export.
- Web dashboard for company intelligence.

## Author

Your Name

## License

This project is developed as part of a technical assignment.
