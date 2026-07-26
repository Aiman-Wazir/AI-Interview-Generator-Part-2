import os
from dotenv import load_dotenv
from huggingface_hub import InferenceClient

load_dotenv(".env")

client = InferenceClient(
    api_key=os.getenv("HF_TOKEN")
)

response = client.chat.completions.create(
    model="Qwen/Qwen3.6-35B-A3B",
    messages=[
        {
            "role": "user",
            "content": "Generate three interview questions for a Python developer."
        }
    ],
    max_tokens=300
)

print(response)