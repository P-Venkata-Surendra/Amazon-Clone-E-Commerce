import os
from openai import OpenAI

api_key = os.environ.get("OPENAI_API_KEY")

if not api_key:
    print("OPENAI_API_KEY was not found.")
    exit()

client = OpenAI(
    api_key=api_key
)

response = client.responses.create(
    model="gpt-5.5",
    input="Say hello to my Amazon Clone application in one sentence."
)

print("AI Response:")
print(response.output_text)