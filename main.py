import os
from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

client = OpenAI(
    base_url= "https://openrouter.ai/api/v1",
    api_key = api_key,
)


prompt = [
        {
    "role": "user",
    "content": "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.",
        }
    ]


response = client.chat.completions.create(
  model = "openrouter/free",
  messages = prompt,
)


def main():
    if response.usage is not None:
        print(f"User prompt:\n{prompt[0]['content']}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")
        print(f"Response:\n{response.choices[0].message.content}")


if __name__ == "__main__":
    main()
