from pathlib import Path
from dotenv import load_dotenv
import os

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

DATA_DIR = BASE_DIR / "data"

RESUME_DATASET = DATA_DIR / "cleaned_resume_dataset.csv"
QUESTION_BANK = DATA_DIR / "question_bank.csv"
PREPARED_DATASET = DATA_DIR / "prepared_dataset 1.json"

EMBEDDING_FILE = BASE_DIR / "models" / "question_embeddings.pt"

HF_TOKEN = os.getenv("HF_TOKEN")