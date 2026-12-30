from config import GEMINI_API_KEY, TAVILY_API_KEY

print("Gemini API:", "Configured" if GEMINI_API_KEY else "Missing")
print("Tavily API:", "Configured" if TAVILY_API_KEY else "Missing")