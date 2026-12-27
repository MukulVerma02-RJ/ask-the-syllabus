import os, re, time, requests, fitz, numpy as np
from rank_bm25 import BM25Okapi
URL = "http://localhost:11434/api/"
MODEL = os.getenv("MODEL", "qwen2.5:3b")
EMB = "nomic-embed-text"
NO = "Not in the document."

def post(path, body):
    r = requests.post(URL + path, json=body, timeout=600)
    r.raise_for_status()
    return r.json()

def embed(texts):
    v = np.array(post("embed", {"model": EMB, "input": texts})["embeddings"])
    return v / np.linalg.norm(v, axis=1, keepdims=True)

def tok(s):
    return re.findall(r"\w+", s.lower())

class Index:
    def __init__(self, pdf="doc.pdf", size=900, overlap=150):
        self.chunks = []
        for n, page in enumerate(fitz.open(pdf), 1):
            text = " ".join(page.get_text().split())
            for i in range(0, len(text), size - overlap):
                self.chunks.append((n, text[i:i + size]))
        if not self.chunks:
            raise ValueError("No text found. Use a PDF with selectable text, not a scan.")
        docs = ["search_document: " + c for _, c in self.chunks]
        self.vec = np.vstack([embed(docs[i:i + 32]) for i in range(0, len(docs), 32)])
        self.bm25 = BM25Okapi([tok(c) for _, c in self.chunks])

    def search(self, q, mode="hybrid", k=4):
        dense = self.vec @ embed(["search_query: " + q])[0]
        score = np.zeros(len(self.chunks))
        lists = [dense] + ([self.bm25.get_scores(tok(q))] if mode == "hybrid" else [])
        for s in lists:  # reciprocal rank fusion
            for rank, i in enumerate(np.argsort(s)[::-1]):
                score[i] += 1 / (60 + rank)
        return [self.chunks[i] for i in np.argsort(score)[::-1][:k]]

    def ask(self, q, mode="hybrid"):
        start = time.time()
        hits = self.search(q, mode)
        context = "\n\n".join(f"[page {p}] {c}" for p, c in hits)
        prompt = (f"Answer using only the passages below. Be brief and cite pages like [page 3]. "
                  f"If the answer is not in them, reply exactly: {NO}\n\n{context}\n\nQuestion: {q}")
        out = post("chat", {"model": MODEL, "stream": False, "options": {"temperature": 0, "num_ctx": 4096},
                            "messages": [{"role": "user", "content": prompt}]})
        return out["message"]["content"].strip(), hits, time.time() - start
