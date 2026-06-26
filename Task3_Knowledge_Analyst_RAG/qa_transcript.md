# TASK 3 — Q&A Transcript with Citations (Worked Example)

**Source document:** `GENERATIVE_AI.pdf` (DecodeLabs Internship Mission Kit, 13 pages).
This demonstrates the RAG citation behaviour on a real document. Notice every
answer cites a page, and the model refuses to guess when the answer is absent.

---

**Q1: How many projects must I complete to qualify for the badge?**
A: You must build and deploy at least **3 out of the 5** assigned projects to
complete the internship and earn the badge. [Page 3 — Qualification Criteria]

**Q2: What is Task 1 and which tools does it allow?**
A: Task 1 is **"The System Prompt Architect."** You design a complex system prompt
that gives an AI a strict persona (a Luxury Travel Consultant), constraints, and
knowledge boundaries, using few-shot prompting. Allowed tools: **ChatGPT (GPT-4),
Claude, or Google Gemini.** [Page 4 — Task 1]

**Q3: What aesthetic does Task 2 require, and how many images?**
A: Task 2 ("The Creative Visionary") requires a unique **"Cyberpunk-Corporate"**
aesthetic kept consistent across **5 images** (a logo concept, hero image, and icon
sets), using advanced prompting and image-to-image translation. Tools: Midjourney,
DALL·E 3, or Stable Diffusion. [Page 5 — Task 2]

**Q4: What must Task 3's summary dashboard extract?**
A: It must automatically extract **"Risks," "Dates," and "Stakeholders"** from the
text, with the AI citing specific page numbers or sections for every answer.
[Page 6 — Task 3]

**Q5: How much is the certificate fee and what does it include?**
A: The verification payment is **₹99**. It is described as a one-time
Verification & Platform Fee covering code review and certificate hosting, with no
hidden or recurring charges. It unlocks a Verified Internship Certificate
(shareable on LinkedIn), a Letter of Recommendation for top performers, and a
LinkedIn badge. [Page 10 — Ready to Submit; Page 11 — Option A]

**Q6: What is the exact submission deadline date?**
A: **Not found in the document.** The PDF says to submit before the deadline and
that the submission link will be "Updated later," but it does not state a specific
date. [Page 10 — Ready to Submit]

**Q7: Who is the contact for DecodeLabs?**
A: Phone **+91 89330 06408**, email **decodelabs.tech@gmail.com**, website
**www.decodelabs.tech**, located in **Greater Lucknow, India.** [Page 13 — Thank You]

---

### Why this passes the task
- ✅ Every answer carries a page citation.
- ✅ Q6 correctly returns "Not found" instead of hallucinating a deadline.
- ✅ No outside knowledge used; answers come only from the document.
