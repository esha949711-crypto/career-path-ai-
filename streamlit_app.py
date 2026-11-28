import os
import re
import json
from datetime import date, timedelta

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

# Optional document libraries
try:
    from pypdf import PdfReader
except Exception:
    PdfReader = None

try:
    from docx import Document
except Exception:
    Document = None

# Optional Gemini SDK
try:
    from google import genai
    GEMINI_AVAILABLE = True
except Exception:
    GEMINI_AVAILABLE = False


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="EduGenius AI | Smart Learning Assistant",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# CUSTOM CSS — MIDNIGHT AURORA THEME
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
    --bg: #060914;
    --panel: #0d1224;
    --panel2: #11182d;
    --cyan: #31d7ff;
    --violet: #9b7cff;
    --green: #42e6a4;
    --text: #f4f7ff;
    --muted: #8994ae;
    --border: rgba(135, 154, 205, 0.16);
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at 10% 10%, rgba(49,215,255,0.10), transparent 28%),
        radial-gradient(circle at 90% 10%, rgba(155,124,255,0.11), transparent 30%),
        radial-gradient(circle at 50% 90%, rgba(66,230,164,0.06), transparent 30%),
        #060914;
    color: var(--text);
}

/* Remove default top spacing */
.block-container {
    max-width: 1500px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background:
        linear-gradient(180deg, #080d1c 0%, #0a1021 100%);
    border-right: 1px solid rgba(91, 211, 255, 0.12);
}

section[data-testid="stSidebar"] > div {
    padding-top: 2rem;
}

section[data-testid="stSidebar"] .stMarkdown {
    color: var(--text);
}

/* Sidebar navigation buttons */
div[data-testid="stSidebar"] .stButton > button {
    width: 100%;
    text-align: left;
    background: transparent;
    border: 1px solid transparent;
    color: #9ba7c2;
    border-radius: 12px;
    padding: 0.65rem 0.9rem;
    font-size: 0.94rem;
    transition: all 0.2s ease;
}

div[data-testid="stSidebar"] .stButton > button:hover {
    color: #ffffff;
    background: rgba(49, 215, 255, 0.07);
    border-color: rgba(49, 215, 255, 0.16);
    transform: translateX(3px);
}

/* Main headings */
h1, h2, h3 {
    font-family: 'Space Grotesk', sans-serif !important;
    color: #f7f9ff !important;
    letter-spacing: -0.02em;
}

h1 {
    font-size: 3rem !important;
}

h2 {
    font-size: 2rem !important;
}

h3 {
    font-size: 1.25rem !important;
}

/* Paragraph */
p, li {
    color: #aab4ca;
}

/* Buttons */
.stButton > button {
    border-radius: 12px;
    min-height: 44px;
    padding: 0.6rem 1.2rem;
    font-weight: 600;
    color: #ffffff;
    background:
        linear-gradient(135deg, rgba(49,215,255,0.15), rgba(155,124,255,0.15));
    border: 1px solid rgba(110, 212, 255, 0.25);
    transition: all 0.2s ease;
}

.stButton > button:hover {
    border-color: rgba(49,215,255,0.7);
    box-shadow:
        0 0 25px rgba(49,215,255,0.12),
        inset 0 0 20px rgba(155,124,255,0.05);
    transform: translateY(-2px);
}

/* Primary buttons */
button[kind="primary"] {
    background:
        linear-gradient(135deg, #18bde8 0%, #7467ed 100%) !important;
    border: none !important;
    color: white !important;
    box-shadow: 0 8px 30px rgba(49,215,255,0.15);
}

button[kind="primary"]:hover {
    box-shadow: 0 12px 38px rgba(120,105,255,0.25);
}

/* Inputs */
.stTextInput input,
.stTextArea textarea,
.stNumberInput input,
.stSelectbox div[data-baseweb="select"],
.stMultiSelect div[data-baseweb="select"] {
    background: rgba(13,18,36,0.85) !important;
    color: #f5f7ff !important;
    border: 1px solid rgba(130,150,205,0.18) !important;
    border-radius: 12px !important;
}

.stTextInput input:focus,
.stTextArea textarea:focus {
    border-color: rgba(49,215,255,0.7) !important;
    box-shadow: 0 0 0 1px rgba(49,215,255,0.15) !important;
}

/* File uploader */
section[data-testid="stFileUploaderDropzone"] {
    background:
        linear-gradient(135deg,
        rgba(49,215,255,0.045),
        rgba(155,124,255,0.045));
    border: 1px dashed rgba(49,215,255,0.35);
    border-radius: 16px;
}

/* Tabs */
button[data-baseweb="tab"] {
    color: #8f9ab4 !important;
    font-weight: 600;
}

button[data-baseweb="tab"][aria-selected="true"] {
    color: #ffffff !important;
}

div[data-baseweb="tab-highlight"] {
    background: linear-gradient(90deg, #31d7ff, #9b7cff) !important;
}

/* Metric */
div[data-testid="stMetric"] {
    background:
        linear-gradient(145deg,
        rgba(14,21,43,0.95),
        rgba(11,17,34,0.85));
    border: 1px solid rgba(127,148,202,0.13);
    border-radius: 18px;
    padding: 1.1rem;
    box-shadow: 0 15px 40px rgba(0,0,0,0.16);
}

div[data-testid="stMetricLabel"] {
    color: #8995af !important;
}

div[data-testid="stMetricValue"] {
    color: #ffffff !important;
}

/* Alerts */
div[data-testid="stAlert"] {
    border-radius: 14px;
}

/* Divider */
hr {
    border-color: rgba(130,150,205,0.10) !important;
}

/* Hide Streamlit branding */
#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

header {
    background: transparent !important;
}


/* =========================================================
   CUSTOM CARDS
   ========================================================= */

.hero {
    position: relative;
    overflow: hidden;
    padding: 3.2rem 3rem;
    border-radius: 28px;
    border: 1px solid rgba(117, 175, 255, 0.15);
    background:
        radial-gradient(circle at 80% 20%,
            rgba(155,124,255,0.22),
            transparent 30%),
        radial-gradient(circle at 20% 70%,
            rgba(49,215,255,0.16),
            transparent 35%),
        linear-gradient(135deg,
            rgba(15,23,48,0.98),
            rgba(8,14,29,0.95));
    box-shadow:
        0 25px 80px rgba(0,0,0,0.25),
        inset 0 0 80px rgba(49,215,255,0.015);
}

.hero::after {
    content: "";
    position: absolute;
    width: 280px;
    height: 280px;
    right: -120px;
    top: -130px;
    border-radius: 50%;
    background: rgba(49,215,255,0.12);
    filter: blur(60px);
}

.hero h1 {
    font-size: 3.4rem !important;
    margin-bottom: 0.6rem;
    background: linear-gradient(
        90deg,
        #ffffff 0%,
        #5de2ff 45%,
        #b69cff 100%
    );
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero p {
    max-width: 750px;
    font-size: 1.05rem;
    line-height: 1.8;
    color: #aab6d0;
}

.eyebrow {
    display: inline-flex;
    padding: 0.4rem 0.8rem;
    border-radius: 999px;
    border: 1px solid rgba(49,215,255,0.22);
    background: rgba(49,215,255,0.06);
    color: #5cddff;
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin-bottom: 1rem;
}

.section-title {
    margin-top: 2rem;
    margin-bottom: 1rem;
}

.glass-card {
    background:
        linear-gradient(145deg,
            rgba(16,23,45,0.92),
            rgba(10,16,33,0.90));
    border: 1px solid rgba(128,149,204,0.13);
    border-radius: 20px;
    padding: 1.4rem;
    height: 100%;
    box-shadow: 0 18px 50px rgba(0,0,0,0.14);
    transition: all 0.25s ease;
}

.glass-card:hover {
    border-color: rgba(49,215,255,0.28);
    transform: translateY(-4px);
    box-shadow:
        0 25px 60px rgba(0,0,0,0.20),
        0 0 35px rgba(49,215,255,0.035);
}

.feature-icon {
    width: 48px;
    height: 48px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 14px;
    background:
        linear-gradient(135deg,
            rgba(49,215,255,0.14),
            rgba(155,124,255,0.15));
    border: 1px solid rgba(104,210,255,0.15);
    font-size: 1.35rem;
    margin-bottom: 1rem;
}

.feature-title {
    color: #ffffff;
    font-size: 1.05rem;
    font-weight: 700;
    margin-bottom: 0.45rem;
}

.feature-text {
    color: #8f9ab3;
    font-size: 0.9rem;
    line-height: 1.6;
}

.status-pill {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    padding: 0.35rem 0.75rem;
    border-radius: 999px;
    background: rgba(66,230,164,0.08);
    border: 1px solid rgba(66,230,164,0.18);
    color: #6cebb4;
    font-size: 0.78rem;
    font-weight: 600;
}

.status-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #42e6a4;
    box-shadow: 0 0 10px #42e6a4;
}

.small-label {
    color: #77839e;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    font-size: 0.68rem;
    font-weight: 700;
}

.big-number {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 2rem;
    font-weight: 700;
    color: white;
}

.ai-bubble {
    background:
        linear-gradient(135deg,
            rgba(49,215,255,0.08),
            rgba(155,124,255,0.07));
    border: 1px solid rgba(106,184,255,0.14);
    border-radius: 16px;
    padding: 1rem 1.1rem;
    margin-bottom: 0.7rem;
}

.footer {
    margin-top: 4rem;
    padding-top: 1.5rem;
    border-top: 1px solid rgba(130,150,205,0.10);
    text-align: center;
    color: #68738b;
    font-size: 0.8rem;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# GEMINI SETUP
# =========================================================

def get_api_key():
    try:
        if "GEMINI_API_KEY" in st.secrets:
            return st.secrets["GEMINI_API_KEY"]
    except Exception:
        pass

    return os.getenv("GEMINI_API_KEY")


def get_model():
    try:
        if "GEMINI_MODEL" in st.secrets:
            return st.secrets["GEMINI_MODEL"]
    except Exception:
        pass

    return os.getenv(
        "GEMINI_MODEL",
        "gemini-2.5-flash"
    )


API_KEY = get_api_key()
MODEL_NAME = get_model()

gemini_client = None

if API_KEY and GEMINI_AVAILABLE:
    try:
        gemini_client = genai.Client(api_key=API_KEY)
    except Exception:
        gemini_client = None


# =========================================================
# SESSION STATE
# =========================================================

defaults = {
    "page": "Dashboard",
    "student_name": "Student",
    "subject": "Mathematics",
    "level": "Undergraduate",
    "chat_history": [],
    "study_plan": [],
    "quiz_data": None,
    "quiz_answers": {},
    "quiz_score": None,
    "documents": {},
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# =========================================================
# AI HELPER
# =========================================================

def ask_ai(prompt, fallback=None):
    """
    Calls Gemini if configured.
    Otherwise returns a useful demo response.
    """

    if gemini_client is None:
        return fallback or (
            "EduGenius Demo Mode is active. Add your Gemini API key "
            "to enable live AI responses."
        )

    try:
        response = gemini_client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        text = getattr(response, "text", None)

        if text:
            return text.strip()

    except Exception as e:
        return (
            f"AI service temporarily unavailable.\n\n"
            f"Please check your Gemini API configuration.\n\n"
            f"Technical detail: {str(e)[:180]}"
        )

    return fallback or "No AI response was generated."


# =========================================================
# DOCUMENT EXTRACTION
# =========================================================

def extract_text(uploaded_file):

    if uploaded_file is None:
        return ""

    filename = uploaded_file.name.lower()

    try:

        if filename.endswith(".pdf"):

            if PdfReader is None:
                return "PDF reader library is not installed."

            reader = PdfReader(uploaded_file)

            pages = []

            for page in reader.pages:
                pages.append(page.extract_text() or "")

            return "\n".join(pages)

        elif filename.endswith(".docx"):

            if Document is None:
                return "DOCX reader library is not installed."

            doc = Document(uploaded_file)

            return "\n".join(
                paragraph.text
                for paragraph in doc.paragraphs
            )

        elif filename.endswith((".txt", ".md")):

            return uploaded_file.getvalue().decode(
                "utf-8",
                errors="ignore"
            )

    except Exception as e:
        return f"Could not read document: {e}"

    return ""


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("""
    <div style="padding:0 8px 20px 8px;">

        <div style="
            font-family:'Space Grotesk';
            font-size:1.35rem;
            font-weight:700;
            color:white;">
            Edu<span style="color:#31d7ff;">Genius</span>
            <span style="color:#9b7cff;"> AI</span>
        </div>

        <div style="
            color:#6f7b96;
            font-size:0.72rem;
            margin-top:5px;">
            SMART LEARNING INTELLIGENCE
        </div>

    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    pages = [
        ("⌂", "Dashboard"),
        ("◈", "Learning Assessment"),
        ("✦", "AI Study Tutor"),
        ("◷", "Study Planner"),
        ("◇", "Quiz Generator"),
        ("▣", "Document Analyzer"),
        ("◉", "Learning Analytics"),
    ]

    for icon, page_name in pages:

        if st.button(
            f"{icon}  {page_name}",
            key=f"nav_{page_name}",
            use_container_width=True
        ):
            st.session_state.page = page_name
            st.rerun()

    st.markdown("---")

    status = (
        "AI CONNECTED"
        if gemini_client
        else "DEMO MODE"
    )

    st.markdown(f"""
    <div class="status-pill">
        <span class="status-dot"></span>
        {status}
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="
        margin-top:14px;
        font-size:0.72rem;
        color:#64708a;
        line-height:1.6;">
        Gemini-powered learning workspace<br>
        Designed for students & self-learners
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# TOP STATUS BAR
# =========================================================

col1, col2 = st.columns([5, 1])

with col1:
    st.markdown("""
    <div style="
        color:#64708a;
        font-size:0.75rem;
        letter-spacing:0.08em;">
        EDU INTELLIGENCE PLATFORM / 2026
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(
        '<div style="text-align:right;color:#73809a;font-size:.78rem;">'
        + date.today().strftime("%d %b %Y")
        + "</div>",
        unsafe_allow_html=True
    )


# =========================================================
# DASHBOARD
# =========================================================

def dashboard():

    st.markdown("""
    <div class="hero">

        <div class="eyebrow">
            ✦ AI-Powered Learning Environment
        </div>

        <h1>Learn Smarter.<br>Understand Deeper.</h1>

        <p>
            EduGenius AI transforms your study workflow with
            intelligent tutoring, personalized planning, adaptive
            quizzes, document analysis and learning analytics.
        </p>

    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("Learning Progress", "78%", "+8%")

    with c2:
        st.metric("Study Sessions", "24", "+5")

    with c3:
        st.metric("Quiz Accuracy", "86%", "+4%")

    with c4:
        st.metric("Topics Mastered", "17", "+3")

    st.markdown("""
    <div class="section-title">
        <h2>Learning Intelligence</h2>
    </div>
    """, unsafe_allow_html=True)

    features = [
        ("✦", "AI Study Tutor",
         "Ask questions and receive clear explanations adapted to your learning level."),

        ("◷", "Smart Study Planner",
         "Build a structured study schedule around subjects, goals and available time."),

        ("◇", "Adaptive Quiz Generator",
         "Generate practice MCQs with configurable subject, difficulty and question count."),

        ("▣", "Document Intelligence",
         "Upload study material and convert it into summaries, notes and practice questions."),

        ("◉", "Learning Analytics",
         "Understand progress, accuracy, study patterns and subject performance."),

        ("◎", "Personalized Learning",
         "Keep your learning profile and generate recommendations based on your goals.")
    ]

    cols = st.columns(3)

    for i, (icon, title, description) in enumerate(features):

        with cols[i % 3]:

            st.markdown(f"""
            <div class="glass-card">

                <div class="feature-icon">
                    {icon}
                </div>

                <div class="feature-title">
                    {title}
                </div>

                <div class="feature-text">
                    {description}
                </div>

            </div>

            <br>
            """, unsafe_allow_html=True)

    st.markdown("""
    <div class="section-title">
        <h2>Learning Snapshot</h2>
    </div>
    """, unsafe_allow_html=True)

    left, right = st.columns([1.4, 1])

    with left:

        days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        study = [1.2, 1.8, 1.5, 2.4, 2.0, 3.1, 2.6]

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=days,
                y=study,
                mode="lines+markers",
                line=dict(width=3),
                marker=dict(size=8),
                fill="tozeroy"
            )
        )

        fig.update_layout(
            title="Weekly Study Activity",
            height=350,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#9aa6bf"),
            xaxis=dict(gridcolor="rgba(130,150,205,.08)"),
            yaxis=dict(
                title="Hours",
                gridcolor="rgba(130,150,205,.08)"
            ),
            margin=dict(l=20, r=20, t=50, b=20)
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with right:

        st.markdown("""
        <div class="glass-card">

            <div class="small-label">
                Current Focus
            </div>

            <div style="
                font-family:'Space Grotesk';
                font-size:1.5rem;
                color:white;
                margin-top:8px;">
                Mathematics
            </div>

            <div style="
                color:#8995af;
                margin-top:8px;
                line-height:1.6;">
                Continue working on optimization,
                probability and machine learning fundamentals.
            </div>

            <br>

            <div class="small-label">
                Recommended
            </div>

            <div style="color:#cbd3e5;margin-top:8px;">
                • Complete 15 MCQs<br>
                • Review weak topics<br>
                • Study for 90 minutes
            </div>

        </div>
        """, unsafe_allow_html=True)


# =========================================================
# LEARNING ASSESSMENT
# =========================================================

def learning_assessment():

    st.markdown("""
    <div class="hero">

        <div class="eyebrow">
            Learning Profile
        </div>

        <h1>Know Your Learning Style</h1>

        <p>
            Create a learning profile so EduGenius can personalize
            your study recommendations.
        </p>

    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    with st.form("assessment_form"):

        c1, c2 = st.columns(2)

        with c1:

            name = st.text_input(
                "Student Name",
                value=st.session_state.student_name
            )

            subject = st.selectbox(
                "Primary Subject",
                [
                    "Mathematics",
                    "Computer Science",
                    "Machine Learning",
                    "Physics",
                    "Statistics",
                    "Business",
                    "Other"
                ]
            )

        with c2:

            level = st.selectbox(
                "Academic Level",
                [
                    "School",
                    "Intermediate",
                    "Undergraduate",
                    "Graduate",
                    "Professional"
                ]
            )

            hours = st.slider(
                "Daily Study Time",
                1,
                10,
                2
            )

        goals = st.multiselect(
            "Learning Goals",
            [
                "Exam Preparation",
                "Concept Understanding",
                "Assignments",
                "Research",
                "Career Skills",
                "Interview Preparation",
                "Competitive Exams"
            ]
        )

        submitted = st.form_submit_button(
            "Save Learning Profile",
            type="primary"
        )

        if submitted:

            st.session_state.student_name = name
            st.session_state.subject = subject
            st.session_state.level = level

            st.success(
                "Learning profile saved successfully."
            )

            st.info(
                f"EduGenius will focus your learning around "
                f"{subject} at {level} level."
            )


# =========================================================
# AI STUDY TUTOR
# =========================================================

def ai_tutor():

    st.markdown("""
    <div class="hero">

        <div class="eyebrow">
            AI Study Tutor
        </div>

        <h1>Ask. Understand. Master.</h1>

        <p>
            Your personal AI tutor for explanations,
            examples, problem-solving and revision.
        </p>

    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    with c1:
        topic = st.text_input(
            "Topic",
            placeholder="e.g. Linear Programming"
        )

    with c2:
        difficulty = st.selectbox(
            "Difficulty",
            ["Beginner", "Intermediate", "Advanced"]
        )

    with c3:
        language = st.selectbox(
            "Explanation Language",
            ["English", "Simple English", "Roman Urdu"]
        )

    question = st.text_area(
        "Your Question",
        placeholder="Ask your question here...",
        height=130
    )

    if st.button(
        "✦ Generate Explanation",
        type="primary"
    ):

        if not question.strip():

            st.warning(
                "Please enter a question first."
            )

        else:

            prompt = f"""
You are EduGenius AI, an expert educational tutor.

Student level:
{st.session_state.level}

Subject:
{st.session_state.subject}

Topic:
{topic}

Difficulty:
{difficulty}

Preferred language:
{language}

Student question:
{question}

Give a highly accurate educational answer.

Rules:
1. Explain the concept clearly.
2. Use simple language.
3. Give a practical example.
4. If mathematics is involved, show formulas.
5. Show calculations step-by-step when appropriate.
6. Do not invent facts.
7. End with 2 short revision points.
"""

            answer = ask_ai(
                prompt,
                fallback=f"""
### Concept Explanation

Your question is about **{topic or 'the selected topic'}**.

EduGenius Demo Mode can provide the structure of an
AI explanation here. Connect your Gemini API key for
live personalized responses.

**Question:**  
{question}

**Recommended approach:**
1. Identify the key concept.
2. Write the governing formula or definition.
3. Work through a simple example.
4. Check the final result.
"""
            )

            st.markdown("""
            <div class="ai-bubble">
                <div class="small-label">
                    EDU GENIUS RESPONSE
                </div>
            </div>
            """, unsafe_allow_html=True)

            st.markdown(answer)


# =========================================================
# STUDY PLANNER
# =========================================================

def study_planner():

    st.markdown("""
    <div class="hero">

        <div class="eyebrow">
            Intelligent Planning
        </div>

        <h1>Build Your Study Roadmap</h1>

        <p>
            Generate a practical study schedule based on
            your goals, available time and deadline.
        </p>

    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    with c1:

        subjects = st.text_area(
            "Subjects / Topics",
            placeholder="Mathematics\nMachine Learning\nStatistics"
        )

        daily_hours = st.slider(
            "Daily Study Hours",
            1,
            10,
            2
        )

    with c2:

        days = st.slider(
            "Plan Duration (Days)",
            1,
            30,
            7
        )

        goal = st.text_input(
            "Main Goal",
            placeholder="Prepare for final examination"
        )

    if st.button(
        "◷ Generate Study Plan",
        type="primary"
    ):

        if not subjects.strip():

            st.warning(
                "Enter at least one subject or topic."
            )

        else:

            prompt = f"""
Create a realistic {days}-day study plan.

Subjects:
{subjects}

Daily available hours:
{daily_hours}

Goal:
{goal}

Student level:
{st.session_state.level}

Create a concise day-by-day plan.
Include:
- topic
- study activity
- estimated time
- revision task
- practice task
"""

            result = ask_ai(
                prompt,
                fallback=f"""
## {days}-Day Study Plan

**Goal:** {goal or "Improve academic performance"}

**Daily Study Time:** {daily_hours} hours

### Recommended Routine

**Day 1**
- Review fundamentals
- Identify weak areas
- Practice basic questions

**Day 2**
- Study core concepts
- Solve worked examples
- Create short notes

**Day 3**
- Continue advanced concepts
- Practice problems
- Review mistakes

**Day 4**
- Mixed practice
- Active recall
- Topic revision

**Day 5**
- Difficult questions
- Timed practice
- Error correction

**Day 6**
- Full revision
- Practice test
- Review weak topics

**Day 7**
- Final revision
- Formula/concept review
- Light practice
"""
            )

            st.markdown(result)


# =========================================================
# QUIZ GENERATOR
# =========================================================

def quiz_generator():

    st.markdown("""
    <div class="hero">

        <div class="eyebrow">
            Adaptive Practice
        </div>

        <h1>Generate Your Own Quiz</h1>

        <p>
            Create MCQ-based practice tests and measure
            your understanding instantly.
        </p>

    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    with c1:
        topic = st.text_input(
            "Quiz Topic",
            value=st.session_state.subject
        )

    with c2:
        difficulty = st.selectbox(
            "Difficulty",
            ["Easy", "Medium", "Hard"]
        )

    with c3:
        count = st.selectbox(
            "Questions",
            [5, 10, 15]
        )

    if st.button(
        "◇ Generate Quiz",
        type="primary"
    ):

        prompt = f"""
Generate {count} multiple-choice questions about:

Topic: {topic}
Difficulty: {difficulty}
Student level: {st.session_state.level}

Return ONLY valid JSON.

Format:
[
  {{
    "question": "Question",
    "options": ["A", "B", "C", "D"],
    "answer": 0,
    "explanation": "Short explanation"
  }}
]

The answer must be the zero-based index.
Ensure all questions are educationally accurate.
"""

        raw = ask_ai(
            prompt,
            fallback=""
        )

        quiz = None

        if raw:

            try:

                cleaned = raw.strip()

                cleaned = re.sub(
                    r"```json|```",
                    "",
                    cleaned
                ).strip()

                quiz = json.loads(cleaned)

            except Exception:
                quiz = None

        if quiz is None:

            quiz = []

            for i in range(count):

                quiz.append({
                    "question": f"Demo Question {i+1}: Which option best describes {topic}?",
                    "options": [
                        "A concept related to the topic",
                        "An unrelated concept",
                        "A random statement",
                        "None of these"
                    ],
                    "answer": 0,
                    "explanation":
                        "Demo question. Connect Gemini to generate real AI questions."
                })

        st.session_state.quiz_data = quiz
        st.session_state.quiz_answers = {}
        st.session_state.quiz_score = None

    quiz = st.session_state.quiz_data

    if quiz:

        st.markdown("---")

        with st.form("quiz_form"):

            answers = {}

            for i, q in enumerate(quiz):

                st.markdown(
                    f"### {i+1}. {q['question']}"
                )

                selected = st.radio(
                    "Choose an answer",
                    q["options"],
                    key=f"quiz_{i}"
                )

                answers[i] = q["options"].index(
                    selected
                )

                st.markdown("---")

            submitted = st.form_submit_button(
                "Check My Score",
                type="primary"
            )

        if submitted:

            score = 0

            for i, q in enumerate(quiz):

                if answers[i] == q["answer"]:
                    score += 1

            st.session_state.quiz_score = score

        if st.session_state.quiz_score is not None:

            score = st.session_state.quiz_score
            total = len(quiz)
            percentage = round(
                (score / total) * 100
            )

            if percentage >= 80:
                message = "Excellent performance. You have strong understanding."
            elif percentage >= 60:
                message = "Good progress. Review the questions you missed."
            else:
                message = "Keep practicing. Focus on your weak concepts."

            st.success(
                f"Score: {score}/{total} — {percentage}%"
            )

            st.info(message)


# =========================================================
# DOCUMENT ANALYZER
# =========================================================

def document_analyzer():

    st.markdown("""
    <div class="hero">

        <div class="eyebrow">
            Document Intelligence
        </div>

        <h1>Turn Notes Into Knowledge</h1>

        <p>
            Upload academic material and use AI to summarize,
            explain and generate practice questions.
        </p>

    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    uploaded = st.file_uploader(
        "Upload your study material",
        type=["pdf", "docx", "txt", "md"]
    )

    if uploaded:

        text = extract_text(uploaded)

        if not text.strip():

            st.error(
                "No readable text was found in the document."
            )

            return

        st.success(
            f"Document loaded: {uploaded.name}"
        )

        with st.expander("Preview extracted content"):

            st.text(
                text[:5000]
            )

        action = st.selectbox(
            "Choose an AI action",
            [
                "Summarize",
                "Create Revision Notes",
                "Generate Practice Questions",
                "Explain Difficult Concepts"
            ]
        )

        if st.button(
            "✦ Analyze Document",
            type="primary"
        ):

            instruction = {
                "Summarize":
                    "Create a concise but complete summary.",

                "Create Revision Notes":
                    "Create structured exam-focused revision notes.",

                "Generate Practice Questions":
                    "Generate 10 useful practice questions from the material.",

                "Explain Difficult Concepts":
                    "Identify difficult concepts and explain each clearly."
            }[action]

            prompt = f"""
You are an expert academic assistant.

Task:
{instruction}

Student level:
{st.session_state.level}

Study material:
{text[:20000]}
"""

            result = ask_ai(
                prompt,
                fallback=f"""
## {action}

The document **{uploaded.name}** was successfully extracted.

In Demo Mode, connect your Gemini API key to generate
AI-powered document analysis.

### Extracted Content Preview

{text[:3000]}
"""
            )

            st.markdown("---")
            st.markdown(result)


# =========================================================
# LEARNING ANALYTICS
# =========================================================

def learning_analytics():

    st.markdown("""
    <div class="hero">

        <div class="eyebrow">
            Performance Intelligence
        </div>

        <h1>Understand Your Progress</h1>

        <p>
            Visualize learning activity, subject performance
            and areas requiring additional attention.
        </p>

    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric(
            "Overall Progress",
            "78%",
            "+8%"
        )

    with c2:
        st.metric(
            "Average Accuracy",
            "86%",
            "+4%"
        )

    with c3:
        st.metric(
            "Study Streak",
            "12 days",
            "+2"
        )

    with c4:
        st.metric(
            "Weak Topics",
            "3",
            "-2"
        )

    st.markdown("<br>", unsafe_allow_html=True)

    left, right = st.columns(2)

    with left:

        subjects = [
            "Mathematics",
            "ML",
            "Statistics",
            "Programming",
            "Physics"
        ]

        scores = [
            88,
            82,
            76,
            91,
            68
        ]

        fig = go.Figure(
            go.Bar(
                x=scores,
                y=subjects,
                orientation="h",
                text=[f"{x}%" for x in scores],
                textposition="auto"
            )
        )

        fig.update_layout(
            title="Subject Performance",
            height=400,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#9aa6bf"),
            xaxis=dict(
                range=[0, 100],
                gridcolor="rgba(130,150,205,.08)"
            ),
            yaxis=dict(
                gridcolor="rgba(130,150,205,.05)"
            )
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with right:

        labels = [
            "Concept Understanding",
            "Practice",
            "Revision",
            "Problem Solving"
        ]

        values = [
            82,
            91,
            72,
            86
        ]

        fig = go.Figure(
            go.Scatterpolar(
                r=values,
                theta=labels,
                fill="toself"
            )
        )

        fig.update_layout(
            title="Learning Skill Profile",
            height=400,
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#9aa6bf"),
            polar=dict(
                bgcolor="rgba(0,0,0,0)",
                radialaxis=dict(
                    visible=True,
                    range=[0, 100]
                )
            )
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.markdown("""
    <div class="glass-card">

        <div class="small-label">
            AI INSIGHT
        </div>

        <div style="
            color:white;
            font-size:1.05rem;
            margin-top:8px;">
            Your strongest area is problem solving.
        </div>

        <div style="
            color:#8f9ab3;
            margin-top:8px;
            line-height:1.7;">
            Focus your next study sessions on revision and
            Physics fundamentals. Short daily practice sessions
            can help improve consistency.
        </div>

    </div>
    """, unsafe_allow_html=True)


# =========================================================
# ROUTER
# =========================================================

page = st.session_state.page

if page == "Dashboard":
    dashboard()

elif page == "Learning Assessment":
    learning_assessment()

elif page == "AI Study Tutor":
    ai_tutor()

elif page == "Study Planner":
    study_planner()

elif page == "Quiz Generator":
    quiz_generator()

elif page == "Document Analyzer":
    document_analyzer()

elif page == "Learning Analytics":
    learning_analytics()


# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="footer">
    <b style="color:#aeb9d1;">EduGenius AI</b>
    &nbsp;·&nbsp;
    Smart Learning Intelligence Platform
    &nbsp;·&nbsp;
    Built with Streamlit + Gemini + Python
</div>
""", unsafe_allow_html=True)
