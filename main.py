import os
import argparse

from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt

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
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        temperature=0,
    )
    if args.verbose:
            print(f"User prompt:\n{args.user_prompt}") 
            print(f"Prompt tokens: {response.usage.prompt_tokens}")
            print(f"Response tokens: {response.usage.completion_tokens}")
    if not response.usage:
        raise RuntimeError("API response a is malformed") # is args.user_prompt better or prompt[0]['content']?
    print(f"Response:\n{response.choices[0].message.content}")
      

if __name__ == "__main__":
    main()
