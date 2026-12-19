# Research Abstract Topic Classifier

**Generative AI Mini-Project AI-56 | T.I.M.E. Placement Training Programme**

An AI-powered Streamlit app that tags research paper abstracts by topic, writes short plain-language summaries, and generates literature-survey paragraphs whose citations are validated against the uploaded data.

**Live app:** https://my-ai-protfolio-template--44110863-ityh6qhnazqjncmiiapzrs.streamlit.app/

---

## 1. Problem and Dataset Source

### Problem
Students doing literature surveys must read dozens of abstracts to find the few papers relevant to their topic. This app lets them upload abstracts, tag each paper by topic, read a short summary, and generate a survey paragraph for any topic.

### Dataset
File: `data/paper_abstracts.csv`

| Item | Details |
|---|---|
| Source | [Synthetic / Kaggle dataset name. Write which one you used] |
| Rows | 60 papers (P001 to P060) |
| Years | 2019 to 2025 |
| Venues | 6 (NeurIPS Workshop, Procedia Computer Science, Journal of Applied AI, ICML Workshop, IEEE Access, ACL Findings) |

| Column | Description |
|---|---|
| `paper_id` | Unique ID (P001 to P060) |
| `title` | Paper title |
| `year` | Publication year |
| `venue` | Journal or conference |
| `abstract` | Abstract text |
| `keywords` | Author keywords (blank for 10 papers) |

The dataset contains no real personal or confidential data.

---

## 2. Features

- Upload a CSV and preview it with `st.dataframe`
- Validation of required columns, with clear errors for a wrong or empty file
- Paper counts by year and venue (computed with Pandas)
- User-defined topic taxonomy in the sidebar (one tag per line)
- 1 to 3 topic tags per paper; papers outside the taxonomy are marked **Unclassified**
- A 40-word plain-language summary for each paper
- Tagged paper table with filters
- Topic trend chart by year
- Literature-survey paragraph for a selected tag, with `paper_id` citations

---

## 3. AI Workflow and Prompts

```
CSV upload -> Pandas (validate, counts, filters) -> Groq LLM (tags, summaries, survey)
           -> Validator (JSON and paper_id checks) -> Streamlit UI (table, chart, survey)
```

| Prompt | Input sent to the model | Output | Guardrail |
|---|---|---|---|
| Tagging | Abstract text and the taxonomy | JSON with 1 to 3 tags | Tags outside the taxonomy are dropped; none left means Unclassified |
| Summary | Abstract text only | About 40 words, plain language | Use only facts in the abstract |
| Survey | Up to 12 papers for the chosen tag (`paper_id`, title, abstract) | One paragraph citing `[paper_id]` | Citations validated against the CSV in code |

All prompts are saved in the `prompts/` folder.

**Rules followed**
- All counts, totals and filters are computed with **Pandas**, never by the LLM.
- Only the rows and columns a prompt needs are sent to the model, never the whole CSV.
- The LLM is called only through the **Groq API**.
- Invalid AI output, API errors and empty results show clear messages in the UI.

### Citation validation (critical rule)
The survey paragraph may cite only papers from the uploaded CSV, using their `paper_id`. The app:
1. Extracts every cited ID from the generated paragraph
2. Checks each ID against the `paper_id` column
3. Rejects the paragraph if any cited paper or author is not in the data

---

## 4. Model Used

**`openai/gpt-oss-120b`** (OpenAI open-weight model, served through the Groq API)

---

## 5. Test Results

Tested with `data/paper_abstracts.csv` and edge-case files. Full log in `test-log.md`.

| # | Test input | Expected behaviour | Result |
|---|---|---|---|
| 1 | Valid CSV with 60 rows | Preview and counts shown | [Pass / Fail] |
| 2 | CSV with a missing required column | Clear error message | [Pass / Fail] |
| 3 | Empty CSV file | Clear error message | [Pass / Fail] |
| 4 | Abstract clearly inside the taxonomy | Correct 1 to 3 tags | [Pass / Fail] |
| 5 | Abstract outside the taxonomy (P033, P042) | Tagged Unclassified | [Pass / Fail] |
| 6 | Very long abstract (P011, 900 words) | Handled without failure | [Pass / Fail] |
| 7 | Blank keywords (P006, P012) | Tagged from the abstract | [Pass / Fail] |
| 8 | Summary length check | About 40 words, faithful | [Pass / Fail] |
| 9 | Survey for a selected tag | Only valid `paper_id`s cited | [Pass / Fail] |
| 10 | API failure or invalid AI output | Clear UI message | [Pass / Fail] |

**Summary:** [X] of 10 tests passed.

---

## 6. Improvement and Re-test

**One prompt change made:** [Describe the single change, e.g. which prompt and what you changed]

| | Before | After |
|---|---|---|
| Result on the same 10 tests | [X / 10 passed] | [X / 10 passed] |

**Did it help?** [Write honestly: yes, no, or partly, and why]

---

## 7. Responsible AI Checks

- **No fabricated references:** survey citations are validated against the CSV, and no DOIs or outside papers are allowed.
- **Human check of tags:** 10 AI tags were compared with my own judgement.

| paper_id | My tag | AI tag | Match |
|---|---|---|---|
| [P0xx] | [ ] | [ ] | [Yes / No] |
| [P0xx] | [ ] | [ ] | [Yes / No] |
| [P0xx] | [ ] | [ ] | [Yes / No] |
| [P0xx] | [ ] | [ ] | [Yes / No] |
| [P0xx] | [ ] | [ ] | [Yes / No] |
| [P0xx] | [ ] | [ ] | [Yes / No] |
| [P0xx] | [ ] | [ ] | [Yes / No] |
| [P0xx] | [ ] | [ ] | [Yes / No] |
| [P0xx] | [ ] | [ ] | [Yes / No] |
| [P0xx] | [ ] | [ ] | [Yes / No] |

Agreement: [X] of 10 tags matched my judgement.

- **No personal or confidential data** is used or uploaded.
- **No secrets in the repository:** the API key is stored in Streamlit Secrets, and `.env.example` contains placeholders only.

---

## 8. Run Locally

```bash
pip install -r requirements.txt
```

1. Copy `.env.example` to `.env` and set `GROQ_API_KEY=your_key_here`
2. Run the app:

```bash
streamlit run app.py
```

On Streamlit Community Cloud, add `GROQ_API_KEY` under **App settings > Secrets**.

---

## 9. Project Structure

```
app.py
requirements.txt
.env.example
test-log.md
data/paper_abstracts.csv
prompts/
```

---

**Author:** Thummala Poojitha Sai (Reg. No. 44110863)
B.E. Computer Science and Engineering, Sathyabama Institute of Science and Technology, Chennai
