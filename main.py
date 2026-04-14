import os 
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import system_prompt

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key is None:
    raise RuntimeError("Api key found!!!")

client = genai.Client(api_key = api_key)

parser = argparse.ArgumentParser(description='Chatbot')
parser.add_argument("user_prompt", type=str, help='User Prompt')

parser.add_argument('--verbose', action='store_true', help='Enable verbose output')
args = parser.parse_args()

user_prompt = args.user_prompt 

messages = [types.Content(role="user", parts=[types.Part(text = user_prompt)])]
response = client.models.generate_content(model='gemini-2.5-flash', contents= messages, config=types.GenerateContentConfig(system_instruction=system_prompt, temperature=0))

metadata = response.usage_metadata

if metadata is None:    
    raise RuntimeError("Failed to fetch usage_metadata!!!")

if args.verbose:
    print(f'User prompt: {user_prompt}')
    print(f'Prompt tokens: {metadata.prompt_token_count}')
    print(f'Response tokens: {metadata.candidates_token_count}')

print(response.text)
