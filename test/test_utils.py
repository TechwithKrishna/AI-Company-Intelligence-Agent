
from utils import (
    estimate_tokens,
    calculate_confidence,
    estimate_api_cost
)

text = "This is a company intelligence extraction test."

print("Estimated tokens:", estimate_tokens(text))

sample = {
    "company_overview": "A software company.",
    "target_audience": ["Developers"],
    "contact_points": [],
    "leadership": [],
    "sources": ["https://example.com"]
}

print("Confidence:", calculate_confidence(sample))

print(
    "Estimated cost:",
    estimate_api_cost(1000, 500)
)
