import fitz  # PyMuPDF
from docx import Document
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import requests
from bs4 import BeautifulSoup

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

# NEW — add this function
def extract_from_url(url):
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, timeout=10, headers=headers)
        soup = BeautifulSoup(response.content, "html.parser")
        for tag in soup(["script", "style", "nav", "footer", "header"]):
            tag.decompose()
        text = soup.get_text(separator=" ", strip=True)
        return text[:15000]  # cap to avoid token overflow
    except Exception as e:
        raise ValueError(f"Could not fetch URL: {str(e)}")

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

def retrieve(query, index, chunks, top_k=None, max_chars=6000):
    total_chunks = len(chunks)

    if top_k is None:
        if total_chunks <= 10:
            top_k = 5
        elif total_chunks <= 30:
            top_k = 10
        elif total_chunks <= 60:
            top_k = 16
        else:
            top_k = 20

    top_k = min(top_k, total_chunks)

    query_vec = embedder.encode([query])
    _, indices = index.search(np.array(query_vec), top_k)

    context_parts = []
    total_chars = 0
    for i in indices[0]:
        chunk = chunks[i]
        if total_chars + len(chunk) > max_chars:
            break
        context_parts.append(chunk)
        total_chars += len(chunk)

    return " ".join(context_parts)