# Research Abstract Topic Classifier (AI-56)

Streamlit app that tags research-paper abstracts by topic, writes ~40-word plain-language summaries, and generates a literature-survey paragraph whose citations are validated against the uploaded CSV.

**Live app:** _paste your Streamlit Community Cloud link here_

## 1. Problem and dataset source
Students doing literature surveys need to find relevant papers quickly. The app uses `data/paper_abstracts.csv` — 60 **synthetic** abstracts written for this project (no real or personal data). Columns: `paper_id, title, year, venue, abstract, keywords`.

## 2. AI workflow and prompts
All prompts are in `prompts/`.
1. **Upload + validate** the CSV (pandas). Counts by year/venue are computed with pandas only.
2. **Tagging + summary** (one Groq call per paper). *Rule-based prompting*: numbered rules in `tagging_system.txt`. *Structured prompting*: JSON output `{"tags": [...], "summary": "..."}`. The code removes any tag not in the taxonomy and keeps at most 3.
3. **Survey paragraph** (*contextual prompting*): only the papers with the chosen tag (max 12, ID + year + title + summary) are sent. The reply must cite `[paper_id]`s.
4. **Citation validation**: every cited ID must be in the papers sent; paragraphs with unknown IDs, "et al.", author-style citations or DOIs/links are rejected and retried (3 tries).

## 3. Model used
`llama-3.3-70b-versatile` via the Groq API.

## 4. Run locally
```bash
pip install -r requirements.txt
copy .env.example .env      # Windows (use cp on Mac/Linux), then add your key
python -m streamlit run app.py
```

## 5. Test results
See [test-log.md](test-log.md). _Add the pass/fail summary here._

## 6. Improvement and re-test
_Describe the ONE prompt change, the re-test, and whether it honestly helped._

## 7. Responsible AI checks
- No fabricated references or DOIs: citations are validated against the CSV.
- 10 AI tags compared with my own judgement (see test-log.md).
- Only synthetic data; no personal or confidential data.
- API key is read from `.env` / Streamlit Secrets, never committed.
- Counts and filters come from pandas, not the LLM.
