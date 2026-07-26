def build_prompt(
    role,
    skills,
    job_description,
    retrieved_questions
):

    reference_questions = "\n".join(
        [f"- {q}" for q in retrieved_questions]
    )

    prompt = f"""
You are an experienced Technical Interviewer and Hiring Manager.

Your task is to generate NEW interview questions.

Candidate Information

Role:
{role}

Skills:
{skills}

Job Description:
{job_description}

Reference Questions:
{reference_questions}

Instructions:

1. Use the reference questions only as inspiration.
2. Do NOT copy them.
3. Generate completely new interview questions.
4. Mix technical and behavioral questions.
5. Questions should gradually increase in difficulty.
6. Focus on the required skills.
7. Return ONLY the numbered questions.
8. Generate exactly 5 questions.

Output Example:

1. ...
2. ...
3. ...
4. ...
5. ...
"""

    return prompt