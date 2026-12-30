
from schemas import CompanyIntelligence

sample = CompanyIntelligence(
    domain="example.com",
    company_overview="Example company builds software. It serves developers.",
    target_audience=["Developers"],
    contact_points=["support@example.com"],
    leadership=[],
    confidence_score=0.9,
    sources=["https://example.com"],
)

print(sample.model_dump_json(indent=4))
print("Schema validation successful!")
