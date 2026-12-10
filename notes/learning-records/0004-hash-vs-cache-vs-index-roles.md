# Hash, cache and retrieval index: which job each one does

On 2026-12-09 and 12-10 the user worked out how hashing fits into RAG. LR-0003 said they already understood when hashes are needed. That was too generous: their follow-up questions showed the link to RAG was still unclear.

**Shown in their own words**: if a document is already embedded, its embeddings can be reused, and the query is compared against those.

**Explained, not yet tested**:
- Hashing belongs to ingest only. The query is never compared with a hash.
- Stored does not mean up to date. The `.npz` or database keeps old embeddings even if the source changed, and a hash detects that.
- A cache can be deleted and rebuilt from its source. The PDF is the source, the `.npz` is the cache.
- v1 stores no digest anywhere. That is the gap in issue #6.
- Retrieval index: the searchable chunks + vectors. Ingest builds it and queries search it. It is different from a database index such as HNSW.

**Implications**: open the next session with recall questions on these before relying on them. The user has not yet given their own definition of hashing (a fill-in-the-blanks was offered and not answered).
