import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

print("List of available models for your key:")
print("----------------------------------------")
for m in genai.list_models():
    if 'generateContent' in m.supported_generation_methods:
        print(m.name)