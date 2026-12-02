# Mission: RAG, deeply enough to build Project 1 myself

## Why
I want to understand how retrieval-augmented generation actually works, well enough to make and defend every design choice in my own RAG-as-a-Service project (Project 1 of my AI engineer roadmap). Deep understanding comes before the portfolio. The job comes later.

## Success looks like
- I can build a working v1 RAG loop (chunk → embed → retrieve → augment → generate) over the original RAG paper, from scratch, without copying.
- I can explain *why* each step exists and what breaks if I change it (chunk size, top-k, prompt wording).
- I can measure retrieval with recall@k on a golden set and say what moved the number.
- I can move the v1 loop into the real service (FastAPI + pgvector) and keep the numbers honest: naive → hybrid → +reranker.

## Constraints
- About 2 hours per lesson, in the roadmap's Monday "theory + drill" slot. Build days follow.
- Strong backend background (FastAPI, Postgres, SQLAlchemy, Pydantic, NumPy). New to the LLM layer.
- Corpus for v1: the RAG paper (Lewis et al. 2020). The corpus may change later.
- Wants concepts taught before being asked to decide.

## Out of scope (for now)
- Agents, fine-tuning, distillation (Projects 2–5).
- Frameworks that hide the loop (LangChain, LlamaIndex) until the raw loop is understood.
- Deployment and dashboards until v1 + evals exist.
