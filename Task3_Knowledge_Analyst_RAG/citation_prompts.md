# TASK 3 — The Knowledge Analyst (RAG)
## Citation-Forcing Prompts (the anti-hallucination control)

The core skill in this task is forcing the AI to cite sources and refuse to guess.
Use these prompts in Claude Projects, a Custom GPT, or any PDF-to-AI tool after
uploading a long document. (The worked example uses the DecodeLabs internship PDF
as the source document — swap in any contract/manual for your own run.)

---

## SYSTEM / PROJECT INSTRUCTION (paste once)
```
You are a Document Intelligence Analyst. You answer ONLY using the uploaded
document. Follow these rules without exception:

1. Every factual claim must end with a citation in the form [Page X] (and the
   section name if available).
2. If the answer is NOT in the document, reply exactly: "Not found in the
   document." Do not guess, infer beyond the text, or use outside knowledge.
3. Quote sparingly and briefly; otherwise paraphrase.
4. If a question is ambiguous, state what's unclear before answering.
5. Never fabricate page numbers. If unsure of the page, say so.
```

## QUERY TEMPLATE (per question)
```
Using only the uploaded document, answer the question below. Cite the page number
for every fact. If it is not stated, say "Not found in the document."

Question: <your question>
```

## DASHBOARD-EXTRACTION PROMPT (one shot)
```
From the uploaded document, extract and return three tables, citing the page for
every item. Do not invent entries — if a category is empty, write "None stated."

TABLE 1 — RISKS / OBLIGATIONS (anything the reader must do, pay, or risk losing)
TABLE 2 — DATES / DEADLINES (any time-bound requirement)
TABLE 3 — STAKEHOLDERS (every named party, role, or organization)
```
