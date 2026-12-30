
import json


def estimate_tokens(text: str) -> int:
    """Approximate token count."""
    return len(text) // 4


def calculate_confidence(data: dict) -> float:
    """Estimate extraction completeness."""

    checks = [
        bool(data.get("company_overview")),
        bool(data.get("target_audience")),
        bool(data.get("contact_points")),
        bool(data.get("leadership")),
        bool(data.get("sources"))
    ]

    score = sum(checks) / len(checks)

    return round(score, 2)


def estimate_api_cost(
    input_tokens: int,
    output_tokens: int,
    input_price_per_million: float = 0,
    output_price_per_million: float = 0
) -> float:

    cost = (
        input_tokens * input_price_per_million
        + output_tokens * output_price_per_million
    ) / 1_000_000

    return round(cost, 6)


def save_json(data: list, filepath: str):
    """Save company intelligence to JSON."""

    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    print(f"Output saved: {filepath}")
