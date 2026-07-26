from huggingface_hub import InferenceClient
from dotenv import load_dotenv
import os


load_dotenv(".env")

client = InferenceClient(
    api_key=os.getenv("HF_TOKEN")
)


def generate_questions(prompt):

    response = client.chat.completions.create(
    model="Qwen/Qwen3.6-35B-A3B",
messages=[
    {
        "role": "system",
        "content": "You are an interview question generator. Do NOT include reasoning. Do NOT think step-by-step. Only return final interview questions in numbered format."
    },
    {
        "role": "user",
        "content": "Generate three interview questions for a Python developer."
    }
],
    max_tokens=1500
)

    message = response.choices[0].message

    return message.content or message.reasoning_content


if __name__ == "__main__":
    result = generate_questions(
        "Generate 5 Python interview questions for a junior developer"
    )

    print(result)