# RAG Glossary

The canonical words for this workspace. A term is added only once you can use it correctly. Lessons stick to these words.

## Terms

**RAG (retrieval-augmented generation)**:
A pattern where relevant text is fetched from outside the model and put into the prompt, so the LLM answers from it.
_Avoid_: "giving the model a database", "training on my docs"

**Retrieval**:
The step that finds the chunks most relevant to a query, here by comparing embeddings.
_Avoid_: search step, lookup

**Generation**:
The step where an LLM writes the final answer from the query plus the retrieved chunks.
_Avoid_: completion, inference (too broad)

**Query**:
The user's question, at the moment it is used to retrieve chunks. It is embedded fresh each time and not stored.
_Avoid_: prompt (the prompt is the query *plus* the retrieved chunks)

**Embedding**:
A list of floats (1536 for `text-embedding-3-small`) that places a text as a point in space, where nearby points mean similar meaning.
_Avoid_: encoding, vector representation

**Cosine similarity**:
A score for the angle between two embeddings: 1 means the same direction, 0 means perpendicular (unrelated), −1 means opposite.
_Avoid_: distance (distance is the inverse idea: smaller = closer)

**Hallucination**:
An answer the model states confidently that is made up or not supported by its sources.
_Avoid_: lying, error
