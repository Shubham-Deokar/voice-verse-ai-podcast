import fitz  # PyMuPDF
from docx import Document
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

embedder = SentenceTransformer("all-MiniLM-L6-v2")

def extract_text(file_path):
    if file_path.endswith(".pdf"):
        doc = fitz.open(file_path)
        return " ".join(page.get_text() for page in doc)
    elif file_path.endswith(".docx"):
        doc = Document(file_path)
        return " ".join(p.text for p in doc.paragraphs)
    else:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()

def chunk_text(text, chunk_size=500, overlap=50):
    words = text.split()
    chunks = []
    i = 0
    while i < len(words):
        chunk = " ".join(words[i:i+chunk_size])
        chunks.append(chunk)
        i += chunk_size - overlap
    return chunks

def build_index(text):
    chunks = chunk_text(text)
    embeddings = embedder.encode(chunks)
    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(np.array(embeddings))
    return index, chunks

def retrieve(query, index, chunks, top_k=None):
    # Dynamically scale top_k based on document size
    total_chunks = len(chunks)

    if top_k is None:
        if total_chunks <= 10:
            top_k = 5          # small doc: ~4 pages
        elif total_chunks <= 30:
            top_k = 10         # medium doc: ~10 pages
        elif total_chunks <= 60:
            top_k = 16         # large doc: ~20 pages
        else:
            top_k = 20         # very large doc: 30+ pages

    # Never retrieve more chunks than exist
    top_k = min(top_k, total_chunks)

    query_vec = embedder.encode([query])
    _, indices = index.search(np.array(query_vec), top_k)
    return " ".join([chunks[i] for i in indices[0]])