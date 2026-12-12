# Maybe

Design thoughts that might become decisions. Statuses: `open`, `became ADR NNNN`, `dropped: <reason>`. Entries stay in the log after they close, so it shows how each idea turned out.

## Docling instead of pypdf for PDF text extraction? (2026-12-12)
**Thought:** Use docling to extract text from PDFs, then clean it (drop images, references, running headers and noisy paragraphs) and chunk by headings. Written up in issue #9.
**Why it might matter:** docling keeps headings and tables, which pypdf loses, so chunks could follow the paper's real sections.
**Status:** open
