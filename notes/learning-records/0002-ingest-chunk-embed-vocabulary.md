# Untangled ingest vs. chunk vs. embed, and one chunk = one vector

In the session on 2026-12-02 (before writing any v1 code), the user mixed up several terms. They thought "embed" and "ingest" meant "send", and read the diagram's step numbers (1 load, 2 chunk, 3 embed) as quantities, so "ingest" looked like it was step 3. They also briefly thought the (62, 1536) matrix meant something other than 62 stacked chunk vectors.

They now have:
- **Ingest**: the whole prepare-once job, made of load → chunk → embed + store.
- **Embed**: turning text into a vector, whether or not anything is sent over a network.
- **One chunk (200 words) → one 1536-float vector.** 62 chunks give 62 rows.

They also recognised `scores = vectors @ query_vec` as the core of retrieval.

**Evidence**: by the end, the user restated "one chunk → one vector" themselves and named the scores line "the MVP". The understanding is partly demonstrated and not yet tested by retrieval practice.

**Implications**:
- Give simple one-line definitions first, then the detail.
- Never put bare numerals in diagrams where they could be read as quantities.
- Open lesson 2 with recall prompts on ingest, chunking, embedding and corpus. Promote those terms to GLOSSARY.md once the user answers correctly.
- The tiny 3-vector dot-product exercise (query [0.6, 0.8, 0]) was offered but not confirmed as done. Ask about it.
