from google import genai
from google.genai import types

client = genai.Client(api_key="AIzaSyAabbqPxhDt2x3aW-8WKlIH8Z5b712dGMQ")

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Explain how Gen AI works under 500 words to a 5 year old",
    config=types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(thinking_budget=0) # Disables thinking
    ),
)
print(response.text)
