
from search import search_company_leadership

domain = "postman.com"

results = search_company_leadership(domain)

for result in results:
    print("\nTitle:", result["title"])
    print("URL:", result["url"])
    print("Content:", result["content"])
