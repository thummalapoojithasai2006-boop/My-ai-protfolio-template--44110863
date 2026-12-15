"""Research Abstract Topic Classifier  (AI-56)

Run with:  python -m streamlit run app.py
"""

import json
import os
import re
import time
from pathlib import Path

import pandas as pd
import streamlit as st
from dotenv import load_dotenv
from groq import APIConnectionError, APIStatusError, Groq, RateLimitError

# ----------------------------------------------------------------------------
# 1. SETTINGS
# ----------------------------------------------------------------------------
load_dotenv()  # reads the .env file when running locally

MODEL_NAME = "llama-3.3-70b-versatile"
REQUIRED_COLUMNS = ["paper_id", "title", "year", "venue", "abstract", "keywords"]
DEFAULT_TAXONOMY = [
    "Computer Vision",
    "Natural Language Processing",
    "Healthcare AI",
    "Cybersecurity",
    "Robotics",
    "Recommender Systems",
]
UNCLASSIFIED = "Unclassified"
MAX_ABSTRACT_CHARS = 3000  # very long abstracts are cut before sending
MAX_SURVEY_PAPERS = 12  # only a few papers are sent for a survey paragraph
PROMPT_DIR = Path(__file__).parent / "prompts"

st.set_page_config(page_title="Abstract Topic Classifier", page_icon="📚", layout="wide")


# ----------------------------------------------------------------------------
# 2. SMALL HELPER FUNCTIONS
# ----------------------------------------------------------------------------
def load_prompt(name: str) -> str:
    """Read one prompt text file from the prompts/ folder."""
    return (PROMPT_DIR / name).read_text(encoding="utf-8")


def get_api_key():
    """Look for the key in st.secrets first, then in .env / environment."""
    try:
        key = st.secrets["GROQ_API_KEY"]
        if key:
            return key
    except Exception:
        pass  # no secrets file locally - that is fine
    return os.getenv("GROQ_API_KEY")


class LLMError(Exception):
    """Raised when the Groq call fails in a way we want to show to the user."""


def call_groq(client, system_prompt, user_prompt, json_mode=False, temperature=0.0):
    """Send one request to Groq. Retries a few times if we hit the rate limit."""
    kwargs = {
        "model": MODEL_NAME,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "temperature": temperature,
        "max_tokens": 700,
    }
    if json_mode:
        kwargs["response_format"] = {"type": "json_object"}

    for attempt in range(3):
        try:
            response = client.chat.completions.create(**kwargs)
            return response.choices[0].message.content or ""
        except RateLimitError:
            time.sleep(3 * (attempt + 1))  # wait a little, then try again
        except APIConnectionError:
            raise LLMError("Could not reach the Groq API. Check your internet connection.")
        except APIStatusError as err:
            raise LLMError(f"Groq API error ({err.status_code}). Check your API key and model name.")
    raise LLMError("Groq rate limit reached. Wait a minute and try again.")


def parse_taxonomy(text: str):
    """Turn the text box (one tag per line) into a clean list without duplicates."""
    tags = []
    for line in text.splitlines():
        tag = line.strip()
        if tag and tag.lower() not in [t.lower() for t in tags]:
            tags.append(tag)
    return tags


def validate_dataframe(df: pd.DataFrame):
    """Return (clean_df, error_message). error_message is None when all is OK."""
    if df.empty:
        return None, "The uploaded file is empty. Please upload a CSV with paper rows."
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        return None, f"Missing required column(s): {', '.join(missing)}"

    df = df[REQUIRED_COLUMNS].copy()
    df["paper_id"] = df["paper_id"].astype(str).str.strip()
    df = df[df["abstract"].notna() & (df["abstract"].astype(str).str.strip() != "")]
    if df.empty:
        return None, "Every abstract is blank. Nothing to classify."
    if df["paper_id"].duplicated().any():
        return None, "paper_id must be unique, but duplicates were found."
    df["year"] = pd.to_numeric(df["year"], errors="coerce")
    df["keywords"] = df["keywords"].fillna("")
    return df.reset_index(drop=True), None


# ----------------------------------------------------------------------------
# 3. TAGGING + SUMMARY  (Rule-based + Structured prompting)
# ----------------------------------------------------------------------------
def parse_tag_output(raw: str, taxonomy):
    """Check the AI's JSON. Keep only tags that really are in the taxonomy."""
    data = json.loads(raw)  # raises an error if the AI did not return JSON
    summary = str(data.get("summary", "")).strip()
    if not summary:
        raise ValueError("The AI returned no summary.")

    lookup = {t.lower(): t for t in taxonomy}
    raw_tags = data.get("tags", [])
    if not isinstance(raw_tags, list):
        raw_tags = []
    tags = []
    for t in raw_tags:
        key = str(t).strip().lower()
        if key in lookup and lookup[key] not in tags:
            tags.append(lookup[key])
    return tags[:3], summary  # maximum 3 tags


def tag_one_paper(client, row, taxonomy):
    """Classify ONE paper. Only title, keywords and abstract are sent."""
    abstract = str(row["abstract"])[:MAX_ABSTRACT_CHARS]
    user_prompt = (
        load_prompt("tagging_user.txt")
        .replace("{taxonomy}", "\n".join(f"- {t}" for t in taxonomy))
        .replace("{title}", str(row["title"]))
        .replace("{keywords}", str(row["keywords"]) or "none")
        .replace("{abstract}", abstract)
    )
    try:
        raw = call_groq(client, load_prompt("tagging_system.txt"), user_prompt, json_mode=True)
        tags, summary = parse_tag_output(raw, taxonomy)
    except LLMError:
        raise  # connection / key problems stop the whole run
    except (ValueError, json.JSONDecodeError):
        return {"tags": [], "summary": "", "status": "invalid AI output"}

    return {
        "tags": tags if tags else [UNCLASSIFIED],
        "summary": summary,
        "status": "ok",
    }


# ----------------------------------------------------------------------------
# 4. SURVEY PARAGRAPH  (Contextual prompting + citation validation)
# ----------------------------------------------------------------------------
def validate_survey(text: str, allowed_ids: set):
    """Return a list of problems. An empty list means the paragraph is valid."""
    problems = []

    cited = set()
    for group in re.findall(r"\[([^\]]*)\]", text):
        for part in re.split(r"[,;]", group):
            if part.strip():
                cited.add(part.strip())

    if not cited:
        problems.append("it has no [paper_id] citations")
    unknown = sorted(cited - allowed_ids)
    if unknown:
        problems.append(f"it cites IDs that are not in the data: {', '.join(unknown)}")
    if re.search(r"\bet al\b", text, re.IGNORECASE) or re.search(
        r"\(\s*[A-Z][a-z]+,?\s+(19|20)\d{2}\s*\)", text
    ):
        problems.append("it mentions authors")
    if re.search(r"\bdoi\b|https?://|10\.\d{4,}/", text, re.IGNORECASE):
        problems.append("it contains a DOI or link")
    return problems


def make_survey(client, tag, papers: pd.DataFrame):
    """Ask the AI for a survey paragraph. Try up to 3 times if validation fails."""
    context = "\n".join(
        f"[{r.paper_id}] ({int(r.year) if pd.notna(r.year) else 'n.d.'}) {r.title}: {r.summary}"
        for r in papers.itertuples()
    )
    base_prompt = (
        load_prompt("survey_user.txt")
        .replace("{tag}", tag)
        .replace("{papers}", context)
    )
    allowed_ids = set(papers["paper_id"].astype(str))

    extra = ""
    problems = []
    for attempt in range(3):
        text = call_groq(
            client,
            load_prompt("survey_system.txt"),
            base_prompt + extra,
            temperature=0.3,
        ).strip()
        problems = validate_survey(text, allowed_ids)
        if not problems:
            return text, []
        extra = (
            "\n\nYour previous answer was rejected because "
            + "; ".join(problems)
            + ". Write it again and follow the rules exactly."
        )
    return None, problems


# ----------------------------------------------------------------------------
# 5. THE APP SCREEN
# ----------------------------------------------------------------------------
st.title("📚 Research Abstract Topic Classifier")
st.caption(
    "Upload paper abstracts, tag them by topic, get plain-language summaries "
    "and a literature-survey paragraph."
)

# ---- Sidebar: taxonomy + settings ------------------------------------------
with st.sidebar:
    st.header("⚙️ Settings")
    taxonomy_text = st.text_area(
        "Topic taxonomy (one tag per line)",
        value="\n".join(DEFAULT_TAXONOMY),
        height=200,
    )
    taxonomy = parse_taxonomy(taxonomy_text)
    max_papers = st.number_input(
        "Max papers to process now", min_value=1, max_value=500, value=60, step=5
    )
    st.write(f"**Model:** `{MODEL_NAME}`")
    if get_api_key():
        st.success("API key found")
    else:
        st.error("GROQ_API_KEY not found (use .env or Streamlit secrets)")

# ---- Step 1: upload + validate ---------------------------------------------
st.header("1️⃣ Upload your CSV")
uploaded = st.file_uploader("Choose paper_abstracts.csv", type=["csv"])

if uploaded is None:
    st.info("Upload a CSV with columns: " + ", ".join(REQUIRED_COLUMNS))
    st.stop()

try:
    raw_df = pd.read_csv(uploaded)
except pd.errors.EmptyDataError:
    st.error("The uploaded file is empty.")
    st.stop()
except Exception:
    st.error("Could not read this file as a CSV. Please check the file.")
    st.stop()

df, error = validate_dataframe(raw_df)
if error:
    st.error(error)
    st.stop()

# a new file means old results must be cleared
if st.session_state.get("file_name") != uploaded.name:
    st.session_state["file_name"] = uploaded.name
    st.session_state.pop("tagged", None)
    st.session_state.pop("survey", None)

st.success(f"Loaded {len(df)} papers.")
st.dataframe(df, use_container_width=True, height=250)

# ---- Step 2: counts with pandas --------------------------------------------
st.header("2️⃣ Paper counts")
col_a, col_b = st.columns(2)
with col_a:
    st.subheader("By year")
    by_year = df.dropna(subset=["year"]).astype({"year": int}).groupby("year").size()
    st.bar_chart(by_year)
with col_b:
    st.subheader("By venue")
    by_venue = df["venue"].value_counts()
    st.bar_chart(by_venue)

# ---- Step 3: run the AI tagging --------------------------------------------
st.header("3️⃣ Tag and summarize with AI")
if len(taxonomy) < 2:
    st.warning("Please enter at least 2 tags in the sidebar taxonomy.")
    st.stop()

if st.button("🚀 Tag & summarize papers", type="primary"):
    api_key = get_api_key()
    if not api_key:
        st.error("No GROQ_API_KEY found. Add it to .env (local) or Secrets (cloud).")
        st.stop()

    client = Groq(api_key=api_key)
    subset = df.head(int(max_papers))
    results = []
    progress = st.progress(0.0, text="Starting...")
    try:
        for i, row in enumerate(subset.to_dict("records")):
            result = tag_one_paper(client, row, taxonomy)
            results.append({**row, **result})
            progress.progress((i + 1) / len(subset), text=f"Processed {i + 1}/{len(subset)}")
    except LLMError as err:
        st.error(str(err))
        if not results:
            st.stop()
        st.warning("Showing the papers finished before the error.")
    progress.empty()

    out = pd.DataFrame(results)
    out["summary_words"] = out["summary"].str.split().str.len()
    st.session_state["tagged"] = out

tagged = st.session_state.get("tagged")
if tagged is None:
    st.info("Click the button to start tagging.")
    st.stop()

failed = (tagged["status"] != "ok").sum()
if failed:
    st.warning(f"{failed} paper(s) got invalid AI output and were skipped.")

# ---- Step 4: filters + table + trend chart ---------------------------------
st.header("4️⃣ Tagged papers")
ok = tagged[tagged["status"] == "ok"].copy()
if ok.empty:
    st.error("No papers were tagged successfully. Try again.")
    st.stop()

f1, f2, f3 = st.columns(3)
tag_options = sorted({t for tags in ok["tags"] for t in tags})
chosen_tags = f1.multiselect("Filter by tag", tag_options)
venue_options = sorted(ok["venue"].dropna().unique())
chosen_venues = f2.multiselect("Filter by venue", venue_options)
years = ok["year"].dropna().astype(int)
if years.min() < years.max():
    year_range = f3.slider("Year range", int(years.min()), int(years.max()),
                           (int(years.min()), int(years.max())))
else:
    year_range = (int(years.min()), int(years.max()))

view = ok
if chosen_tags:
    view = view[view["tags"].apply(lambda t: any(x in t for x in chosen_tags))]
if chosen_venues:
    view = view[view["venue"].isin(chosen_venues)]
view = view[view["year"].between(year_range[0], year_range[1])]

table = view[["paper_id", "title", "year", "venue", "tags", "summary", "summary_words"]].copy()
table["tags"] = table["tags"].apply(", ".join)
st.write(f"Showing **{len(table)}** of {len(ok)} papers")
st.dataframe(table, use_container_width=True)
st.download_button("⬇️ Download tagged table (CSV)", table.to_csv(index=False),
                   file_name="tagged_papers.csv", mime="text/csv")

st.subheader("📈 Topic trend by year")
exploded = ok.dropna(subset=["year"]).explode("tags")
trend = exploded.pivot_table(index="year", columns="tags", values="paper_id",
                             aggfunc="count", fill_value=0)
st.line_chart(trend)

# ---- Step 5: survey paragraph ----------------------------------------------
st.header("5️⃣ Literature-survey paragraph")
survey_tag = st.selectbox("Choose a tag", tag_options)
pool = ok[ok["tags"].apply(lambda t: survey_tag in t)].sort_values("year", ascending=False)
st.caption(f"{len(pool)} paper(s) have this tag. Up to {MAX_SURVEY_PAPERS} are sent to the AI.")

if st.button("📝 Generate survey paragraph"):
    if pool.empty:
        st.warning("No papers with this tag.")
    else:
        try:
            client = Groq(api_key=get_api_key())
            chosen = pool.head(MAX_SURVEY_PAPERS)
            with st.spinner("Writing survey paragraph..."):
                paragraph, problems = make_survey(client, survey_tag, chosen)
            if paragraph is None:
                st.error("The AI paragraph was rejected after 3 tries: " + "; ".join(problems))
            else:
                st.session_state["survey"] = (survey_tag, paragraph, list(chosen["paper_id"]))
        except LLMError as err:
            st.error(str(err))

if "survey" in st.session_state:
    tag_used, paragraph, ids = st.session_state["survey"]
    st.subheader(f"Survey: {tag_used}")
    st.write(paragraph)
    st.caption("✅ Every cited paper_id was checked against the uploaded CSV.")
    with st.expander("Papers sent to the AI"):
        st.write(", ".join(ids))
