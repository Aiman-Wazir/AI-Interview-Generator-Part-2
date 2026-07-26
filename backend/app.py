from fastapi import FastAPI
from model import InterviewGenerator
from schemas import InterviewRequest
from fastapi.middleware.cors import CORSMiddleware
from prompt_builder import build_prompt
from llama_service import generate_questions
app = FastAPI(
    title="AI Interview Generator API",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # Later we'll restrict this
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

generator = InterviewGenerator()


@app.get("/")
def home():
    return {
        "message": "AI Interview Generator API is running!"
    }


@app.post("/generate")
def generate_questions_api(request: InterviewRequest):

    results = generator.retrieve_similar_questions(
        request.role,
        request.skills,
        request.job_description
    )

    retrieved = results["question"].tolist()

    prompt = build_prompt(
        request.role,
        request.skills,
        request.job_description,
        retrieved
    )

    answer = generate_questions(prompt)

    return {
        "status": "success",
        "generated_questions": answer,
        "reference_questions": retrieved
    }