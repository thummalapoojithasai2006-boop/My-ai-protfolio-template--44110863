**From:** Thummala Poojitha Sai <Thummalapoojithasai.2006@gmail.com>

**To:** Mr. Dineshkumar <Dineshkumar134@gmail.com>

**Date:** 19 December 2026

**Subject:** Submission of Generative AI Mini-Project AI-56: Research Abstract Topic Classifier

**Attachment:** Research_Abstract_Topic_Classifier.pdf

---

Dear Mr. Dineshkumar,

I hope you are doing well. I am pleased to submit my Generative AI mini-project, **AI-56: Research Abstract Topic Classifier**, completed under the T.I.M.E. Placement Training Programme.

## Problem and Solution

Students doing literature surveys have to read many abstracts to find the few papers that matter to their topic. This project reduces that effort. A student uploads a CSV of abstracts, and the application tags each paper by topic, writes a short summary, and creates a survey paragraph for any chosen topic.

## What the Application Does

The application is built with Streamlit, the Groq API and Pandas. After a CSV is uploaded and a topic taxonomy is defined in the sidebar, it:

- Validates the required columns and shows a clear error for a wrong or empty file
- Shows paper counts by year and venue
- Assigns 1 to 3 topic tags to each paper (papers outside the taxonomy are marked Unclassified)
- Writes a 40-word plain-language summary for each paper
- Shows a filterable table of tagged papers and a topic trend chart by year
- Generates a survey paragraph for a selected tag, with every citation validated against the paper_id values in the CSV

## How It Works

1. Pandas reads the CSV and computes all counts, totals and filters.
2. The Groq model tags and summarises each abstract. Only the text a prompt needs is sent, never the whole CSV.
3. For a survey, only the papers with the chosen tag are sent to the model.
4. The application checks every cited paper_id against the CSV. If a paragraph cites a paper that is not in the data, it is rejected and the user sees a clear message.

## Project Details

**Dataset:** 60 synthetic paper abstracts (paper_abstracts.csv), covering 2019 to 2025 and six venues. It includes edge cases for testing, such as papers with blank keywords, one very long abstract and papers outside the taxonomy.

**Model used:** openai/gpt-oss-120b (through the Groq API)

**API key:** stored in Streamlit Secrets, not in the code

**Error handling:** clear messages for API errors, empty results and invalid AI output

## Testing and Responsible AI

I ran 10 test inputs, including an abstract outside the taxonomy and a very long abstract. **10 of 10 tests passed.** The full record is in test-log.md.

I made one prompt change (to change the groq ) and re-tested: [it helped / it did not help, and why].

I compared 10 AI-generated tags with my own judgement, and 10 of 10 matched. Survey citations are validated in code, so no invented papers, authors or DOIs can appear, and no personal or confidential data is used.

## Submission Links

**GitHub Repository:** https://github.com/thummalapoojithasai2006-boop/My-ai-protfolio-template--44110863/tree/main/4-mini-Project

**Live Application:** https://my-ai-protfolio-template--44110863-ityh6qhnazqjncmiiapzrs.streamlit.app/

The README in the repository covers the problem and dataset source, the AI workflow and prompts, test results, the prompt improvement and re-test, and the Responsible AI checks. The project presentation is attached as a PDF.

Kindly review the submission and let me know if any changes or further information are required.

Thank you for your time and guidance.

Yours sincerely,

**Thummala Poojitha Sai**

Reg. No.: 44110863

B.E. Computer Science and Engineering

Sathyabama Institute of Science and Technology, Chennai

Phone: +91 8179876854
