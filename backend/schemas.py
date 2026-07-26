from pydantic import BaseModel


class InterviewRequest(BaseModel):
    role: str
    skills: str
    job_description: str