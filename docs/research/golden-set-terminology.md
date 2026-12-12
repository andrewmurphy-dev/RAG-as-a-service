# "Golden set": is it a real term?

## Short answer

1. Yes. "Golden dataset" is a real, common industry term: Microsoft, Google, LangSmith and DeepEval docs all use it for fixed test questions with trusted answers [S1][S2][S3][S4][S5].
2. Research papers usually say "gold" (gold passages, gold standard) or "ground truth" instead; "golden" is more informal, vendor and practitioner wording [S6][S7][S11].
3. Synthetic questions are one way to build a test set; synthesis is a different thing (the LLM writing the answer).

## Who uses which term

All quotes are verbatim and were checked on the page on 2026-12-12, except where noted.

| Term | Who uses it | Quote | Link |
|---|---|---|---|
| golden dataset | Microsoft Azure Well-Architected Framework | "This dataset, often referred to as the *golden dataset* consists of trusted input-output pairs" | [S1] |
| Golden Dataset | Microsoft promptflow resource hub (GitHub) | "A "Golden Dataset" is a collection of realistic customer questions along with expert answers" | [S2] |
| ground truth / "golden" answer | Google Vertex AI Gen AI evaluation docs | "The ground truth or "golden" answer that you can compare the model's response against." | [S3] |
| golden dataset | LangSmith (LangChain) chatbot eval tutorial | "Create an initial golden dataset to measure performance." | [S4] |
| reference outputs | LangSmith evaluation concepts page (no "golden" on this page) | "Unlike examples in datasets, runs do not include reference outputs." | [S12] |
| golden / goldens | DeepEval docs | "A golden is a precursor to a test case." | [S5] |
| golden documents / golden answer | Cohere RAG evaluation guide | "we evaluate the set of retrieved documents against the golden documents set." | [S8] |
| gold standard / ground truth | IR course slides (Cambridge), following Manning et al. | "A set of relevance judgments for each query-document pair (gold standard or ground truth judgement of relevance)" | [S6] |
| gold passages / gold evidence | RAG paper, Lewis et al. 2020 (the caller had already checked this) | "gold passages", "gold evidence" | [S7] |
| ground truth | Ragas paper, Es et al. 2023 | "without having to rely on ground truth human annotations" | [S11] |
| reference (answer) | Ragas docs (no "golden" or "ground truth" on the page) | "generate the query and reference answer for a single scenario" | [S9] |
| test cases | Anthropic (Claude) docs (no "golden" in the part of the page that was read) | "Example eval test cases: 200 articles with reference summaries." | [S10] |
| synthetic dataset | Hugging Face cookbook | "We first build a synthetic dataset of questions and associated contexts." | [S13] |

What the table shows:
- "Golden dataset" shows up in docs from at least four vendors [S1][S2][S3][S4][S5][S8]. So it is an established industry term.
- The academic IR term is "gold standard" or "ground truth" [S6]. The RAG paper uses "gold" [S7]. I found no research paper that uses "golden set" as a defined term. Evidence there is thin: I did not do a wide literature search.
- Many tools avoid the word "golden". They say "reference outputs" [S12], "reference answer" [S9], or "test cases" [S10]. These all mean the same idea.
- Google's docs treat "ground truth" and "golden" as the same thing [S3].

## How the three terms relate

**Golden set (what it is).** A fixed list of test questions. Each question has a known good answer, or the known right chunks. You run your system on it after every change and compare scores. Microsoft calls it "the objective benchmark" [S1]. It is the same idea as an IR test collection with relevance judgments [S6].

**Synthetic questions (one way to build it).** You give an LLM chunks of your documents. It writes a question that the chunk answers. Now you know the right chunk for that question, so you get a test pair for free.
- Hugging Face: "ask an LLM to generate questions based on these documents." [S13]
- Ragas builds "(Query,Context,Reference)" samples this way [S9].
- DeepEval names its function `generate_goldens_from_docs()` [S5]. So in DeepEval, synthetic questions literally become "goldens".
- Jason Liu's "synthetic questions" / "synthetic data set" is this step.

Not everyone agrees a synthetic set is "golden":
- Microsoft's Azure guide says a golden set is "typically created or validated by humans" [S1]. It says to add synthetic data when you lack coverage [S1].
- Microsoft's promptflow guide warns real questions are unlikely to "align naturally with the questions an LLM would come up with" [S2].
- A common middle path: generate synthetic questions, then have a human check them, then treat the checked set as golden.

**Synthesis (not related).** This is the generation step in RAG. The LLM reads the retrieved chunks and writes the final answer. It is a stage of the pipeline, not a dataset. The word only looks like "synthetic". In Jason Liu's article, "synthesis" means answer writing. A golden set can test synthesis (compare the written answer to the known good answer), but the two terms are not linked by meaning.

Short version:
- Golden set = the exam with an answer key.
- Synthetic questions = a cheap way to write the exam questions with an LLM.
- Synthesis = the student (the LLM) writing its answer.

## Sources

- [S1] Microsoft Learn, "Test and Evaluate AI Workloads on Azure": https://learn.microsoft.com/en-us/azure/well-architected/ai/test
- [S2] Microsoft promptflow-resource-hub, "Guidance for creating Golden Datasets used for Copilot quality assurance": https://github.com/microsoft/promptflow-resource-hub/blob/main/sample_gallery/golden_dataset/copilot-golden-dataset-creation-guidance.md
- [S3] Google Cloud, Vertex AI "Prepare your evaluation dataset": https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/evaluation-dataset
- [S4] LangSmith, "Evaluate a chatbot" tutorial: https://docs.langchain.com/langsmith/evaluate-chatbot-tutorial
- [S5] DeepEval, "Evaluation Datasets": https://deepeval.com/docs/evaluation-datasets
- [S6] University of Cambridge, Information Retrieval lecture 6 slides (2017-18), based on Manning, Raghavan and Schütze: https://www.cl.cam.ac.uk/teaching/1718/InfoRtrv/slides/lecture6-evaluation.pdf . The book itself says the same in section 8.1, https://nlp.stanford.edu/IR-book/html/htmledition/information-retrieval-system-evaluation-1.html , but that page could not be fetched today. Its wording was seen only in a search snippet: "gold standard or ground truth judgment of relevance".
- [S7] Lewis et al. 2020, "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks": https://arxiv.org/abs/2005.11401 (the caller checked this one, not this note)
- [S8] Cohere, "RAG Evaluation Deep Dive": https://docs.cohere.com/page/rag-evaluation-deep-dive
- [S9] Ragas docs, "Testset Generation for RAG": https://docs.ragas.io/en/latest/concepts/test_data_generation/rag/
- [S10] Anthropic (Claude) docs, test-and-evaluate "develop tests" page: https://platform.claude.com/docs/en/test-and-evaluate/develop-tests
- [S11] Es et al. 2023, "Ragas: Automated Evaluation of Retrieval Augmented Generation": https://arxiv.org/abs/2309.15217
- [S12] LangSmith, "Evaluation concepts": https://docs.langchain.com/langsmith/evaluation-concepts
- [S13] Hugging Face Open-Source AI Cookbook, "RAG Evaluation": https://huggingface.co/learn/cookbook/en/rag_evaluation

Not checked: the OpenAI cookbook (no primary page was found in search) and Jason Liu's article (the caller had already checked it).
