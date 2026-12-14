# Retrieval results

## Baseline: v1 (2026-12-12)

settings: pypdf, 200-word chunks, 40 overlap, TOP_K 3,
          text-embedding-3-small, 10 golden questions (golden_v1.json)

recall@1: 0.40   recall@3: 0.50   recall@5: 0.70

misses @3: model size (38), gpu (4), change what it knows (5),
           fact-checking (48), writing stories (18)
