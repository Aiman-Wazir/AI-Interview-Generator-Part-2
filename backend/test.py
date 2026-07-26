from model import InterviewGenerator

generator = InterviewGenerator()

questions = generator.retrieve_similar_questions(
    role="Machine Learning Engineer",
    skills="Python, TensorFlow, Deep Learning, NLP",
    job_description="Looking for an ML Engineer experienced in Python, Deep Learning, NLP and Computer Vision."
)

print("\nTop Retrieved Questions:\n")

for i, question in enumerate(questions["question"], start=1):
    print(f"{i}. {question}")