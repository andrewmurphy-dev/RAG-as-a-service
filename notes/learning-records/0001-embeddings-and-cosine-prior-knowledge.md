# Already understands embeddings, cosine similarity and the ingest-vs-query split

Before the first lesson, the user's own notes and `embed.py` showed they can embed texts with `text-embedding-3-small`, compute cosine similarity in NumPy, and rank texts against a query. They also know that documents are embedded once and stored, while queries are embedded fresh each time. Lessons can start from the full retrieve → augment → generate loop and don't need to re-teach what an embedding is.

**Evidence**: `notes/understanding_rag.txt` and a working `notes/embed.py`, both from 2026-11-29.

**Implications**: Two small gaps to fix in lesson 1:
- Their notes say "0 = different direction". Cosine 0 means perpendicular, which in practice means unrelated, and −1 means opposite.
- They don't yet know that OpenAI vectors are unit length, so a dot product gives the same ranking as cosine.

The user hasn't chunked, stored or generated anything yet. That is the next frontier.
