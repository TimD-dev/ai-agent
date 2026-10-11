import os
import argparse
import json
import sys

from dotenv import load_dotenv
from openai import OpenAI

from prompts import system_prompt
from call_functions import available_functions
from call_functions import call_function
from config import MAX_ITERS

def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help = "shows meta data")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("OPENROUTER_API_KEY environment variable not set")
    
    client = OpenAI(
        base_url= "https://openrouter.ai/api/v1",
        api_key = api_key,
    )
    messages = [
        
            {"role": "system",
            "content": system_prompt},

            {"role": "user",
            "content": args.user_prompt},

    ]
    generate_content(args, client, messages)
        
    
def generate_content(args, client: OpenAI, messages: list):
    for _ in range(MAX_ITERS): 
        response = client.chat.completions.create(
            model= "openrouter/free",
            messages=messages,
            tools=available_functions,
        )
        if args.verbose:
                print(f"User prompt:\n{args.user_prompt}") 
                print(f"Prompt tokens: {response.usage.prompt_tokens}")
                print(f"Response tokens: {response.usage.completion_tokens}")
                print(f"Model used: {response.model}")
        if not response.usage:
            raise RuntimeError("API response a is malformed")
        
        if not response.choices[0].message.tool_calls:
            print(f"Response:\n{response.choices[0].message.content}")
            return
        message = response.choices[0].message
        messages.append(message)
        for tool_call in response.choices[0].message.tool_calls:
            if tool_call.type != "function":
                continue
            result_message = call_function(tool_call, args.verbose)
            if not result_message["content"]:
                raise RuntimeError(f"Empty function response for {tool_call.function.name}")
            messages.append(result_message)
            if args.verbose:
                print(f"-> {result_message['content']}")
    print(f"Maximum iterations ({MAX_ITERS}) reached")
    sys.exit(1)
      
if __name__ == "__main__":
    main()
