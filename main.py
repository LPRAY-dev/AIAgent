import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key == None:
    raise RuntimeError(f"Error: missing API key")

client = genai.Client(api_key=api_key)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

if args.verbose == True:
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
else:
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=messages,
    config=types.GenerateContentConfig(
        tools=[available_functions], system_instruction=system_prompt),
)

if response.usage_metadata == None:
    raise RuntimeError(f"Error: API request failure")

user_prompt = args.user_prompt
prompt_token = response.usage_metadata.prompt_token_count
response_token = response.usage_metadata.candidates_token_count

if args.verbose == True:
    print(f"User prompt: {user_prompt}")
    print(f"Prompt tokens: {prompt_token}")
    print(f"Response tokens: {response_token}")

    if response.function_calls is not None:
        for function_call in response.function_calls:
            function_call_result = call_function(function_call, verbose=args.verbose)

            if not function_call_result.parts:
                raise RuntimeError("Function call returned no parts")

            part = function_call_result.parts[0]

            if part.function_response is None:
                raise RuntimeError("Function call returned no function_response")

            if part.function_response.response is None:
                raise RuntimeError("Function call returned no response data")

            print(f"-> {part.function_response.response}")
    else:
        print(response.text)

else:
    if response.function_calls is not None:
        for function_call in response.function_calls:
            function_call_result = call_function(function_call, verbose=args.verbose)

            if not function_call_result.parts:
                raise RuntimeError("Function call returned no parts")

            part = function_call_result.parts[0]

            if part.function_response is None:
                raise RuntimeError("Function call returned no function_response")

            if part.function_response.response is None:
                raise RuntimeError("Function call returned no response data")

    else:
        print(response.text)