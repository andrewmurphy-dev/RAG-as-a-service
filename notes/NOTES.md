# Teacher's notes

## Preferences
- Lessons sized for a ~2-hour Monday block (theory + drill). The roadmap's Tue–Thu build days follow.
- Teach concepts *before* asking for design decisions. The user said they need a lot of teaching.
- Skip backend basics (FastAPI, SQL, Docker, env vars). Spend time on the LLM/RAG layer.
- Their own notes are in `understanding_rag.txt` and `embed.py`. They write plain-language definitions and put "confusion" sections in their notes. Keep using that style: concrete examples first.
- v1 corpus is the RAG paper itself. The user explicitly wants "a version 1 first".

- Wants **simple, short definitions first**. Long explanations up front feel vague or overwhelming. Add detail only after the one-liner lands.
- Gets tripped up by overloaded words (send / embed / ingest) and by numbers that could be read two ways. Be literal.
- Edits in nvim. Work from `~/RAG-as-a-service/notes` (on 2026-12-02 they opened `~/understanding_rag.txt` by mistake).

- **Code: the teacher writes it, and the user predicts, reads, runs, explains and breaks it on purpose** (chosen 2026-12-03). The user is learning AI-engineer skills (directing, reviewing, designing, measuring), not hand-typing. Design future lessons around reading and modifying provided code, not writing it from scratch.

## Progress
- 2026-12-02: read lesson 1 up to the build section and asked many vocabulary questions (see LR-0002). **`rag_v1.py` not started yet.** Resume at lesson 1 §4 Setup (the ANTHROPIC_API_KEY step).
- Glossary candidates waiting for evidence: ingest, chunking, corpus, top-k.

## Environment
- `.env` at the repo root has `OPENAI_API_KEY`. No `ANTHROPIC_API_KEY` was seen on 2026-11-30, so lesson 1 asks them to add one.
- No pyproject yet. Lessons run scripts with `uv run --with ...`.
- RAG paper (arXiv 2005.11401): 19 pages, about 9,847 words with pypdf. It gives 62 chunks at 200 words with 40 overlap. The extraction shows the "ﬁ" ligature and "down-\nstream" hyphenation, which are good failure-mode examples.

## Course plan (tentative; re-check against learning records)
1. The full RAG loop: v1 over the paper (lesson 0001)
2. Measure it: golden set + recall@k (it must come before any tuning)
3. Chunking experiments, measured with recall@k
4. Grounded generation + refusal; faithfulness with LLM-as-judge
5. Move v1 into pgvector + FastAPI (`/ingest`, `/query`)
6. Hybrid search (BM25 + vector, RRF) as an ablation
7. Rerankers
8. Tracing with Langfuse; prompt versioning
