
from llm_engine import extract_company_intelligence

sample_content = """
Postman is an API platform used by developers
to design, test, document and collaborate on APIs.

It provides tools for API development and testing.
Its audience includes developers and engineering teams.

Contact: support@postman.com
"""

result = extract_company_intelligence(
    domain="postman.com",
    content=sample_content
)

print("\nGROQ EXTRACTION SUCCESSFUL")
print(result.model_dump_json(indent=4))
