import os
import pandas as pd
import torch

from sentence_transformers import SentenceTransformer, util

from config import (
    RESUME_DATASET,
    QUESTION_BANK,
    PREPARED_DATASET,
    EMBEDDING_FILE
)


class InterviewGenerator:

    def __init__(self):

        print("Loading datasets...")

        self.resume = pd.read_csv(RESUME_DATASET)
        self.prepared = pd.read_json(PREPARED_DATASET)
        self.question_bank = pd.read_csv(QUESTION_BANK)

        print("Loading embedding model...")

        self.embedder = SentenceTransformer("all-MiniLM-L6-v2")

        print("Removing duplicate questions...")

        self.unique_questions = (
            self.question_bank
            .drop_duplicates(subset=["question"])
            .reset_index(drop=True)
        )

        # Create or Load Embeddings
        if os.path.exists(EMBEDDING_FILE):

            print("Loading cached embeddings...")

            self.question_embeddings = torch.load(
                EMBEDDING_FILE,
                weights_only=False
            )

        else:

            print("Creating question embeddings...")

            self.question_embeddings = self.embedder.encode(
                self.unique_questions["question"].tolist(),
                convert_to_tensor=True,
                batch_size=32,
                show_progress_bar=True
            )

            torch.save(
                self.question_embeddings,
                EMBEDDING_FILE
            )

            print("Embeddings saved successfully.")

        print("System Ready!")

    def retrieve_similar_questions(
        self,
        role,
        skills,
        job_description,
        top_k=5
    ):

        search_text = f"""
Role:
{role}

Skills:
{skills}

Job Description:
{job_description}
"""

        query_embedding = self.embedder.encode(
            search_text,
            convert_to_tensor=True
        )

        scores = util.cos_sim(
            query_embedding,
            self.question_embeddings
        )[0]

        top_results = torch.topk(scores, k=top_k)

        retrieved_questions = self.unique_questions.iloc[
            top_results.indices.cpu().numpy()
        ]

        return retrieved_questions