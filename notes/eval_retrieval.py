"""Measure retrieval: recall@k over a golden set.

For each golden question: embed it, rank all chunks by score (step ④), and find the
rank of the first chunk that contains the question's evidence phrase.
recall@k = the fraction of questions whose evidence appears in the top k.

Generation (Claude) is never called: this measures retrieval only.

Run from notes/:
    uv run --with openai --with pypdf --with numpy --with python-dotenv python eval_retrieval.py
    ... python eval_retrieval.py my_golden.json      # use a different golden set
"""

import json
import re
import sys
from pathlib import Path

import numpy as np

import rag_v1

KS = (1, 3, 5)


def normalize(text):
    """Lowercase, undo PDF ligatures (ﬁ → fi) and collapse whitespace, so matching ignores formatting."""
    text = text.replace("ﬁ", "fi").replace("ﬂ", "fl")
    return re.sub(r"\s+", " ", text).lower()


def first_hit_rank(ranked_ids, norm_chunks, evidence):
    """1-based rank of the first chunk in `ranked_ids` that contains `evidence`."""
    ev = normalize(evidence)
    for rank, i in enumerate(ranked_ids, start=1):
        if ev in norm_chunks[i]:
            return rank
    raise ValueError(f"evidence not in any chunk: {evidence!r}")


def recall_at_k(ranks, k):
    """Fraction of questions whose evidence showed up within the top k."""
    return sum(r <= k for r in ranks) / len(ranks)


def main():
    golden_path = Path(sys.argv[1]) if len(sys.argv) > 1 else rag_v1.HERE / "golden_v1.json"
    golden = json.loads(golden_path.read_text())

    chunks, vectors = rag_v1.build_index()  # ingest: cached after the first run
    norm_chunks = [normalize(str(c)) for c in chunks]

    # A golden item whose evidence is nowhere in the corpus is a bug in the golden set, not in retrieval.
    missing = [g["evidence"] for g in golden if not any(normalize(g["evidence"]) in c for c in norm_chunks)]
    if missing:
        sys.exit("Fix the golden set. Evidence not found in any chunk:\n  " + "\n  ".join(missing))

    questions = [g["question"] for g in golden]
    q_vectors = rag_v1.embed(questions)  # one API call for all questions
    scores = q_vectors @ vectors.T  # (n_questions, n_chunks): one row of chunk scores per question
    rankings = np.argsort(-scores, axis=1)  # each row: chunk ids, best first

    ranks = [first_hit_rank(row, norm_chunks, g["evidence"]) for row, g in zip(rankings, golden)]

    print(f"{'rank':>4}  question")
    for rank, q in zip(ranks, questions):
        flag = "" if rank <= 3 else "   ← miss @3"
        print(f"{rank:>4}  {q}{flag}")

    print(f"\n{len(golden)} questions · {len(chunks)} chunks · chunk size {rag_v1.CHUNK_WORDS} words")
    for k in KS:
        print(f"recall@{k}: {recall_at_k(ranks, k):.2f}")


if __name__ == "__main__":
    main()
