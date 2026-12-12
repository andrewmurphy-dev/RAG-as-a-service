# Steps 1–4 run for real; recall@k and what TOP_K does

On 2026-12-11 and 12-12 the user ran `--step 2`, `--step 3` and `--step 4` themselves. The `.npz` now exists. Step 4 for "Which Wikipedia dump does RAG use?" put chunk 12 (the answer) first: scores 0.584, 0.553, 0.498.

**Misconceptions found and corrected**:
- Thought `[1] [2] [3]` in step 4 were sentences inside one chunk, and that the query vector matched sentences. Corrected: they are 3 separate 200-word chunks (only the first 90 characters are printed), one vector per chunk, one per query. This was the root of a long confusion about TOP_K vs. the index.
- Thought TOP_K related to "the index". Corrected: the index is all 62 chunks + vectors; TOP_K = how many chunks are picked out of it and sent to Claude.
- "In memory" was read as "stored". Say "not saved anywhere; gone when the script ends" instead. `--step 1/2/4` are tests that save nothing; only step 3 writes the `.npz`.
- Read "the first 3" in a recall table as the first 3 questions (rows), and doubted that 3rd place counts for top 3. Rule is rank ≤ k (`eval_retrieval.py` line 43).

**Shown in their own words**: recall@3 = was the answer in the top 3; recall@5 = in the first 5. Precision for the step 4 run = 1/3 (answered correctly).

**Terms**: synthesis = the LLM writing the answer (Jason Liu); synthetic questions = AI-written test questions; golden set = fixed test questions with known answers. The user doubted "golden set" was a real term; research in `docs/research/golden-set-terminology.md` confirmed it is industry wording, while papers say "gold" or "ground truth".

**Implications**: never use tables where one number (like 3) means two things. Use the user's real runs as examples, not invented ones. Recall-test the TOP_K / index / chunk distinction next session before section 5.
