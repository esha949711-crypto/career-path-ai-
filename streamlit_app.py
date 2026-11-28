import os
import json
import re
from datetime import date

import pandas as pd
import plotly.graph_objects as go
import streamlit as st


# =========================================================
# OPTIONAL LIBRARIES
# =========================================================

try:
    from pypdf import PdfReader
except ImportError:
    PdfReader = None

try:
    from docx import Document
except ImportError:
    Document = None

try:
    from google import genai
except ImportError:
    genai = None


# =========================================================
# STREAMLIT CONFIG
# =========================================================

st.set_page_config(
    page_title="EduGenius AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)


# =========================================================
# PROFESSIONAL AURORA THEME
# =========================================================

st.markdown(
    """
    <style>

    @import url(
        'https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap'
    );

    :root {
        --bg: #060914;
        --card: #0d1427;
        --card2: #111a32;
        --cyan: #31d7ff;
        --violet: #9b7cff;
        --green: #42e6a4;
        --white: #f7f9ff;
        --muted: #8d99b2;
        --border: rgba(130, 155, 210, 0.15);
    }

    html, body, [class*="css"] {
        font-family: "DM Sans", sans-serif;
    }

    .stApp {
        background:
            radial-gradient(
                circle at 8% 5%,
                rgba(49, 215, 255, 0.10),
                transparent 28%
            ),
            radial-gradient(
                circle at 92% 8%,
                rgba(155, 124, 255, 0.12),
                transparent 30%
            ),
            radial-gradient(
                circle at 50% 90%,
                rgba(66, 230, 164, 0.05),
                transparent 30%
            ),
            #060914;
        color: var(--white);
    }

    .block-container {
        max-width: 1500px;
        padding-top: 2rem;
        padding-bottom: 4rem;
    }

    /* Sidebar */

    section[data-testid="stSidebar"] {
        background:
            linear-gradient(
                180deg,
                #080d1c 0%,
                #0a1021 100%
            );
        border-right: 1px solid rgba(49, 215, 255, 0.10);
    }

    section[data-testid="stSidebar"] .stButton > button {
        width: 100%;
        text-align: left;
        background: transparent;
        color: #9aa6bf;
        border: 1px solid transparent;
        border-radius: 12px;
        min-height: 42px;
        transition: 0.2s ease;
    }

    section[data-testid="stSidebar"] .stButton > button:hover {
        color: white;
        background: rgba(49, 215, 255, 0.06);
        border-color: rgba(49, 215, 255, 0.15);
        transform: translateX(3px);
    }

    /* Typography */

    h1, h2, h3 {
        font-family: "Space Grotesk", sans-serif !important;
        color: var(--white) !important;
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

    p {
        color: #aab5ca;
    }

    /* Buttons */

    .stButton > button {
        color: white;
        background:
            linear-gradient(
                135deg,
                rgba(49, 215, 255, 0.12),
                rgba(155, 124, 255, 0.13)
            );
        border: 1px solid rgba(110, 212, 255, 0.25);
        border-radius: 12px;
        min-height: 44px;
        font-weight: 600;
        transition: all 0.2s ease;
    }

    .stButton > button:hover {
        border-color: rgba(49, 215, 255, 0.65);
        box-shadow: 0 0 30px rgba(49, 215, 255, 0.10);
        transform: translateY(-2px);
    }

    /* Inputs */

    .stTextInput input,
    .stTextArea textarea {
        background: rgba(10, 16, 33, 0.95) !important;
        color: white !important;
        border: 1px solid rgba(130, 155, 210, 0.17) !important;
        border-radius: 12px !important;
    }

    .stTextInput input:focus,
    .stTextArea textarea:focus {
        border-color: rgba(49, 215, 255, 0.65) !important;
        box-shadow: 0 0 0 1px rgba(49, 215, 255, 0.12) !important;
    }

    /* Selectbox */

    div[data-baseweb="select"] {
        background: rgba(10, 16, 33, 0.95) !important;
        border-radius: 12px !important;
    }

    /* Metrics */

    div[data-testid="stMetric"] {
        background:
            linear-gradient(
                145deg,
                rgba(15, 23, 45, 0.95),
                rgba(9, 15, 31, 0.95)
            );
        border: 1px solid rgba(130, 155, 210, 0.13);
        border-radius: 18px;
        padding: 1rem;
    }

    div[data-testid="stMetricLabel"] {
        color: #8995af !important;
    }

    div[data-testid="stMetricValue"] {
        color: white !important;
    }

    /* Hero */

    .hero {
        position: relative;
        overflow: hidden;
        padding: 3.2rem 3rem;
        border-radius: 28px;
        border: 1px solid rgba(120, 180, 255, 0.15);

        background:
            radial-gradient(
                circle at 82% 20%,
                rgba(155, 124, 255, 0.21),
                transparent 32%
            ),
            radial-gradient(
                circle at 18% 70%,
                rgba(49, 215, 255, 0.15),
                transparent 35%
            ),
            linear-gradient(
                135deg,
                rgba(15, 23, 48, 0.98),
                rgba(8, 14, 29, 0.97)
            );

        box-shadow:
            0 25px 80px rgba(0, 0, 0, 0.25);
    }

    .hero h1 {
        font-size: 3.35rem !important;
        line-height: 1.05;
        background:
            linear-gradient(
                90deg,
                #ffffff 0%,
                #55ddff 45%,
                #b89cff 100%
            );
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.7rem;
    }

    .hero p {
        max-width: 760px;
        font-size: 1.05rem;
        line-height: 1.8;
    }

    .eyebrow {
        display: inline-block;
        padding: 0.4rem 0.8rem;
        border-radius: 999px;
        color: #5bdfff;
        background: rgba(49, 215, 255, 0.06);
        border: 1px solid rgba(49, 215, 255, 0.20);
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.12em;
        text-transform: uppercase;
        margin-bottom: 1rem;
    }

    /* Cards */

    .glass-card {
        height: 100%;
        padding: 1.35rem;
        border-radius: 20px;

        background:
            linear-gradient(
                145deg,
                rgba(16, 24, 48, 0.94),
                rgba(9, 15, 31, 0.92)
            );

        border: 1px solid rgba(130, 155, 210, 0.13);

        box-shadow:
            0 18px 55px rgba(0, 0, 0, 0.14);

        transition: 0.25s ease;
    }

    .glass-card:hover {
        transform: translateY(-4px);
        border-color: rgba(49, 215, 255, 0.25);
        box-shadow:
            0 25px 65px rgba(0, 0, 0, 0.20);
    }

    .icon-box {
        width: 48px;
        height: 48px;
        border-radius: 14px;

        display: flex;
        align-items: center;
        justify-content: center;

        font-size: 1.35rem;

        background:
            linear-gradient(
                135deg,
                rgba(49, 215, 255, 0.13),
                rgba(155, 124, 255, 0.15)
            );

        border: 1px solid rgba(100, 210, 255, 0.15);
        margin-bottom: 1rem;
    }

    .card-title {
        color: white;
        font-size: 1.05rem;
        font-weight: 700;
        margin-bottom: 0.4rem;
    }

    .card-text {
        color: #8d99b2;
        font-size: 0.9rem;
        line-height: 1.65;
    }

    .section-label {
        color: #77839d;
        font-size: 0.68rem;
        font-weight: 700;
        letter-spacing: 0.12em;
        text-transform: uppercase;
    }

    .status {
        display: inline-flex;
        align-items: center;
        gap: 7px;
        padding: 0.35rem 0.7rem;
        border-radius: 999px;
        background: rgba(66, 230, 164, 0.07);
        border: 1px solid rgba(66, 230, 164, 0.17);
        color: #69eab1;
        font-size: 0.75rem;
        font-weight: 600;
    }

    .dot {
        width: 7px;
        height: 7px;
        border-radius: 50%;
        background: #42e6a4;
        box-shadow: 0 0 10px #42e6a4;
    }

    .footer {
        margin-top: 4rem;
        padding-top: 1.5rem;
        text-align: center;
        border-top: 1px solid rgba(130, 155, 210, 0.10);
        color: #65718a;
        font-size: 0.78rem;
    }

    #MainMenu {
        visibility: hidden;
    }

    footer {
        visibility: hidden;
    }

    header {
        background: transparent !important;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# GEMINI CONFIGURATION
# =========================================================

def get_secret(name, default=None):
    try:
        return st.secrets.get(name, default)
    except Exception:
        return os.getenv(name, default)


GEMINI_API_KEY = get_secret("GEMINI_API_KEY")
GEMINI_MODEL = get_secret(
    "GEMINI_MODEL",
    "gemini-2.5-flash"
)

client = None

if GEMINI_API_KEY and genai is not None:
    try:
        client = genai.Client(
            api_key=GEMINI_API_KEY
        )
    except Exception:
        client = None


def ask_gemini(prompt, fallback):
    """
    Sends a prompt to Gemini.
    Uses fallback text if Gemini is not configured.
    """

    if client is None:
        return fallback

    try:
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt
        )

        result = getattr(response, "text", None)

        if result:
            return result.strip()

        return fallback

    except Exception:
        return (
            "EduGenius AI could not connect to the AI service right now. "
            "Please check your Gemini API configuration."
        )


# =========================================================
# SESSION STATE
# =========================================================

if "page" not in st.session_state:
    st.session_state.page = "Dashboard"

if "student_name" not in st.session_state:
    st.session_state.student_name = "Student"

if "subject" not in st.session_state:
    st.session_state.subject = "Mathematics"

if "level" not in st.session_state:
    st.session_state.level = "Undergraduate"

if "quiz" not in st.session_state:
    st.session_state.quiz = None

if "quiz_score" not in st.session_state:
    st.session_state.quiz_score = None


# =========================================================
# DOCUMENT READER
# =========================================================

def extract_document_text(uploaded_file):

    if uploaded_file is None:
        return ""

    filename = uploaded_file.name.lower()

    try:

        if filename.endswith(".pdf"):

            if PdfReader is None:
                return "PDF support is not installed."

            reader = PdfReader(uploaded_file)

            text = []

            for page in reader.pages:
                text.append(page.extract_text() or "")

            return "\n".join(text)

        if filename.endswith(".docx"):

            if Document is None:
                return "DOCX support is not installed."

            document = Document(uploaded_file)

            return "\n".join(
                paragraph.text
                for paragraph in document.paragraphs
            )

        if filename.endswith(".txt") or filename.endswith(".md"):

            return uploaded_file.getvalue().decode(
                "utf-8",
                errors="ignore"
            )

    except Exception as error:
        return f"Unable to read document: {error}"

    return ""


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown(
        """
        <div style="padding:0 8px 20px 8px;">

            <div style="
                font-family:'Space Grotesk';
                font-size:1.45rem;
                font-weight:700;
                color:white;">
                Edu<span style="color:#31d7ff;">Genius</span>
                <span style="color:#9b7cff;"> AI</span>
            </div>

            <div style="
                color:#68748e;
                font-size:.68rem;
                margin-top:5px;
                letter-spacing:.1em;">
                SMART LEARNING INTELLIGENCE
            </div>

        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("---")

    navigation = [
        ("⌂", "Dashboard"),
        ("◈", "Learning Assessment"),
        ("✦", "AI Study Tutor"),
        ("◷", "Study Planner"),
        ("◇", "Quiz Generator"),
        ("▣", "Document Analyzer"),
        ("◉", "Learning Analytics"),
    ]

    for icon, name in navigation:

        if st.button(
            f"{icon}  {name}",
            key=f"nav_{name}",
            use_container_width=True,
        ):
            st.session_state.page = name
            st.rerun()

    st.markdown("---")

    if client is not None:
        status_text = "AI CONNECTED"
    else:
        status_text = "DEMO MODE"

    st.markdown(
        f"""
        <div class="status">
            <span class="dot"></span>
            {status_text}
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div style="
            color:#65718a;
            font-size:.72rem;
            line-height:1.6;
            margin-top:14px;">
            Intelligent learning workspace<br>
            Personalized study assistance
        </div>
        """,
        unsafe_allow_html=True,
    )


# =========================================================
# HEADER
# =========================================================

top_left, top_right = st.columns([5, 1])

with top_left:
    st.markdown(
        """
        <div style="
            color:#65718a;
            font-size:.7rem;
            letter-spacing:.1em;">
            EDU INTELLIGENCE PLATFORM / 2026
        </div>
        """,
        unsafe_allow_html=True,
    )

with top_right:
    st.markdown(
        f"""
        <div style="
            text-align:right;
            color:#73809a;
            font-size:.75rem;">
            {date.today().strftime("%d %b %Y")}
        </div>
        """,
        unsafe_allow_html=True,
    )


# =========================================================
# HERO COMPONENT
# =========================================================

def show_hero(label, title, description):

    st.markdown(
        f"""
        <div class="hero">

            <div class="eyebrow">
                {label}
            </div>

            <h1>
                {title}
            </h1>

            <p>
                {description}
            </p>

        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("<br>", unsafe_allow_html=True)


# =========================================================
# DASHBOARD
# =========================================================

def dashboard():

    show_hero(
        "✦ AI-POWERED LEARNING ENVIRONMENT",
        "Learn Smarter. Understand Deeper.",
        "EduGenius AI transforms your study workflow with "
        "intelligent tutoring, personalized planning, adaptive "
        "quizzes, document intelligence and learning analytics."
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Learning Progress",
        "78%",
        "+8%"
    )

    c2.metric(
        "Study Sessions",
        "24",
        "+5"
    )

    c3.metric(
        "Quiz Accuracy",
        "86%",
        "+4%"
    )

    c4.metric(
        "Topics Mastered",
        "17",
        "+3"
    )

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        "## Learning Intelligence"
    )

    features = [
        (
            "✦",
            "AI Study Tutor",
            "Ask questions and receive clear explanations "
            "adapted to your learning level."
        ),
        (
            "◷",
            "Smart Study Planner",
            "Create structured study schedules around "
            "your subjects and goals."
        ),
        (
            "◇",
            "Adaptive Quiz Generator",
            "Generate practice MCQs and measure your "
            "understanding instantly."
        ),
        (
            "▣",
            "Document Intelligence",
            "Transform PDFs, DOCX and notes into useful "
            "learning material."
        ),
        (
            "◉",
            "Learning Analytics",
            "Visualize progress, accuracy and subject "
            "performance."
        ),
        (
            "◎",
            "Personalized Learning",
            "Use your learning profile to guide your "
            "study recommendations."
        ),
    ]

    columns = st.columns(3)

    for index, (icon, title, description) in enumerate(features):

        with columns[index % 3]:

            st.markdown(
                f"""
                <div class="glass-card">

                    <div class="icon-box">
                        {icon}
                    </div>

                    <div class="card-title">
                        {title}
                    </div>

                    <div class="card-text">
                        {description}
                    </div>

                </div>
                """,
                unsafe_allow_html=True,
            )

            st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("## Weekly Learning Activity")

    days = [
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun"
    ]

    hours = [
        1.2,
        1.8,
        1.5,
        2.4,
        2.0,
        3.1,
        2.6
    ]

    chart = go.Figure()

    chart.add_trace(
        go.Scatter(
            x=days,
            y=hours,
            mode="lines+markers",
            fill="tozeroy",
            line=dict(width=3),
            marker=dict(size=8),
            hovertemplate="%{y} hours<extra></extra>",
        )
    )

    chart.update_layout(
        height=360,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#9aa6bf"),
        margin=dict(
            l=20,
            r=20,
            t=20,
            b=20,
        ),
        xaxis=dict(
            gridcolor="rgba(130,150,205,.07)"
        ),
        yaxis=dict(
            title="Study Hours",
            gridcolor="rgba(130,150,205,.07)"
        ),
    )

    st.plotly_chart(
        chart,
        use_container_width=True,
    )


# =========================================================
# LEARNING ASSESSMENT
# =========================================================

def learning_assessment():

    show_hero(
        "LEARNING PROFILE",
        "Build Your Learning Profile",
        "Tell EduGenius about your academic goals and "
        "study preferences so your learning experience "
        "can become more personalized."
    )

    with st.form("profile_form"):

        left, right = st.columns(2)

        with left:

            name = st.text_input(
                "Student Name",
                value=st.session_state.student_name,
            )

            subject = st.selectbox(
                "Primary Subject",
                [
                    "Mathematics",
                    "Machine Learning",
                    "Computer Science",
                    "Statistics",
                    "Physics",
                    "Business",
                    "Other",
                ],
            )

        with right:

            level = st.selectbox(
                "Academic Level",
                [
                    "School",
                    "Intermediate",
                    "Undergraduate",
                    "Graduate",
                    "Professional",
                ],
            )

            study_hours = st.slider(
                "Daily Study Hours",
                min_value=1,
                max_value=10,
                value=2,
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
                "Competitive Exams",
            ],
        )

        save = st.form_submit_button(
            "Save Learning Profile",
            type="primary",
        )

    if save:

        st.session_state.student_name = name
        st.session_state.subject = subject
        st.session_state.level = level

        st.success(
            "Learning profile saved successfully."
        )

        st.info(
            f"Your primary focus is {subject}, "
            f"with approximately {study_hours} study hours per day."
        )

        if goals:
            st.write(
                "**Selected goals:** " + ", ".join(goals)
            )


# =========================================================
# AI STUDY TUTOR
# =========================================================

def ai_tutor():

    show_hero(
        "AI STUDY TUTOR",
        "Ask. Understand. Master.",
        "Use EduGenius as your personal study tutor for "
        "concept explanations, examples, calculations and revision."
    )

    topic = st.text_input(
        "Topic",
        placeholder="Example: Linear Programming"
    )

    col1, col2 = st.columns(2)

    with col1:

        difficulty = st.selectbox(
            "Difficulty",
            [
                "Beginner",
                "Intermediate",
                "Advanced"
            ],
        )

    with col2:

        language = st.selectbox(
            "Response Style",
            [
                "Simple English",
                "English",
                "Roman Urdu"
            ],
        )

    question = st.text_area(
        "Your Question",
        placeholder="Ask your question here...",
        height=140,
    )

    if st.button(
        "✦ Generate Explanation",
        type="primary",
    ):

        if not question.strip():

            st.warning(
                "Please enter your question."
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

Response style:
{language}

Student question:
{question}

Provide an accurate educational answer.

Requirements:
- Explain the concept clearly.
- Use simple language.
- Give an example.
- Show formulas where relevant.
- Show calculations step by step when required.
- Do not invent information.
- End with two short revision points.
"""

            fallback = f"""
## Explanation

Your question:

**{question}**

EduGenius is currently running in Demo Mode.

Connect your Gemini API key to receive a live,
personalized AI explanation.

### Recommended learning method

1. Identify the main concept.
2. Understand the definition.
3. Study the relevant formula.
4. Work through an example.
5. Solve a similar problem independently.

### Revision

• Understand the definition before memorizing it.  
• Practice the concept with at least one problem.
"""

            answer = ask_gemini(
                prompt,
                fallback,
            )

            st.markdown("---")
            st.markdown(answer)


# =========================================================
# STUDY PLANNER
# =========================================================

def study_planner():

    show_hero(
        "INTELLIGENT PLANNING",
        "Build Your Study Roadmap",
        "Create a practical study plan based on your subjects, "
        "available time and academic goal."
    )

    left, right = st.columns(2)

    with left:

        subjects = st.text_area(
            "Subjects / Topics",
            placeholder=(
                "Mathematics\n"
                "Machine Learning\n"
                "Statistics"
            ),
        )

        daily_hours = st.slider(
            "Daily Study Hours",
            1,
            10,
            2,
        )

    with right:

        duration = st.slider(
            "Plan Duration",
            1,
            30,
            7,
        )

        goal = st.text_input(
            "Main Goal",
            placeholder="Prepare for final examination",
        )

    if st.button(
        "◷ Generate Study Plan",
        type="primary",
    ):

        if not subjects.strip():

            st.warning(
                "Please enter at least one subject."
            )

        else:

            prompt = f"""
Create a realistic {duration}-day study plan.

Subjects:
{subjects}

Daily study time:
{daily_hours} hours

Goal:
{goal}

Student level:
{st.session_state.level}

For each day provide:
- topic
- study activity
- estimated time
- practice activity
- revision activity

Keep the plan realistic and student-friendly.
"""

            fallback = f"""
## {duration}-Day Study Roadmap

**Goal:** {goal or "Improve academic performance"}

**Daily study time:** {daily_hours} hours

### Suggested Structure

**Day 1**
- Review fundamentals
- Identify weak areas
- Basic practice

**Day 2**
- Study core concepts
- Work through examples
- Create short notes

**Day 3**
- Continue advanced concepts
- Solve practice questions
- Review mistakes

**Day 4**
- Mixed practice
- Active recall
- Topic revision

**Day 5**
- Difficult problems
- Timed practice
- Error correction

**Day 6**
- Full revision
- Practice test
- Weak-topic review

**Day 7**
- Final revision
- Formula/concept review
- Light practice
"""

            result = ask_gemini(
                prompt,
                fallback,
            )

            st.markdown("---")
            st.markdown(result)


# =========================================================
# QUIZ GENERATOR
# =========================================================

def parse_quiz(text):

    if not text:
        return None

    cleaned = text.strip()

    cleaned = re.sub(
        r"```json",
        "",
        cleaned,
        flags=re.IGNORECASE,
    )

    cleaned = cleaned.replace(
        "```",
        ""
    ).strip()

    try:
        data = json.loads(cleaned)

        if isinstance(data, list):
            return data

    except json.JSONDecodeError:
        pass

    return None


def quiz_generator():

    show_hero(
        "ADAPTIVE PRACTICE",
        "Generate Your Own Quiz",
        "Create MCQ practice tests, submit your answers and "
        "instantly measure your performance."
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        topic = st.text_input(
            "Quiz Topic",
            value=st.session_state.subject,
        )

    with col2:

        difficulty = st.selectbox(
            "Difficulty",
            [
                "Easy",
                "Medium",
                "Hard"
            ],
        )

    with col3:

        question_count = st.selectbox(
            "Questions",
            [5, 10, 15],
        )

    if st.button(
        "◇ Generate Quiz",
        type="primary",
    ):

        prompt = f"""
Create {question_count} multiple-choice questions.

Topic:
{topic}

Difficulty:
{difficulty}

Student level:
{st.session_state.level}

Return ONLY valid JSON.

Required format:

[
  {{
    "question": "Question text",
    "options": [
      "Option A",
      "Option B",
      "Option C",
      "Option D"
    ],
    "answer": 0,
    "explanation": "Short explanation"
  }}
]

Rules:
- answer must be 0, 1, 2 or 3.
- exactly four options.
- questions must be educationally accurate.
"""

        fallback = ""

        if client is None:
            fallback = ""

        raw = ask_gemini(
            prompt,
            fallback,
        )

        quiz = parse_quiz(raw)

        if quiz is None:

            quiz = []

            for i in range(question_count):

                quiz.append(
                    {
                        "question":
                            f"Demo Question {i + 1}: "
                            f"Which statement is most relevant to {topic}?",
                        "options": [
                            "A relevant concept",
                            "An unrelated concept",
                            "A random statement",
                            "None of the above",
                        ],
                        "answer": 0,
                        "explanation":
                            "This is a Demo Mode question. "
                            "Connect Gemini to generate live AI questions.",
                    }
                )

        st.session_state.quiz = quiz
        st.session_state.quiz_score = None

    quiz = st.session_state.quiz

    if quiz:

        st.markdown("---")
        st.markdown("## Your Quiz")

        answers = {}

        for i, question in enumerate(quiz):

            st.markdown(
                f"### {i + 1}. {question['question']}"
            )

            selected = st.radio(
                "Select an answer",
                question["options"],
                key=f"question_{i}",
            )

            answers[i] = question["options"].index(
                selected
            )

            st.markdown("---")

        if st.button(
            "Check My Score",
            type="primary",
        ):

            score = 0

            for i, question in enumerate(quiz):

                if answers[i] == question["answer"]:
                    score += 1

            st.session_state.quiz_score = score

        if st.session_state.quiz_score is not None:

            score = st.session_state.quiz_score
            total = len(quiz)

            percentage = round(
                score / total * 100
            )

            st.success(
                f"Score: {score}/{total} — {percentage}%"
            )

            if percentage >= 80:

                st.info(
                    "Excellent! Your understanding is strong."
                )

            elif percentage >= 60:

                st.info(
                    "Good progress. Review the questions you missed."
                )

            else:

                st.info(
                    "Keep practicing. Focus on your weak concepts."
                )


# =========================================================
# DOCUMENT ANALYZER
# =========================================================

def document_analyzer():

    show_hero(
        "DOCUMENT INTELLIGENCE",
        "Turn Study Material Into Knowledge",
        "Upload academic material and use EduGenius to "
        "summarize, explain and create practice material."
    )

    uploaded = st.file_uploader(
        "Upload Study Material",
        type=[
            "pdf",
            "docx",
            "txt",
            "md"
        ],
    )

    if uploaded is None:
        st.info(
            "Upload a PDF, DOCX, TXT or Markdown file to begin."
        )
        return

    text = extract_document_text(
        uploaded
    )

    if not text.strip():

        st.error(
            "No readable text was found in this document."
        )

        return

    st.success(
        f"Loaded: {uploaded.name}"
    )

    with st.expander(
        "Preview Extracted Text"
    ):

        st.text(
            text[:5000]
        )

    action = st.selectbox(
        "Choose an AI action",
        [
            "Summarize",
            "Create Revision Notes",
            "Generate Practice Questions",
            "Explain Difficult Concepts",
        ],
    )

    if st.button(
        "✦ Analyze Document",
        type="primary",
    ):

        instructions = {
            "Summarize":
                "Create a concise but complete summary.",

            "Create Revision Notes":
                "Create structured exam-focused revision notes.",

            "Generate Practice Questions":
                "Generate useful practice questions from the material.",

            "Explain Difficult Concepts":
                "Identify difficult concepts and explain each clearly.",
        }

        prompt = f"""
You are an expert academic assistant.

Task:
{instructions[action]}

Student level:
{st.session_state.level}

Study material:
{text[:20000]}
"""

        fallback = f"""
## {action}

The document **{uploaded.name}** was successfully read.

EduGenius is currently running in Demo Mode.
Connect your Gemini API key for AI-powered analysis.

### Extracted Material

{text[:3000]}
"""

        result = ask_gemini(
            prompt,
            fallback,
        )

        st.markdown("---")
        st.markdown(result)


# =========================================================
# ANALYTICS
# =========================================================

def learning_analytics():

    show_hero(
        "PERFORMANCE INTELLIGENCE",
        "Understand Your Progress",
        "Visualize your learning activity, subject performance "
        "and areas that need more attention."
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Overall Progress",
        "78%",
        "+8%"
    )

    c2.metric(
        "Average Accuracy",
        "86%",
        "+4%"
    )

    c3.metric(
        "Study Streak",
        "12 days",
        "+2"
    )

    c4.metric(
        "Weak Topics",
        "3",
        "-2"
    )

    st.markdown("<br>", unsafe_allow_html=True)

    left, right = st.columns(2)

    with left:

        subjects = [
            "Mathematics",
            "Machine Learning",
            "Statistics",
            "Programming",
            "Physics",
        ]

        performance = [
            88,
            82,
            76,
            91,
            68,
        ]

        chart = go.Figure()

        chart.add_trace(
            go.Bar(
                x=performance,
                y=subjects,
                orientation="h",
                text=[
                    f"{value}%"
                    for value in performance
                ],
                textposition="auto",
            )
        )

        chart.update_layout(
            title="Subject Performance",
            height=420,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#9aa6bf"),
            xaxis=dict(
                range=[0, 100],
                gridcolor="rgba(130,150,205,.07)"
            ),
            yaxis=dict(
                gridcolor="rgba(130,150,205,.05)"
            ),
        )

        st.plotly_chart(
            chart,
            use_container_width=True,
        )

    with right:

        skills = [
            "Understanding",
            "Practice",
            "Revision",
            "Problem Solving",
        ]

        values = [
            82,
            91,
            72,
            86,
        ]

        radar = go.Figure()

        radar.add_trace(
            go.Scatterpolar(
                r=values,
                theta=skills,
                fill="toself",
                name="Learning Profile",
            )
        )

        radar.update_layout(
            title="Learning Skill Profile",
            height=420,
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#9aa6bf"),
            polar=dict(
                bgcolor="rgba(0,0,0,0)",
                radialaxis=dict(
                    visible=True,
                    range=[0, 100],
                ),
            ),
        )

        st.plotly_chart(
            radar,
            use_container_width=True,
        )

    st.markdown(
        """
        <div class="glass-card">

            <div class="section-label">
                AI LEARNING INSIGHT
            </div>

            <div style="
                color:white;
                font-size:1.05rem;
                font-weight:600;
                margin-top:8px;">
                Your strongest area is problem solving.
            </div>

            <div style="
                color:#8d99b2;
                margin-top:8px;
                line-height:1.7;">
                Focus your next sessions on revision and
                weaker subjects. Short, consistent practice
                sessions can improve long-term retention.
            </div>

        </div>
        """,
        unsafe_allow_html=True,
    )


# =========================================================
# PAGE ROUTING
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

else:
    dashboard()


# =========================================================
# FOOTER
# =========================================================

st.markdown(
    """
    <div class="footer">
        <b style="color:#b5c0d8;">EduGenius AI</b>
        &nbsp;·&nbsp;
        Smart Learning Intelligence Platform
        &nbsp;·&nbsp;
        Streamlit + Python + Gemini
    </div>
    """,
    unsafe_allow_html=True,
)
