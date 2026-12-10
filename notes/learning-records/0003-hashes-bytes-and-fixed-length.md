# Hashes: fingerprints of exact bytes, fixed length, exact-match only

On 2026-12-09 the user worked through what a hash is and corrected several misconceptions along the way:
- They thought "fixed size" meant every input gets the *same* hash. It means every SHA-256 digest has the same *length*: 64 hex characters, which is 256 bits.
- They mixed up "length" with "which characters". The phone-number analogy fixed it: all 11 digits long, but different digits.
- They thought digests are compared by "structure" or "organization". Comparison is exact equality only (`old == new`), with no notion of partial similarity.
- They didn't know that hashing works on **bytes**, so text must be `.encode()`d first. They also didn't connect this with "all files are bytes, and text vs binary is only about what the bytes represent".

They now understand when hashes are needed in Project 1: cache invalidation (issue #6), `/ingest` dedup, and skipping unchanged documents. They also know when hashes aren't needed: in v1, and for similarity, where embeddings are the tool.

**Implications**: always state the input and output *types* of an operation up front. The user felt misled when "bytes" was left unstated ("u never told me this"). The contrast between a hash (exact match) and an embedding (similarity) is a strong anchor to reuse when fixing issue #6 and in the `/ingest` design.
