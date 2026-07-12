import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv('GEMINI_API_KEY')
print(f'API Key configured: {bool(api_key)}')
print(f'API Key starts with: {api_key[:20] if api_key else "None"}...')

try:
    genai.configure(api_key=api_key)
    models = genai.list_models()
    print('\nAvailable models:')
    for model in models:
        print(f'  - {model.name}')
except Exception as e:
    print(f'Error: {type(e).__name__} - {e}')
