import os 
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import system_prompt
from call_functions import available_functions, call_function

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

for _ in range(20):
    response = client.models.generate_content(model='gemini-2.5-flash-lite', contents= messages, config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt, temperature=0))

    if response.candidates:
        for message in response.candidates:
            messages.append(message.content)

    metadata = response.usage_metadata

    if metadata is None:    
        raise RuntimeError("Failed to fetch usage_metadata!!!")

    if args.verbose:
        print(f'User prompt: {user_prompt}')
        print(f'Prompt tokens: {metadata.prompt_token_count}')
        print(f'Response tokens: {metadata.candidates_token_count}')

    if response.function_calls:
        function_results = []
        for function_call in response.function_calls:
            function_call_result = call_function(function_call, args.verbose)
            if not function_call_result.parts:
                raise Exception("Function call returned no parts")
            
            if function_call_result.parts[0].function_response is None:
                raise Exception("Function call returned no function_response")
                
            if function_call_result.parts[0].function_response.response is None:
                raise Exception("Function call returned no response")

            function_results.append(function_call_result.parts[0])

            if args.verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")
        
        messages.append(types.Content(role="user", parts=function_results))

    else:
        print(response.text)
        break
else:
    print("Agent failed to complete the task within the maximum number of iterations.")
    sys.exit(1)


