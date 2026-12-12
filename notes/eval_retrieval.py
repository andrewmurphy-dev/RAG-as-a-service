import json
import re

import numpy as np

import rag_v1


def clean(text):
    text = text.replace("ﬁ", "fi").replace("ﬂ", "fl")
    text = re.sub(r"\s+", " ", text)
    return text.lower()


golden = json.load(open(rag_v1.HERE / "golden_v1.json"))

questions = []
evidence_phrases = []
for item in golden:
    questions.append(item["question"])
    evidence_phrases.append(item["evidence"])

chunks, vectors = rag_v1.build_index()

clean_chunks = []
for chunk in chunks:
    clean_chunks.append(clean(str(chunk)))

for phrase in evidence_phrases:
    found = False
    for chunk in clean_chunks:
        if clean(phrase) in chunk:
            found = True
    if not found:
        raise SystemExit(f"Fix golden_v1.json. Not in the paper: {phrase}")

question_vectors = rag_v1.embed(questions)

ranks = []
for i in range(len(questions)):
    question_vector = question_vectors[i]
    phrase = evidence_phrases[i]

    scores = vectors @ question_vector
    best_first = np.argsort(scores)[::-1]

    rank = 1
    for chunk_number in best_first:
        if clean(phrase) in clean_chunks[chunk_number]:
            ranks.append(rank)
            break
        rank = rank + 1

print("rank  question")
for i in range(len(questions)):
    if ranks[i] <= 3:
        print(f"{ranks[i]:>4}  {questions[i]}")
    else:
        print(f"{ranks[i]:>4}  {questions[i]}   <- miss @3")

print()
print(f"{len(questions)} questions, {len(chunks)} chunks")
for k in [1, 3, 5]:
    hits = 0
    for rank in ranks:
        if rank <= k:
            hits = hits + 1
    recall = hits / len(questions)
    print(f"recall@{k}: {recall:.2f}")
