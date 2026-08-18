"""
The RAG logic itself, with no knowledge of HTTP or UI -- this is what
"separating model logic from interfaces" (Topic 7) means in practice.
Both main.py (FastAPI) and ui.py (Gradio) import from here and nothing
else.
"""
import os
import re

# Must be set before importing torch/faiss/sentence-transformers: on Apple
# Silicon, running a SentenceTransformer and a transformers causal LM in
# the same process can otherwise crash with a duplicate-OpenMP segfault.
os.environ.setdefault("KMP_DUPLICATE_LIB_OK", "TRUE")
os.environ.setdefault("OMP_NUM_THREADS", "1")

import faiss
from sentence_transformers import SentenceTransformer
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL_ID = "Qwen/Qwen2.5-0.5B-Instruct"

KNOWLEDGE_BASE = """
# Remote Work Policy
Employees who have completed their 90-day probationary period are eligible to work remotely up to 3 days per week.
The company provides a laptop and a one-time $500 home office stipend for eligible remote workers.

# Expense Policy
Business travel, client meals (up to $75 per person), and approved software subscriptions are reimbursable.
Submit receipts within 30 days of the expense.

# Time Off Policy
Full-time employees accrue 20 days of paid annual leave per year.
Employees receive 10 paid sick days per year.
"""


class RAGEngine:
    """Loads models once and answers questions grounded in KNOWLEDGE_BASE."""

    def __init__(self):
        self.embedder = SentenceTransformer("all-MiniLM-L6-v2", device="cpu")
        self.tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)
        self.model = AutoModelForCausalLM.from_pretrained(MODEL_ID)

        self.chunks = [s.strip() for s in re.split(r"\n(?=#{1,2} )", KNOWLEDGE_BASE.strip()) if s.strip()]
        chunk_embeddings = self.embedder.encode(self.chunks, normalize_embeddings=True)
        self.index = faiss.IndexFlatIP(chunk_embeddings.shape[1])
        self.index.add(chunk_embeddings)

    def _chat(self, messages, max_new_tokens=150):
        prompt = self.tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
        inputs = self.tokenizer(prompt, return_tensors="pt")
        output = self.model.generate(**inputs, max_new_tokens=max_new_tokens, do_sample=False)
        return self.tokenizer.decode(output[0][inputs["input_ids"].shape[1]:], skip_special_tokens=True)

    def answer(self, question: str, k: int = 2) -> dict:
        if not question or not question.strip():
            raise ValueError("question must not be empty")

        query_embedding = self.embedder.encode([question], normalize_embeddings=True)
        scores, indices = self.index.search(query_embedding, k)
        retrieved = [self.chunks[i] for i in indices[0]]
        context = "\n\n".join(retrieved)

        prompt = (
            "Answer using ONLY the context. If it's not there, say 'I don't have that information.'\n\n"
            f"Context:\n{context}\n\nQuestion: {question}"
        )
        answer_text = self._chat([{"role": "user", "content": prompt}])

        return {"question": question, "answer": answer_text, "sources": [c.splitlines()[0] for c in retrieved]}
