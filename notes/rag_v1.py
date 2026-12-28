"""v1 RAG over the original RAG paper.

INGEST (once):        ① load  →  ② chunk  →  ③ embed + store
QUERY (each question): ④ retrieve top-k  →  ⑤ augment  →  ⑥ generate

Run one step at a time to check each lesson checkpoint:
    python rag_v1.py --step 1
    python rag_v1.py --step 2
    python rag_v1.py --step 3        # first API call (OpenAI), then cached
    python rag_v1.py --step 4 "Which Wikipedia dump does RAG use?"
    python rag_v1.py --step 5 "Which Wikipedia dump does RAG use?"

Or run the whole loop (all six steps):
    python rag_v1.py "Which Wikipedia dump does RAG use?"

Prefix every command with:
    uv run --with openai --with anthropic --with pypdf --with numpy --with python-dotenv
"""

import argparse
from pathlib import Path

import numpy as np
from dotenv import load_dotenv
from Pypdf import PdfReader

load_dotenv()  # finds the repo-root .env (OPENAI_API_KEY, ANTHROPIC_API_KEY)

HERE = Path(__file__).parent
PDF = HERE / "data" / "rag-paper.pdf"
CACHE = HERE / "data" / "rag-paper.npz"
# so above here is just a qol where u can run the python file from anywhere in the terminal

EMBED_MODEL = "text-embedding-3-small"
MODEL = "claude-haiku-5-5"
CHUNK_WORDS = 200  # words per chunk
OVERLAP = 40  # words shared by neighbouring chunks
TOP_K = 3  # how many chunks go into the prompt
REMOVE_REFERENCES = True

SYSTEM = """You answer questions using only the numbered context passages from a research paper.
Cite the passages you used like [1] or [2].
If the passages do not contain the answer, reply exactly:
"I don't know based on the provided paper." Do not use outside knowledge."""

# is triple uotes a doctring ?
# no its a multiline string because it is asigned to the variable

# ── INGEST ──────────────────────────────────────────────────────────────


def load_text(path):
    """① Load: PDF → one long string of text."""
    text = "\n".join(page.extract_text() for page in PdfReader(path).pages)
    if REMOVE_REFERENCES:
        start = text.find("References\n[1]")
        end = text.find("Appendices for")
        text = text[:start] + text[end:]
    return text


def chunk_words(text, size=CHUNK_WORDS, overlap=OVERLAP):
    """② Chunk: text → list of `size`-word pieces, each starting `size - overlap` words after the last."""
    words = text.split()
    step = size - overlap
    return [" ".join(words[i : i + size]) for i in range(0, len(words) - overlap, step)]


def embed(texts):
    """Turn a list of texts into a (len(texts), 1536) array, one row per text.

    Used at ingest (all chunks) and at query time (the question).
    """
    from openai import OpenAI  # imported here so steps 1–2 run without an API key

    resp = OpenAI().embeddings.create(model=EMBED_MODEL, input=texts)
    return np.array([d.embedding for d in resp.data])


def build_index():
    """③ Embed + store: the whole ingest phase. Calls the API once, then reuses the cache."""
    if CACHE.exists():
        data = np.load(CACHE)
        return list(data["chunks"]), data["vectors"]
    chunks = chunk_words(load_text(PDF))
    vectors = embed(chunks)  # row i is the embedding of chunks[i]
    np.savez(CACHE, chunks=np.array(chunks), vectors=vectors)  # store text AND vectors
    return chunks, vectors


# ── QUERY ───────────────────────────────────────────────────────────────


def retrieve(question, chunks, vectors, k=TOP_K):
    """④ Retrieve: the k chunks most similar to the question, as (score, text) pairs."""
    q = embed([question])[0]
    scores = vectors @ q  # unit-length vectors, so dot product == cosine
    top = np.argsort(scores)[::-1][:k]
    return [(float(scores[i]), str(chunks[i])) for i in top]


def build_prompt(question, hits):
    """⑤ Augment: the query plus the TEXT of the top-k chunks, numbered for citation."""
    context = "\n\n".join(f"[{n}] {text}" for n, (_, text) in enumerate(hits, start=1))
    return f"<context>\n{context}\n</context>\n\nQuestion: {question}"


def generate(question, hits):
    """⑥ Generate: Claude answers from the prompt, following the SYSTEM rules."""
    from anthropic import Anthropic

    msg = Anthropic().messages.create(
        model=MODEL,
        max_tokens=500,
        system=SYSTEM,
        messages=[{"role": "user", "content": build_prompt(question, hits)}],
    )
    return msg.content[0].text


# ── RUN ─────────────────────────────────────────────────────────────────


def show_hits(hits):
    for n, (score, text) in enumerate(hits, start=1):
        print(f"[{n}] {score:.3f}  {text[:90]}...")


def main():
    parser = argparse.ArgumentParser(description="v1 RAG over the RAG paper")
    parser.add_argument("question", nargs="*", help="your question")
    parser.add_argument(
        "--step", type=int, choices=range(1, 7), help="stop after this step"
    )
    args = parser.parse_args()
    question = " ".join(args.question) or "Which Wikipedia dump does RAG use?"
    step = args.step or 6

    if step == 1:
        text = load_text(PDF)
        print(f"pages: {len(PdfReader(PDF).pages)}   characters: {len(text):,}")
        print("─" * 60)
        print(text[:600])
        return

    if step == 2:
        chunks = chunk_words(load_text(PDF))
        print(f"chunks: {len(chunks)}   words in last chunk: {len(chunks[-1].split())}")
        print("─" * 60)
        print("chunk 0 ends with:  ...", " ".join(chunks[0].split()[-40:]))
        print("chunk 1 starts with:", " ".join(chunks[1].split()[:40]), "...")
        return

    chunks, vectors = build_index()
    if step == 3:
        print(f"vectors.shape: {vectors.shape}")
        print(f"length of vector 0: {np.linalg.norm(vectors[0]):.4f}")
        return

    hits = retrieve(question, chunks, vectors)
    print(f"Question: {question}\n")
    show_hits(hits)
    if step == 4:
        return

    if step == 5:
        print("\n" + "─" * 60 + "\nSYSTEM:\n" + SYSTEM)
        print("─" * 60 + "\nUSER:\n" + build_prompt(question, hits))
        return

    print("\n" + generate(question, hits))


if __name__ == "__main__":
    main()
