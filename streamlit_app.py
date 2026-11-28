import json
import os
from datetime import date

import streamlit as st
from anthropic import Anthropic

MODEL = "claude-sonnet-5-5"

st.set_page_config(page_title="EduGenius AI", page_icon="🎓", layout="wide")

st.markdown(
    """
<style>
:root { --navy:#0f1b3d; --purple:#a78bfa; --ink:#e8ebf5; }
.stApp { background:#0b1230; color:var(--ink); }
[data-testid="stSidebar"] { background:#0f1b3d; border-right:1px solid #24305e; }
h1,h2,h3 { color:#fff; letter-spacing:-0.01em; }
.hero { padding:28px 32px; border-radius:16px; background:linear-gradient(135deg,#16245a,#0f1b3d);
        border:1px solid #2b3a7a; margin-bottom:18px; }
.hero h1 { margin:0 0 6px 0; font-size:2rem; }
.hero p { margin:0; color:#b9c0dc; }
.stButton>button { background:var(--purple); color:#0f1b3d; border:0; border-radius:10px; font-weight:600; }
.stButton>button:hover { background:#c4b5fd; color:#0f1b3d; }
.stTabs [data-baseweb="tab"] { color:#b9c0dc; }
.stTabs [aria-selected="true"] { color:var(--purple); }
</style>
<div class="hero">
  <h1>🎓 EduGenius AI</h1>
  <p>Your smart learning assistant: ask, practise, plan and revise in one place.</p>
</div>
""",
    unsafe_allow_html=True,
)


# ---------- helpers ----------
def api_key():
    key = st.session_state.get("key_input", "").strip()
    if key:
        return key
    try:
        return st.secrets["ANTHROPIC_API_KEY"]
    except Exception:
        return os.getenv("ANTHROPIC_API_KEY", "")


def ask(system, messages, max_tokens=1500):
    key = api_key()
    if not key:
        st.error("Add your Anthropic API key in the sidebar (or in Streamlit secrets) to use this feature.")
        st.stop()
    try:
        client = Anthropic(api_key=key)
        resp = client.messages.create(
            model=MODEL, max_tokens=max_tokens, system=system, messages=messages
        )
        return "".join(b.text for b in resp.content if b.type == "text")
    except Exception as e:
        st.error(f"The request failed: {e}")
        st.stop()


def parse_json(text):
    text = text.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    return json.loads(text)


# ---------- sidebar ----------
with st.sidebar:
    st.header("Settings")
    st.text_input("Anthropic API key", type="password", key="key_input",
                  help="Stored only in this session. For deployment, use Streamlit secrets.")
    level = st.selectbox("Your level", ["School", "College", "University", "Self-learner"], index=2)
    st.caption("EduGenius AI adapts explanations to your level.")

TUTOR = (
    f"You are EduGenius AI, a patient and accurate tutor for a {level} student. "
    "Explain step by step, use short examples, and use LaTeX ($...$) for maths. "
    "If you are unsure, say so instead of guessing."
)

tab_tutor, tab_quiz, tab_plan, tab_cards = st.tabs(
    ["AI Tutor", "Quiz Generator", "Study Planner", "Flashcards"]
)

# ---------- AI Tutor ----------
with tab_tutor:
    if "chat" not in st.session_state:
        st.session_state.chat = []
    for m in st.session_state.chat:
        with st.chat_message(m["role"]):
            st.markdown(m["content"])
    if prompt := st.chat_input("Ask any question, for example: explain eigenvalues simply"):
        st.session_state.chat.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                reply = ask(TUTOR, st.session_state.chat[-12:])
            st.markdown(reply)
        st.session_state.chat.append({"role": "assistant", "content": reply})
    if st.session_state.chat and st.button("Clear chat"):
        st.session_state.chat = []
        st.rerun()

# ---------- Quiz ----------
with tab_quiz:
    c1, c2, c3 = st.columns([3, 1, 1])
    topic = c1.text_input("Topic", placeholder="e.g. Linear programming", key="quiz_topic")
    n = c2.slider("Questions", 3, 10, 5)
    diff = c3.selectbox("Difficulty", ["Easy", "Medium", "Hard"], index=1)
    if st.button("Generate quiz") and topic:
        with st.spinner("Writing questions..."):
            raw = ask(
                TUTOR,
                [{"role": "user", "content":
                  f"Create {n} {diff} multiple-choice questions on '{topic}'. Return ONLY JSON: "
                  '[{"q":"...","options":["A","B","C","D"],"answer":0,"why":"..."}] '
                  "where answer is the index of the correct option."}],
                max_tokens=2500,
            )
        try:
            st.session_state.quiz = parse_json(raw)
            st.session_state.pop("score", None)
        except Exception:
            st.error("Could not read the quiz. Please try again.")
    if st.session_state.get("quiz"):
        for i, q in enumerate(st.session_state.quiz):
            st.radio(f"{i + 1}. {q['q']}", q["options"], index=None, key=f"ans_{i}")
        if st.button("Check answers"):
            score = 0
            for i, q in enumerate(st.session_state.quiz):
                picked = st.session_state.get(f"ans_{i}")
                right = q["options"][q["answer"]]
                if picked == right:
                    score += 1
                    st.success(f"Q{i + 1}: Correct. {q['why']}")
                else:
                    st.error(f"Q{i + 1}: Correct answer is “{right}”. {q['why']}")
            st.subheader(f"Score: {score} / {len(st.session_state.quiz)}")

# ---------- Planner ----------
with tab_plan:
    subjects = st.text_area("Subjects (one per line)", placeholder="Optimization Theory\nCryptography\nMachine Learning")
    p1, p2 = st.columns(2)
    hours = p1.number_input("Study hours per day", 1.0, 12.0, 3.0, 0.5)
    exam = p2.date_input("Exam / deadline", min_value=date.today())
    if st.button("Build my plan") and subjects.strip():
        days = max((exam - date.today()).days, 1)
        with st.spinner("Planning..."):
            plan = ask(
                TUTOR,
                [{"role": "user", "content":
                  f"Make a realistic study plan for these subjects:\n{subjects}\n"
                  f"I have {days} days and {hours} hours per day. Give a weekly table, "
                  "include revision and rest days, and keep it concise."}],
                max_tokens=2000,
            )
        st.markdown(plan)
        st.download_button("Download plan", plan, "study_plan.md")

# ---------- Flashcards ----------
with tab_cards:
    notes = st.text_area("Paste your notes", height=180)
    if st.button("Make flashcards") and notes.strip():
        with st.spinner("Creating flashcards..."):
            raw = ask(
                TUTOR,
                [{"role": "user", "content":
                  "Turn these notes into 8 flashcards. Return ONLY JSON: "
                  '[{"front":"...","back":"..."}]\n\n' + notes}],
                max_tokens=2000,
            )
        try:
            st.session_state.cards = parse_json(raw)
        except Exception:
            st.error("Could not read the flashcards. Please try again.")
    for i, c in enumerate(st.session_state.get("cards", []), 1):
        with st.expander(f"Card {i}: {c['front']}"):
            st.write(c["back"])
