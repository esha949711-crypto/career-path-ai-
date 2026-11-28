import os
import json
import re
from datetime import date

import streamlit as st
import plotly.graph_objects as go


# ============================================================
# OPTIONAL DEPENDENCIES
# ============================================================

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


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="EduGenius AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# CUSTOM PROFESSIONAL THEME
# ============================================================

st.markdown(
    """
    <style>

    @import url(
        'https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap'
    );

    :root {
        --background: #060914;
        --surface: #0d1427;
        --surface-2: #111a32;
        --cyan: #31d7ff;
        --violet: #9b7cff;
        --green: #42e6a4;
        --white: #f7f9ff;
        --muted: #8d99b2;
        --border: rgba(130, 155, 210, 0.15);
    }

    html,
    body,
    [class*="css"] {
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
            var(--background);
        color: var(--white);
    }

    .block-container {
        max-width: 1500px;
        padding-top: 2rem;
        padding-bottom: 4rem;
    }

    /* ---------------- SIDEBAR ---------------- */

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
        min-height: 42px;
        color: #9aa6bf;
        background: transparent;
        border: 1px solid transparent;
        border-radius: 12px;
        transition: 0.2s ease;
    }

    section[data-testid="stSidebar"] .stButton > button:hover {
        color: #ffffff;
        background: rgba(49, 215, 255, 0.06);
        border-color: rgba(49, 215, 255, 0.18);
        transform: translateX(3px);
    }

    /* ---------------- TYPOGRAPHY ---------------- */

    h1,
    h2,
    h3 {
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

    /* ---------------- BUTTONS ---------------- */

    .stButton > button {
        min-height: 44px;
        border-radius: 12px;
        color: #ffffff;
        font-weight: 600;
        background:
            linear-gradient(
                135deg,
                rgba(49, 215, 255, 0.12),
                rgba(155, 124, 255, 0.13)
            );
        border: 1px solid rgba(110, 212, 255, 0.25);
        transition: all 0.2s ease;
    }

    .stButton > button:hover {
        border-color: rgba(49, 215, 255, 0.65);
        box-shadow: 0 0 30px rgba(49, 215, 255, 0.10);
        transform: translateY(-2px);
    }

    /* ---------------- INPUTS ---------------- */

    .stTextInput input,
    .stTextArea textarea {
        background: rgba(10, 16, 33, 0.95) !important;
        color: #ffffff !important;
        border: 1px solid rgba(130, 155, 210, 0.17) !important;
        border-radius: 12px !important;
    }

    .stTextInput input:focus,
    .stTextArea textarea:focus {
        border-color: rgba(49, 215, 255, 0.65) !important;
        box-shadow: 0 0 0 1px rgba(49, 215, 255, 0.12) !important;
    }

    div[data-baseweb="select"] {
        background: rgba(10, 16, 33, 0.95) !important;
        border-radius: 12px !important;
    }

    /* ---------------- METRICS ---------------- */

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
        color: #ffffff !important;
    }

    /* ---------------- HERO ---------------- */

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

    /* ---------------- CARDS ---------------- */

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
        color: #ffffff;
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


# ============================================================
# GEMINI CONFIGURATION
# ============================================================

def get_config_value(key, default=None):
    try:
        return st.secrets.get(key, default)
    except Exception:
        return os.getenv(key, default)


GEMINI_API_KEY = get_config_value("GEMINI_API_KEY")
GEMINI_MODEL = get_config_value(
    "GEMINI_MODEL",
    "gemini-2.5-flash",
)

gemini_client = None

if GEMINI_API_KEY and genai is not None:
    try:
        gemini_client = genai.Client(
            api_key=GEMINI_API_KEY
        )
    except Exception:
        gemini_client = None


# ============================================================
# SESSION STATE
# ============================================================

DEFAULT_STATE = {
    "page": "Dashboard",
    "student_name": "Student",
    "subject": "Mathematics",
    "level": "Undergraduate",
    "quiz": None,
    "quiz_score": None,
}

for key, value in DEFAULT_STATE.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ============================================================
# AI FUNCTION
# ============================================================

def ask_ai(prompt, fallback):
    """
    Calls Gemini when configured.
    Otherwise uses the supplied fallback response.
    """

    if gemini_client is None:
        return fallback

    try:
        response = gemini_client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt,
        )

        answer = getattr(response, "text", None)

        if answer:
            return answer.strip()

    except Exception:
        return (
            "EduGenius AI is temporarily unable to connect "
            "to the AI service. Please check your Gemini "
            "configuration."
        )

    return fallback


# ============================================================
# DOCUMENT EXTRACTION
# ============================================================

def extract_document_text(file):

    if file is None:
        return ""

    filename = file.name.lower()

    try:

        if filename.endswith(".pdf"):

            if PdfReader is None:
                return (
                    "PDF support is unavailable. "
                    "Install pypdf."
                )

            reader = PdfReader(file)

            pages = []

            for page in reader.pages:
                pages.append(
                    page.extract_text() or ""
                )

            return "\n".join(pages)

        if filename.endswith(".docx"):

            if Document is None:
                return (
                    "DOCX support is unavailable. "
                    "Install python-docx."
                )

            document = Document(file)

            return "\n".join(
                paragraph.text
                for paragraph in document.paragraphs
            )

        if filename.endswith(".txt") or filename.endswith(".md"):

            return file.getvalue().decode(
                "utf-8",
                errors="ignore",
            )

    except Exception as error:
        return f"Document reading error: {error}"

    return ""


# ============================================================
# HERO
# ============================================================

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


# ============================================================
# SIDEBAR
# ============================================================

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

    for icon, page_name in navigation:

        if st.button(
            f"{icon}  {page_name}",
            key=f"navigation_{page_name}",
            use_container_width=True,
        ):
            st.session_state.page = page_name
            st.rerun()

    st.markdown("---")

    if gemini_client is not None:
        status = "AI CONNECTED"
    else:
        status = "DEMO MODE"

    st.markdown(
        f"""
        <div class="status">
            <span class="dot"></span>
            {status}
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


# ============================================================
# TOP BAR
# ============================================================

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


# ============================================================
# DASHBOARD
# ============================================================

def dashboard():

    show_hero(
        "✦ AI-POWERED LEARNING ENVIRONMENT",
        "Learn Smarter. Understand Deeper.",
        "EduGenius AI transforms your study workflow with "
        "intelligent tutoring, personalized planning, adaptive "
        "quizzes, document intelligence and learning analytics.",
    )

    metric_1, metric_2, metric_3, metric_4 = st.columns(4)

    metric_1.metric(
        "Learning Progress",
        "78%",
        "+8%",
    )

    metric_2.metric(
        "Study Sessions",
        "24",
        "+5",
    )

    metric_3.metric(
        "Quiz Accuracy",
        "86%",
        "+4%",
    )

    metric_4.metric(
        "Topics Mastered",
        "17",
        "+3",
    )

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("## Learning Intelligence")

    features = [
        (
            "✦",
            "AI Study Tutor",
            "Ask questions and receive clear explanations "
            "adapted to your learning level.",
        ),
        (
            "◷",
            "Smart Study Planner",
            "Create structured study schedules around "
            "your subjects and goals.",
        ),
        (
            "◇",
            "Adaptive Quiz Generator",
            "Generate practice MCQs and measure your "
            "understanding instantly.",
        ),
        (
            "▣",
            "Document Intelligence",
            "Transform PDFs, DOCX files and notes into "
            "useful learning material.",
        ),
        (
            "◉",
            "Learning Analytics",
            "Visualize progress, accuracy and subject "
            "performance.",
        ),
        (
            "◎",
            "Personalized Learning",
            "Use your learning profile to guide "
            "study recommendations.",
        ),
    ]

    columns = st.columns(3)

    for index, feature in enumerate(features):

        icon, title, description = feature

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
        "Sun",
    ]

    hours = [
        1.2,
        1.8,
        1.5,
        2.4,
        2.0,
        3.1,
        2.6,
    ]

    figure = go.Figure()

    figure.add_trace(
        go.Scatter(
            x=days,
            y=hours,
            mode="lines+markers",
            fill="tozeroy",
            line=dict(width=3),
            marker=dict(size=8),
            hovertemplate=(
                "%{x}: %{y} hours"
                "<extra></extra>"
            ),
        )
    )

    figure.update_layout(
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
            gridcolor="rgba(130,150,205,.07)",
        ),
        yaxis=dict(
            title="Study Hours",
            gridcolor="rgba(130,150,205,.07)",
        ),
    )

    st.plotly_chart(
        figure,
        use_container_width=True,
    )


# ============================================================
# LEARNING ASSESSMENT
# ============================================================

def learning_assessment():

    show_hero(
        "LEARNING PROFILE",
        "Build Your Learning Profile",
        "Tell EduGenius about your academic goals and "
        "study preferences to personalize your learning "
        "experience.",
    )

    with st.form("learning_profile_form"):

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

            daily_hours = st.slider(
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

        submitted = st.form_submit_button(
            "Save Learning Profile",
            type="primary",
        )

    if submitted:

        st.session_state.student_name = name
        st.session_state.subject = subject
        st.session_state.level = level

        st.success(
            "Learning profile saved successfully."
        )

        st.info(
            f"Primary subject: {subject} | "
            f"Academic level: {level} | "
            f"Daily study time: {daily_hours} hours"
        )

        if goals:
            st.write(
                "**Learning goals:** "
                + ", ".join(goals)
            )


# ============================================================
# AI STUDY TUTOR
# ============================================================

def ai_study_tutor():

    show_hero(
        "AI STUDY TUTOR",
        "Ask. Understand. Master.",
        "Use EduGenius as your personal study tutor for "
        "concept explanations, examples, calculations and revision.",
    )

    topic = st.text_input(
        "Topic",
        placeholder="Example: Linear Programming",
    )

    left, right = st.columns(2)

    with left:

        difficulty = st.selectbox(
            "Difficulty",
            [
                "Beginner",
                "Intermediate",
                "Advanced",
            ],
        )

    with right:

        response_style = st.selectbox(
            "Response Style",
            [
                "Simple English",
                "English",
                "Roman Urdu",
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

            return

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
{response_style}

Student question:
{question}

Give an accurate educational answer.

Requirements:
1. Explain the concept clearly.
2. Use simple language.
3. Give a relevant example.
4. Show formulas where appropriate.
5. Show calculations step by step when required.
6. Do not invent information.
7. End with two short revision points.
"""

        fallback = f"""
## Study Explanation

**Question:**  
{question}

EduGenius is currently running in Demo Mode.

To enable live AI explanations, configure your
Gemini API key.

### Recommended Approach

1. Identify the main concept.
2. Understand the definition.
3. Write the relevant formula.
4. Work through an example.
5. Practice a similar problem.

### Revision Points

- Understand the concept before memorizing it.
- Practice the concept with a worked example.
"""

        answer = ask_ai(
            prompt,
            fallback,
        )

        st.markdown("---")
        st.markdown(answer)


# ============================================================
# STUDY PLANNER
# ============================================================

def study_planner():

    show_hero(
        "INTELLIGENT PLANNING",
        "Build Your Study Roadmap",
        "Create a practical study schedule based on "
        "your subjects, available time and academic goal.",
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

            return

        prompt = f"""
Create a realistic {duration}-day study plan.

Subjects:
{subjects}

Daily study time:
{daily_hours} hours

Main goal:
{goal}

Student level:
{st.session_state.level}

For every day include:
- topic
- study activity
- estimated time
- practice task
- revision task

Keep the schedule realistic and student-friendly.
"""

        fallback = f"""
## {duration}-Day Study Roadmap

**Goal:** {goal or "Improve academic performance"}

**Daily Study Time:** {daily_hours} hours

### Day 1
Review fundamentals and identify weak areas.

### Day 2
Study core concepts and solve worked examples.

### Day 3
Continue advanced concepts and practice problems.

### Day 4
Perform mixed practice and active recall.

### Day 5
Focus on difficult problems and error correction.

### Day 6
Complete a practice test and review weak topics.

### Day 7
Perform final revision and formula review.
"""

        result = ask_ai(
            prompt,
            fallback,
        )

        st.markdown("---")
        st.markdown(result)


# ============================================================
# QUIZ GENERATOR
# ============================================================

def parse_quiz_response(response):

    if not response:
        return None

    cleaned = response.strip()

    cleaned = re.sub(
        r"```json",
        "",
        cleaned,
        flags=re.IGNORECASE,
    )

    cleaned = cleaned.replace(
        "```",
        "",
    ).strip()

    try:

        data = json.loads(cleaned)

        if not isinstance(data, list):
            return None

        valid_questions = []

        for item in data:

            if not isinstance(item, dict):
                continue

            question = item.get("question")
            options = item.get("options")
            answer = item.get("answer")
            explanation = item.get(
                "explanation",
                "",
            )

            if (
                isinstance(question, str)
                and isinstance(options, list)
                and len(options) == 4
                and isinstance(answer, int)
                and 0 <= answer <= 3
            ):
                valid_questions.append(
                    {
                        "question": question,
                        "options": options,
                        "answer": answer,
                        "explanation": explanation,
                    }
                )

        return (
            valid_questions
            if valid_questions
            else None
        )

    except (json.JSONDecodeError, TypeError, ValueError):
        return None


def create_demo_quiz(topic, count):

    questions = []

    for index in range(count):

        questions.append(
            {
                "question": (
                    f"Demo Question {index + 1}: "
                    f"Which statement is most relevant "
                    f"to {topic}?"
                ),
                "options": [
                    "A relevant concept",
                    "An unrelated concept",
                    "A random statement",
                    "None of the above",
                ],
                "answer": 0,
                "explanation": (
                    "Demo question. Configure Gemini "
                    "to generate live AI questions."
                ),
            }
        )

    return questions


def quiz_generator():

    show_hero(
        "ADAPTIVE PRACTICE",
        "Generate Your Own Quiz",
        "Create MCQ practice tests, submit your answers "
        "and instantly measure your performance.",
    )

    left, middle, right = st.columns(3)

    with left:

        topic = st.text_input(
            "Quiz Topic",
            value=st.session_state.subject,
        )

    with middle:

        difficulty = st.selectbox(
            "Difficulty",
            [
                "Easy",
                "Medium",
                "Hard",
            ],
        )

    with right:

        question_count = st.selectbox(
            "Number of Questions",
            [
                5,
                10,
                15,
            ],
        )

    if st.button(
        "◇ Generate Quiz",
        type="primary",
    ):

        if not topic.strip():

            st.warning(
                "Please enter a quiz topic."
            )

            return

        prompt = f"""
Generate exactly {question_count} multiple-choice
questions about:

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

        response = ask_ai(
            prompt,
            "",
        )

        quiz = parse_quiz_response(
            response
        )

        if quiz is None:

            quiz = create_demo_quiz(
                topic,
                question_count,
            )

        st.session_state.quiz = quiz
        st.session_state.quiz_score = None

    quiz = st.session_state.quiz

    if quiz:

        st.markdown("---")
        st.markdown("## Quiz")

        answers = {}

        for index, question in enumerate(quiz):

            st.markdown(
                f"### {index + 1}. "
                f"{question['question']}"
            )

            selected = st.radio(
                "Select one answer",
                question["options"],
                key=f"quiz_question_{index}",
            )

            answers[index] = (
                question["options"].index(
                    selected
                )
            )

            st.markdown("---")

        if st.button(
            "Check My Score",
            type="primary",
        ):

            score = 0

            for index, question in enumerate(quiz):

                if (
                    answers[index]
                    == question["answer"]
                ):
                    score += 1

            st.session_state.quiz_score = score

        if st.session_state.quiz_score is not None:

            score = st.session_state.quiz_score
            total = len(quiz)

            percentage = round(
                (score / total) * 100
            )

            st.success(
                f"Score: {score}/{total} — "
                f"{percentage}%"
            )

            if percentage >= 80:

                st.info(
                    "Excellent performance. "
                    "Your understanding is strong."
                )

            elif percentage >= 60:

                st.info(
                    "Good progress. Review the questions "
                    "you answered incorrectly."
                )

            else:

                st.info(
                    "Keep practicing. Focus on your weak concepts."
                )


# ============================================================
# DOCUMENT ANALYZER
# ============================================================

def document_analyzer():

    show_hero(
        "DOCUMENT INTELLIGENCE",
        "Turn Study Material Into Knowledge",
        "Upload academic material and use EduGenius to "
        "summarize, explain and create practice material.",
    )

    uploaded_file = st.file_uploader(
        "Upload Study Material",
        type=[
            "pdf",
            "docx",
            "txt",
            "md",
        ],
    )

    if uploaded_file is None:

        st.info(
            "Upload a PDF, DOCX, TXT or Markdown file to begin."
        )

        return

    text = extract_document_text(
        uploaded_file
    )

    if not text.strip():

        st.error(
            "No readable text was found in the document."
        )

        return

    st.success(
        f"Document loaded: {uploaded_file.name}"
    )

    with st.expander(
        "Preview Extracted Content"
    ):

        st.text(
            text[:5000]
        )

    action = st.selectbox(
        "AI Action",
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

        task_map = {
            "Summarize":
                "Create a concise but complete summary.",

            "Create Revision Notes":
                "Create structured exam-focused revision notes.",

            "Generate Practice Questions":
                "Create useful practice questions from the material.",

            "Explain Difficult Concepts":
                "Identify difficult concepts and explain them clearly.",
        }

        prompt = f"""
You are an expert academic assistant.

Task:
{task_map[action]}

Student level:
{st.session_state.level}

Study material:
{text[:20000]}
"""

        fallback = f"""
## {action}

The document **{uploaded_file.name}**
was successfully extracted.

EduGenius is currently in Demo Mode.

Configure Gemini to enable live AI document analysis.

### Extracted Content

{text[:3000]}
"""

        result = ask_ai(
            prompt,
            fallback,
        )

        st.markdown("---")
        st.markdown(result)


# ============================================================
# LEARNING ANALYTICS
# ============================================================

def learning_analytics():

    show_hero(
        "PERFORMANCE INTELLIGENCE",
        "Understand Your Progress",
        "Visualize your learning activity, subject performance "
        "and areas that need additional attention.",
    )

    metric_1, metric_2, metric_3, metric_4 = st.columns(4)

    metric_1.metric(
        "Overall Progress",
        "78%",
        "+8%",
    )

    metric_2.metric(
        "Average Accuracy",
        "86%",
        "+4%",
    )

    metric_3.metric(
        "Study Streak",
        "12 days",
        "+2",
    )

    metric_4.metric(
        "Weak Topics",
        "3",
        "-2",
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

        scores = [
            88,
            82,
            76,
            91,
            68,
        ]

        chart = go.Figure()

        chart.add_trace(
            go.Bar(
                x=scores,
                y=subjects,
                orientation="h",
                text=[
                    f"{score}%"
                    for score in scores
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
                gridcolor="rgba(130,150,205,.07)",
            ),
            yaxis=dict(
                gridcolor="rgba(130,150,205,.05)",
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


# ============================================================
# PAGE ROUTER
# ============================================================

current_page = st.session_state.page

if current_page == "Dashboard":
    dashboard()

elif current_page == "Learning Assessment":
    learning_assessment()

elif current_page == "AI Study Tutor":
    ai_study_tutor()

elif current_page == "Study Planner":
    study_planner()

elif current_page == "Quiz Generator":
    quiz_generator()

elif current_page == "Document Analyzer":
    document_analyzer()

elif current_page == "Learning Analytics":
    learning_analytics()

else:
    dashboard()


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
    <div class="footer">
        <b style="color:#b5c0d8;">EduGenius AI</b>
        &nbsp;·&nbsp;
        Smart Learning Intelligence Platform
        &nbsp;·&nbsp;
        Python + Streamlit + Gemini
    </div>
    """,
    unsafe_allow_html=True,
)
