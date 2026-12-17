import json
from call_function import call_function
from call_function import available_functions
from prompts import system_prompt
import argparse
parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
parser.add_argument("user_prompt", type=str, help="User prompt")
args = parser.parse_args()

import os
from dotenv import load_dotenv

messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": args.user_prompt},
]

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

from openai import OpenAI
if api_key is None:
    raise RuntimeError("OPENROUTER_API_KEY environment variable not found")
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

for i in range(20):
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,

    )
    
    if response.usage is None:
        raise RuntimeError("API request failed: response usage metadata is missing")

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")
    message = response.choices[0].message
    messages.append(message)
    if not message.tool_calls:
        print("Final response:")
        print(message.content)
        break
    if message.tool_calls:
        for tool_call in message.tool_calls:
            result_message = call_function(tool_call, verbose=args.verbose)
            if not result_message.get("content"):
                raise RuntimeError("Empty tool response content")
            if args.verbose:
                print(f"-> {result_message['content']}")
        messages.append(result_message)
else:
    print("Error: Maximum iterations reached without a final response.")
    sys.exit(1)

def main():
    print("Hello from d-force!")


if __name__ == "__main__":
    main()
