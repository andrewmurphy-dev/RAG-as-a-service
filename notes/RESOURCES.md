# RAG Resources

Every URL was checked on 2026-11-30. "(skimmed)" means only the page title was confirmed. The content was not read yet.

## Knowledge

### The full loop
- [Anthropic Cookbook: "Retrieval Augmented Generation" guide](https://platform.claude.com/cookbook/capabilities-retrieval-augmented-generation-guide)
  **#1 primary source.** Runnable end-to-end code: chunk → embed → top-k → prompt → Claude. Then it evaluates retrieval (precision, recall, MRR) on a labelled set, uses an LLM judge, and adds reranking. It differs from our setup in two ways: it embeds with Voyage and keeps vectors in memory, and its numbers come from older Claude 3 models. Use for: lesson 1, and later as a template for evals.
- [Lewis et al. 2020, "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks"](https://arxiv.org/abs/2005.11401)
  The original paper, and also our v1 corpus. Section 2 describes the architecture: a DPR retriever, a BART-large generator, and Wikipedia split into 21M disjoint 100-word chunks. Use for: where the terms come from, and for building golden-set questions.
- [Pinecone: "Retrieval-Augmented Generation"](https://www.pinecone.io/learn/retrieval-augmented-generation/)
  A no-code walk through the mental model. Pinecone is a vendor, so read it for the concepts and ignore the product pitch. Use for: a second explanation when the loop feels fuzzy.
- [Jason Liu: "Levels of Complexity: RAG Applications"](https://jxnl.co/writing/2024/02/28/levels-of-complexity-rag-applications/) (skimmed)
  A roadmap from basic to production RAG. Use for: seeing where v1 sits in the bigger picture.

### Embeddings
- [OpenAI Embeddings guide](https://developers.openai.com/api/docs/guides/embeddings)
  Covers models and dimensions: text-embedding-3-small is 1536-d by default. Its FAQ says the vectors are normalized to length 1, so a dot product equals cosine similarity. Use for: anything about the embedding step.
- [Simon Willison: "Embeddings: What they are and why they matter"](https://simonwillison.net/2023/Oct/23/embeddings/) (skimmed)
  An intuition-first explainer. Use for: revisiting what an embedding *is*.
- [Anthropic: Embeddings](https://platform.claude.com/docs/en/build-with-claude/embeddings)
  Anthropic has no embedding model of its own and points to Voyage AI. Explains why query and document `input_type` matter. Use for: comparing embedding providers later.

### Chunking
- [Pinecone: "Chunking Strategies for LLM Applications"](https://www.pinecone.io/learn/chunking-strategies/)
  Covers fixed-size, recursive, structure-based, semantic and contextual chunking. Use for: the chunking lesson.
- [Chroma: "Evaluating Chunking Strategies for Retrieval"](https://www.trychroma.com/research/evaluating-chunking) (skimmed)
  Measures chunking choices with data. Use for: once recall@k exists.

### Grounded generation
- [Anthropic: "Reduce hallucinations"](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)
  Tells you to let the model say "I don't know", to ground answers in direct quotes, to require citations, and to restrict answers to the provided documents. Use for: the system prompt and refusal behaviour.

### Storage: pgvector
- [pgvector README](https://github.com/pgvector/pgvector)
  Distance operators: `<->` is L2, `<#>` is negative inner product, `<=>` is cosine distance. Index types are HNSW and IVFFlat, and 1536-d fits under the 2,000-dimension index limit. Use for: the pgvector lesson.
- [pgvector-python](https://github.com/pgvector/pgvector-python) (skimmed)
  SQLAlchemy integration. There is an RRF hybrid example at `examples/hybrid_search/rrf.py`. Use for: moving v1 into the service.

### Evaluation
- [Jason Liu: "Systematically Improving Your RAG"](https://jxnl.co/writing/2024/05/22/systematically-improving-your-rag/)
  Generate synthetic questions per chunk and measure retrieval precision and recall *before* tuning generation. Use for: the golden set and the recall@k lesson.
- [Hamel Husain: "Your AI Product Needs Evals"](https://hamel.dev/blog/posts/evals/) (skimmed)
  Eval philosophy. Use for: why evals come first.
- [Hamel Husain & Shreya Shankar: "AI Evals FAQ"](https://hamel.dev/blog/posts/evals-faq/)
  Covers RAG evaluation, stale gold sets and synthetic data. Use for: reference.
- [Hamel Husain: "Using LLM-as-a-Judge For Evaluation"](https://hamel.dev/blog/posts/llm-judge/)
  Binary pass/fail plus a critique, with the judge aligned to an expert. Use for: the faithfulness judge.
- [Ragas: Faithfulness metric](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/faithfulness/)
  Faithfulness = supported claims / total claims. Use for: a precise definition of the metric.
- [Eugene Yan: "Evaluating the Effectiveness of LLM-Evaluators"](https://eugeneyan.com/writing/llm-evaluators/) (skimmed)
  Judge biases and how reliable judges are. Use for: knowing when to distrust the judge.

### Hybrid search & reranking
- [Anthropic: "Contextual Retrieval"](https://www.anthropic.com/research/contextual-retrieval)
  BM25 + embeddings + a reranker, with numbers: the recall@20 failure rate fell from 5.7% to 1.9%. Use for: why hybrid search and reranking matter.
- [Jonathan Katz: "Hybrid Search with PostgreSQL and pgvector"](https://jkatz05.com/post/postgres/hybrid-search-postgres-pgvector/)
  SQL that combines tsvector and vector search with RRF. Use for: the hybrid ablation PR.
- [PostgreSQL: Full Text Search](https://www.postgresql.org/docs/current/textsearch.html)
  Explains tsvector and ts_rank. Built-in ranking has no IDF, so it is not true BM25. Use for: the hybrid lesson.
- [Sentence Transformers: "Retrieve & Re-Rank"](https://www.sbert.net/examples/sentence_transformer/applications/retrieve_rerank/README.html)
  A bi-encoder retrieves candidates and a cross-encoder reranks them. Use for: the reranker lesson.
- [Eugene Yan: "Patterns for Building LLM-based Systems & Products"](https://eugeneyan.com/writing/llm-patterns/)
  System-level patterns: evals, RAG, guardrails. Use for: big-picture design.

### Tracing
- [Langfuse data model](https://langfuse.com/docs/observability/data-model)
  Traces, observations, spans and generations. Use for: the tracing lesson.

## Wisdom (Communities)

The user asked what communities are for, on 2026-11-30, and hasn't decided yet. Don't push. Revisit once there is v1 code or eval numbers worth showing.

- [Langfuse GitHub Discussions](https://github.com/orgs/langfuse/discussions)
  Official Q&A, where the maintainers answer. Use for: tracing questions.
- [pgvector GitHub Issues](https://github.com/pgvector/pgvector/issues)
  The maintainer answers here. Use for: real pgvector bugs and performance questions.
- r/Rag (not verified, because Reddit blocks automated fetches). It is active, but one moderator founded a vendor, so read it with care. Use for: comparing notes on RAG problems.

## Gaps
- There is no verified source yet for chunk *overlap* sizing. Pinecone doesn't cover it. Measure it with recall@k instead of trusting a rule of thumb.
- There is no verified source on true BM25 inside Postgres (ParadeDB `pg_search`). Check it before the hybrid lesson.
