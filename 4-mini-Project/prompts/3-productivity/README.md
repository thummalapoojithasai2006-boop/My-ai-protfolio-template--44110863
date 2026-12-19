# Submission: AI-56 Research Abstract Topic Classifier

**To:** Mr. Dineshkumar, T.I.M.E. Placement Training Programme
**From:** Thummala Poojitha Sai (Reg. No. 44110863)
**Date:** 19 December 2026
**Subject:** Submission of Generative AI Mini-Project AI-56

Dear Mr. Dineshkumar,

I hope you are doing well. I am pleased to formally submit my Generative AI mini-project, **AI-56: Research Abstract Topic Classifier**, completed under the T.I.M.E. Placement Training Programme.

## 1. Problem Statement
Students doing literature surveys have to read many abstracts to find the few papers that matter to their topic. This project reduces that effort. A student uploads a CSV of abstracts, and the app tags each paper by topic, writes a short plain-language summary, and creates a survey paragraph for any chosen topic.

## 2. Project Overview
The app is built with **Streamlit**, the **Groq API** and **Pandas**. After a CSV is uploaded and a topic taxonomy is defined in the sidebar, the app:
- Validates the required columns and shows a clear error for a wrong or empty file
- Shows paper counts by year and venue
- Gives each paper 1 to 3 topic tags from the taxonomy (papers outside it are marked **Unclassified**)
- Writes a 40-word plain-language summary for each paper
- Shows a filterable table of tagged papers and a topic trend chart by year
- Writes a literature-survey paragraph for a selected tag, citing papers by `paper_id`

## 3. Dataset
`data/paper_abstracts.csv` contains 60 research papers (P001 to P060) published between 2019 and 2025 across six venues. The columns are `paper_id`, `title`, `year`, `venue`, `abstract` and `keywords`. The data includes cases for testing:
- Ten papers with blank keywords
- One very long abstract (P011, about 900 words)
- Papers that do not fit the taxonomy, such as P033 (battery electrolytes) and P042 (quantum error correction)

Dataset source: [synthetic / public, write which one]. No real personal or confidential data is used.

## 4. AI Workflow
1. **Pandas** reads and validates the CSV and computes all counts, totals and filters.
2. The **Groq model** tags and summarises each abstract. Only the text the prompt needs is sent, never the whole CSV.
3. For a survey, only the papers carrying the chosen tag are sent to the model.
4. The app **validates every cited `paper_id`** against the CSV. If the paragraph cites a paper that is not in the data, it is rejected and the user sees a clear message.

All prompts are saved in the `prompts/` folder.

## 5. Model and Technical Choices
| Item | Details |
|---|---|
| Model | `openai/gpt-oss-120b`, an OpenAI open-weight model served through the Groq API |
| Interface | Streamlit (`app.py`) |
| Data handling | Pandas (counts, filters and trends are never computed by the LLM) |
| API key | Stored in Streamlit Secrets, not in the code or the repository |
| Error handling | Clear UI messages for API errors, empty results and invalid AI output |

## 6. Testing and Improvement
I ran 10 test inputs, including an abstract outside the taxonomy and a very long abstract. The pass or fail record is in `test-log.md`.
- **Result:** [X] of 10 tests passed.
- **Prompt improvement:** I changed one prompt ([what you changed]) and re-ran the tests. [It helped / it did not help, and why].

## 7. Responsible AI Checks
- Survey citations are validated in code, so no invented papers, authors or DOIs can appear.
- I compared 10 AI-generated tags with my own judgement: [X] of 10 matched.
- No personal or confidential data is uploaded.
- No API key is stored in the repository. `.env.example` contains placeholders only.

## 8. Submission Links
| Item | Link |
|---|---|
| GitHub repository | https://github.com/thummalapoojithasai2006-boop/My-ai-protfolio-template--44110863/tree/main/4-mini-Project |
| Live application | https://my-ai-protfolio-template--44110863-ityh6qhnazqjncmiiapzrs.streamlit.app/ |
| Test log | `test-log.md` in the repository |

## 9. How to Run Locally
```
pip install -r requirements.txt
streamlit run app.py
```
Copy `.env.example` to `.env` and add your own `GROQ_API_KEY`.

I would be grateful if you could review the submission and let me know if any changes or further information are required. Thank you for your time and guidance.

Yours sincerely,

**Thummala Poojitha Sai**
B.E. Computer Science and Engineering
Sathyabama Institute of Science and Technology, Chennai
