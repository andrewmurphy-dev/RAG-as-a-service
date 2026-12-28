# Teacher's notes

## Preferences
- Lessons sized for a ~2-hour Monday block (theory + drill). The roadmap's Tue–Thu build days follow.
- Teach concepts *before* asking for design decisions. The user said they need a lot of teaching.
- Skip backend basics (FastAPI, SQL, Docker, env vars). Spend time on the LLM/RAG layer.
- Their own notes are in `understanding_rag.txt` and `embed.py`. They write plain-language definitions and put "confusion" sections in their notes. Keep using that style: concrete examples first.
- v1 corpus is the RAG paper itself. The user explicitly wants "a version 1 first".

- Wants **simple, short definitions first**. Long explanations up front feel vague or overwhelming. Add detail only after the one-liner lands.
- Gets tripped up by overloaded words (send / embed / ingest) and by numbers that could be read two ways. Be literal.
- **State the input and output types explicitly** (e.g. "a hash takes bytes and returns a 64-character string"). Leaving a foundational fact implicit frustrates them (LR-0003). Prefer precise definitions over loose ones, because they push back on vague wording.
- Knows git well. Don't explain branches or checkout.
- Edits in nvim. Work from `~/RAG-as-a-service/notes` (on 2026-12-02 they opened `~/understanding_rag.txt` by mistake).

- **Code: the teacher writes it, and the user predicts, reads, runs, explains and breaks it on purpose** (chosen 2026-12-03). The user is learning AI-engineer skills (directing, reviewing, designing, measuring), not hand-typing. Design future lessons around reading and modifying provided code, not writing it from scratch.

## Progress
- 2026-12-02: read lesson 1 up to the build section and asked many vocabulary questions (see LR-0002). **`rag_v1.py` not started yet.** Resume at lesson 1 §4 Setup (the ANTHROPIC_API_KEY step).
- Glossary candidates waiting for evidence: ingest, chunking, corpus, top-k.
- 2026-12-03 to 12-08: deep dives on cache, hash, .npz, binary files and data flow (the user's own notes cover them well). Created GitHub issue #6 for the stale-cache problem. Its body still has 4-space indentation, so it renders as a code block. Still no `.npz`, so step 3 hasn't been run. Still no ANTHROPIC_API_KEY.
- 2026-12-09: wrote lesson 0002 (golden set + recall@k). Added `golden_v1.json` (10 starter questions, evidence checked against the extracted text) and `eval_retrieval.py`, and added a `.numeric` widget to quiz.js. The lesson needs only steps ①–④, so no Anthropic key is required.
- **Rule: never write to the user's own notes (`understanding_rag.txt`, `embed.py`).** Show note text in chat instead. (2026-12-03, after an unwanted append.)
- When they ask "what do I put in my notes", give short note content in chat and they type it in themselves. Don't answer with quiz questions instead. (2026-12-10)
- The user approved updating `NOTES.md` and `learning-records/` (2026-12-10). Always say so when doing it.
- 2026-12-10: on branch `lesson-2`, lesson 2 reopened. Resume at section 2 (run step 3). Still no `.npz`. See LR-0004 for what to recall-test first.
- 2026-12-10, end of session: the user ran `--step 1` themselves (19 pages, 69,038 characters) and concluded on their own that flaws can enter when loading or chunking. **Resume at `--step 2`, then `--step 3`.** They may ask an ML researcher friend about PDF extraction and chunking: ask what the friend said.
- 2026-12-11/12: branch `lesson-2-recall`. Ran steps 2–4 (see LR-0005); `.npz` exists. Read Jason Liu's article. Professor's PDF-cleaning advice saved by the user as a GitHub issue (do after the baseline). **Resume at lesson 2 section 4, then section 5 (`python eval_retrieval.py`, guess first).**
- Use the user's real runs as examples, not made-up tables. Avoid numbers that mean two things at once. Under frustration, start again from their real output and ask them to say it in their own words.
- 2026-12-12, later: ran `eval_retrieval.py` themselves. **Baseline (v1): recall@1 0.40, recall@3 0.50, recall@5 0.70.** Misses @3: model size (38), gpu (4), change what it knows (5), fact-checking (48), stories (18). The user called it the worst session so far. Long confusion over recall@k: they added 4+5+7 = 16. It clicked only when the three lists were written out by question name and they saw recall@3 contains recall@1. Lesson: write the actual items out, never explain via counts alone.
- **The user says they can't read code yet and finds it a big weakness.** Next sessions: build code-reading in small steps. Run a few lines, print the values, then read the line that made them. Never hand over a whole file to read.
- 2026-12-13 (Sunday): the user is sick. Keep answers very short and don't push. Asked what "augmented" means in RAG.
- Next: step 5 (no Anthropic key needed), or investigate one far miss with `--step 4`.
- Open items in `rag_v1.py`: pyright flags `msg.content[0].text` in `generate()` (fix suggested, not applied). Text cleaning is postponed until there is a baseline recall@k.

## Environment
- `.env` at the repo root has `OPENAI_API_KEY`. No `ANTHROPIC_API_KEY` was seen on 2026-11-30, so lesson 1 asks them to add one.
- The repo root has a `.venv` with all packages (and `requirements.txt`). Run `source .venv/bin/activate`, then `python rag_v1.py ...`. Opening nvim with it active also fixes pyright's import errors. The lessons still show the longer `uv run --with ...` form.
- RAG paper (arXiv 2005.11401): 19 pages, about 9,847 words with pypdf. It gives 62 chunks at 200 words with 40 overlap. The extraction shows the "ﬁ" ligature and "down-\nstream" hyphenation, which are good failure-mode examples.

## When system design starts (the user asks this often; give the same answer every time)
- 2026-12-28: system design / code architecture starts at **lesson 5** (FastAPI + pgvector), run with `/grill-with-docs`. Plan: finish lesson 3 (experiments 2 and 3: sentence splitting, Docling), then **skip lesson 4 for now** (it needs an LLM key, which uni blocks) and go straight to lesson 5. Say how many steps away they are.

## Course plan (tentative; re-check against learning records)
1. The full RAG loop: v1 over the paper (lesson 0001)
2. Measure it: golden set + recall@k (it must come before any tuning)
3. Chunking experiments, measured with recall@k
4. Grounded generation + refusal; faithfulness with LLM-as-judge
5. Move v1 into pgvector + FastAPI (`/ingest`, `/query`)
6. Hybrid search (BM25 + vector, RRF) as an ablation
7. Rerankers
8. Tracing with Langfuse; prompt versioning
