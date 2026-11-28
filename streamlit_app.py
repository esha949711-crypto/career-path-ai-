import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(
    page_title="CareerPath AI | Career Guidance",
    page_icon="🧭",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------- STYLE: HTML + CSS --------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

:root {
  --bg: #08111f;
  --panel: #101d30;
  --panel2: #14243a;
  --line: rgba(160,190,230,.14);
  --text: #eef5ff;
  --muted: #9aabc2;
  --cyan: #54d6e8;
  --violet: #9b8cff;
}
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp { background: radial-gradient(circle at 80% 0%, #182a4a 0, #08111f 42%); color: var(--text); }
[data-testid="stHeader"] { background: transparent; }
[data-testid="stSidebar"] { background: #0b1728; border-right: 1px solid var(--line); }
[data-testid="stSidebar"] * { color: var(--text); }
h1,h2,h3 { font-family: 'Manrope', sans-serif !important; color: var(--text) !important; }
p, label, .stMarkdown { color: var(--text); }
small, .muted { color: var(--muted); }
.hero {
  padding: 30px 32px; border: 1px solid var(--line); border-radius: 24px;
  background: linear-gradient(115deg, rgba(31,61,97,.92), rgba(40,35,86,.82));
  box-shadow: 0 18px 55px rgba(0,0,0,.20); margin-bottom: 22px;
}
.eyebrow { color: #78e2ed; font-size: 12px; font-weight: 800; letter-spacing: 2px; text-transform: uppercase; }
.hero h1 { font-size: clamp(30px, 4vw, 48px); line-height: 1.08; margin: 10px 0; }
.hero p { color: #c3d2e8; font-size: 15px; max-width: 760px; }
.metric {
  background: linear-gradient(145deg, #14253c, #101b2d); border: 1px solid var(--line);
  padding: 18px; border-radius: 18px; min-height: 112px;
}
.metric-label { color: #9eb1ca; font-size: 12px; text-transform: uppercase; letter-spacing: 1px; }
.metric-value { color: #f4f8ff; font: 800 28px 'Manrope'; margin-top: 8px; }
.metric-note { color: #68d9d9; font-size: 12px; margin-top: 3px; }
.panel {
  background: rgba(17,31,50,.88); border: 1px solid var(--line);
  padding: 22px; border-radius: 20px; margin-bottom: 16px;
}
.career-card {
  background: linear-gradient(145deg, #152943, #111c30);
  border: 1px solid rgba(130,170,220,.18); border-radius: 18px;
  padding: 19px; height: 100%;
}
.pill { display: inline-block; padding: 5px 10px; border-radius: 99px;
  background: rgba(84,214,232,.12); color: #76e2ee; font-size: 11px; font-weight: 700; }
.tip { border-left: 3px solid #54d6e8; padding: 10px 14px; background: rgba(84,214,232,.07); border-radius: 0 12px 12px 0; color: #c8d8ec; }
div.stButton > button {
  background: linear-gradient(90deg, #36bfd1, #8275ee); color: #07111f;
  border: 0; border-radius: 12px; font-weight: 800; padding: .65rem 1.2rem;
}
div.stButton > button:hover { color: white; border: 1px solid #7de2ee; }
.stTextInput input,
.stTextArea textarea,
.stNumberInput input,
.stSelectbox [data-baseweb="select"],
.stMultiSelect [data-baseweb="select"],
.stSelectbox [data-baseweb="select"] > div,
.stMultiSelect [data-baseweb="select"] > div {
  background-color: #ffffff !important;
  color: #111827 !important;
  border-color: #b8c6d8 !important;
  -webkit-text-fill-color: #111827 !important;
}
.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
  color: #4b5563 !important;
  -webkit-text-fill-color: #4b5563 !important;
  opacity: 1;
}
[data-baseweb="tag"] {
  background-color: #e5e7eb !important;
  color: #111827 !important;
}
[data-baseweb="tag"] * {
  color: #111827 !important;
  -webkit-text-fill-color: #111827 !important;
}
[data-baseweb="popover"],
[data-baseweb="menu"],
[role="listbox"] {
  background: #ffffff !important;
  color: #111827 !important;
  border: 1px solid #d9e1ea;
}
[data-baseweb="popover"] *,
[data-baseweb="menu"] *,
[role="listbox"] *,
[role="option"] {
  color: #111827 !important;
  -webkit-text-fill-color: #111827 !important;
}
.stSelectbox [data-baseweb="select"] *,
.stMultiSelect [data-baseweb="select"] * {
  color: #111827 !important;
  -webkit-text-fill-color: #111827 !important;
}
.stSelectbox [data-baseweb="select"] svg,
.stMultiSelect [data-baseweb="select"] svg {
  fill: #111827 !important;
  color: #111827 !important;
}
.stProgress > div > div { background: linear-gradient(90deg,#54d6e8,#9b8cff); }
hr { border-color: var(--line); }
footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# -------------------- CAREER KNOWLEDGE BASE --------------------
CAREERS = [
    {
        "title": "Data Scientist", "field": "Data & AI", "icon": "📊",
        "description": "Turn data into insights, build predictive models, and support evidence-based decisions.",
        "skills": ["Python", "Statistics", "Machine Learning", "SQL", "Data Visualization"],
        "interests": ["Mathematics", "Technology", "Problem Solving", "Research"],
        "education": ["Mathematics", "Computer Science", "Statistics", "Engineering", "Business"],
        "level": "Intermediate to Advanced",
        "roadmap": ["Learn Python fundamentals", "Study statistics and probability", "Practice SQL and data cleaning",
                    "Learn pandas, NumPy, and visualization", "Build machine-learning projects", "Create a portfolio"]
    },
    {
        "title": "Machine Learning Engineer", "field": "Data & AI", "icon": "🤖",
        "description": "Develop, evaluate, and deploy machine-learning systems that solve practical problems.",
        "skills": ["Python", "Machine Learning", "Mathematics", "Deep Learning", "Software Development"],
        "interests": ["Mathematics", "Technology", "Problem Solving", "Research"],
        "education": ["Mathematics", "Computer Science", "Statistics", "Engineering"],
        "level": "Advanced",
        "roadmap": ["Strengthen Python and programming", "Learn linear algebra, calculus, and probability",
                    "Study supervised and unsupervised learning", "Build model evaluation skills",
                    "Explore deep learning and APIs", "Deploy and document ML projects"]
    },
    {
        "title": "Software Developer", "field": "Software & Technology", "icon": "💻",
        "description": "Design and build websites, applications, and software products.",
        "skills": ["Python", "JavaScript", "HTML/CSS", "Problem Solving", "Software Development"],
        "interests": ["Technology", "Creativity", "Problem Solving"],
        "education": ["Computer Science", "Engineering", "Mathematics", "Information Technology"],
        "level": "Beginner to Advanced",
        "roadmap": ["Choose a programming language", "Learn data structures and algorithms",
                    "Build responsive websites", "Learn databases and APIs", "Create full projects",
                    "Publish a portfolio and practice interviews"]
    },
    {
        "title": "UI/UX Designer", "field": "Design & Creativity", "icon": "🎨",
        "description": "Create intuitive digital experiences through user research, wireframes, and interface design.",
        "skills": ["UI/UX Design", "Creativity", "Communication", "Problem Solving"],
        "interests": ["Creativity", "Design", "Communication"],
        "education": ["Design", "Computer Science", "Business", "Fine Arts"],
        "level": "Beginner to Intermediate",
        "roadmap": ["Study design principles", "Learn user research basics", "Practice wireframing",
                    "Create prototypes in a design tool", "Test designs with users", "Build a case-study portfolio"]
    },
    {
        "title": "Cybersecurity Analyst", "field": "Software & Technology", "icon": "🛡️",
        "description": "Help protect systems, networks, and information by identifying and responding to security risks.",
        "skills": ["Networking", "Cybersecurity", "Problem Solving", "Python", "Communication"],
        "interests": ["Technology", "Problem Solving", "Research"],
        "education": ["Computer Science", "Engineering", "Information Technology"],
        "level": "Intermediate",
        "roadmap": ["Learn computer and networking fundamentals", "Study operating systems",
                    "Understand security principles", "Practice in legal training labs",
                    "Learn incident response", "Build a documented security portfolio"]
    },
    {
        "title": "Digital Marketing Specialist", "field": "Business & Marketing", "icon": "📣",
        "description": "Grow brands through content, search, social media, analytics, and campaign optimization.",
        "skills": ["Communication", "Creativity", "Data Analysis", "Digital Marketing"],
        "interests": ["Business", "Creativity", "Communication"],
        "education": ["Business", "Marketing", "Media Studies", "Computer Science"],
        "level": "Beginner to Intermediate",
        "roadmap": ["Learn marketing fundamentals", "Explore SEO and social platforms",
                    "Practice content planning", "Study campaign analytics", "Run a small test campaign",
                    "Create a results-focused portfolio"]
    },
    {
        "title": "Business Analyst", "field": "Business & Marketing", "icon": "📈",
        "description": "Understand business needs, analyze processes, and translate evidence into recommendations.",
        "skills": ["Data Analysis", "Communication", "Problem Solving", "SQL", "Excel"],
        "interests": ["Business", "Mathematics", "Problem Solving", "Communication"],
        "education": ["Business", "Mathematics", "Economics", "Computer Science", "Engineering"],
        "level": "Beginner to Intermediate",
        "roadmap": ["Learn business analysis concepts", "Improve Excel and data handling",
                    "Study SQL and dashboards", "Practice requirements gathering",
                    "Analyze a real-world case", "Prepare a portfolio of business insights"]
    },
    {
        "title": "AI Product Manager", "field": "Business & AI", "icon": "🧭",
        "description": "Connect user needs, business goals, and technical teams to guide AI product development.",
        "skills": ["Communication", "Problem Solving", "Data Analysis", "Machine Learning", "Project Management"],
        "interests": ["Business", "Technology", "Communication", "Creativity"],
        "education": ["Business", "Computer Science", "Engineering", "Mathematics"],
        "level": "Intermediate",
        "roadmap": ["Learn product management basics", "Understand user research",
                    "Build data literacy", "Learn AI capabilities and limitations",
                    "Write a product brief", "Create a product case study"]
    },
]

SKILL_OPTIONS = sorted({s for c in CAREERS for s in c["skills"]} |
                       {"Excel", "SQL", "Networking", "Project Management", "Communication",
                        "Creativity", "Digital Marketing", "UI/UX Design", "HTML/CSS",
                        "Software Development", "Mathematics", "Statistics"})

if "active_page" not in st.session_state:
    st.session_state.active_page = "Overview"

def recommend_careers(education, interests, skills, goal):
    results = []
    for career in CAREERS:
        interest_matches = len(set(interests) & set(career["interests"]))
        skill_matches = len(set(skills) & set(career["skills"]))
        education_match = 1 if education in career["education"] else 0
        goal_match = 1 if goal == "Explore career options" else (
            1 if goal.lower() in career["field"].lower() or goal.lower() in career["title"].lower() else 0
        )
        score = (interest_matches * 3) + (skill_matches * 2) + (education_match * 2) + goal_match
        max_score = (len(career["interests"]) * 3) + (len(career["skills"]) * 2) + 3
        percentage = min(98, round((score / max_score) * 100))
        results.append((percentage, career, skill_matches))
    return sorted(results, key=lambda x: x[0], reverse=True)

# -------------------- SIDEBAR NAVIGATION --------------------
with st.sidebar:
    st.markdown("## 🧭 CareerPath **AI**")
    st.caption("Your future. Your direction.")
    st.markdown("---")
    nav_pages = ["Overview", "Career Assessment", "Career Explorer", "My Roadmap", "About"]
    page = st.radio(
        "NAVIGATION",
        nav_pages,
        index=nav_pages.index(st.session_state.active_page),
        label_visibility="visible"
    )
    st.session_state.active_page = page
    st.markdown("---")
    st.markdown('<div class="tip">Discover careers that align with your interests, education, and skills.</div>', unsafe_allow_html=True)
    st.caption("Career suggestions are educational guidance, not a guarantee of employment.")

# -------------------- HEADER --------------------
st.markdown("""
<div class="hero">
  <div class="eyebrow">AI-POWERED CAREER DISCOVERY</div>
  <h1>Build a career that<br><span style="color:#70e1eb">fits your future.</span></h1>
  <p>Explore career possibilities, understand the skills employers look for, and create a practical learning roadmap — all in one place.</p>
</div>
""", unsafe_allow_html=True)

# Session state
if "recommendations" not in st.session_state:
    st.session_state.recommendations = []
if "profile" not in st.session_state:
    st.session_state.profile = {}

# -------------------- OVERVIEW --------------------
if page == "Overview":
    st.subheader("Your career command center")
    st.write("Start with a short assessment to receive career matches and a personalized skill-development roadmap.")
    a, b, c, d = st.columns(4)
    for col, label, value, note in [
        (a, "CAREER PATHS", "8+", "Explore multiple fields"),
        (b, "SKILL AREAS", "20+", "Identify growth opportunities"),
        (c, "ASSESSMENT", "5 min", "Quick profile setup"),
        (d, "ROADMAP", "Actionable", "Plan your next steps")
    ]:
        with col:
            st.markdown(f'<div class="metric"><div class="metric-label">{label}</div><div class="metric-value">{value}</div><div class="metric-note">{note}</div></div>', unsafe_allow_html=True)
    st.markdown("")
    left, right = st.columns([1.25, 1])
    with left:
        st.markdown('<div class="panel"><h3>✨ How CareerPath AI works</h3><p style="color:#a9bad0">A simple process to turn self-discovery into a practical plan.</p><p>01 &nbsp; <b>Tell us about yourself</b><br><span style="color:#9aabc2">Add your education, interests, and current skills.</span></p><p>02 &nbsp; <b>Explore your matches</b><br><span style="color:#9aabc2">Review ranked career suggestions and match explanations.</span></p><p>03 &nbsp; <b>Close your skill gaps</b><br><span style="color:#9aabc2">See which skills to develop next.</span></p><p>04 &nbsp; <b>Follow your roadmap</b><br><span style="color:#9aabc2">Turn recommendations into clear learning actions.</span></p></div>', unsafe_allow_html=True)
    with right:
        st.markdown('<div class="panel"><h3>🚀 Featured career fields</h3><p><span class="pill">DATA & AI</span> &nbsp; Data Scientist · ML Engineer</p><p><span class="pill">TECHNOLOGY</span> &nbsp; Software Developer · Cybersecurity Analyst</p><p><span class="pill">CREATIVE</span> &nbsp; UI/UX Designer</p><p><span class="pill">BUSINESS</span> &nbsp; Business Analyst · Digital Marketer</p><p><span class="pill">AI & BUSINESS</span> &nbsp; AI Product Manager</p></div>', unsafe_allow_html=True)
    if st.button("Start my career assessment →", use_container_width=True):
        st.session_state.active_page = "Career Assessment"
        st.rerun()

# -------------------- ASSESSMENT --------------------
elif page == "Career Assessment":
    st.subheader("🧩 Career assessment")
    st.write("Share a little about yourself. The recommendation engine will compare your profile with career skill and interest requirements.")
    with st.form("career_assessment"):
        col1, col2 = st.columns(2)
        with col1:
            name = st.text_input("Your name (optional)", placeholder="Enter your name")
            education = st.selectbox("Your education background", [
                "Mathematics", "Computer Science", "Statistics", "Engineering", "Business",
                "Economics", "Design", "Marketing", "Information Technology", "Fine Arts", "Other"
            ])
            experience = st.selectbox("Experience level", ["Student / Beginner", "Some experience", "Experienced"])
        with col2:
            goal = st.selectbox("Career direction", [
                "Explore career options", "Data & AI", "Software & Technology",
                "Design & Creativity", "Business & Marketing", "Business & AI"
            ])
            hours = st.selectbox("Time available for learning each week", ["1–3 hours", "4–7 hours", "8–12 hours", "13+ hours"])
        interests = st.multiselect("What interests you?", [
            "Mathematics", "Technology", "Problem Solving", "Research", "Creativity",
            "Design", "Communication", "Business"
        ], default=["Technology", "Problem Solving"])
        skills = st.multiselect("Which skills do you already have?", SKILL_OPTIONS)
        submitted = st.form_submit_button("✨ Generate my career recommendations", use_container_width=True)
    if submitted:
        if not interests:
            st.warning("Please select at least one interest so the system can make a useful comparison.")
        else:
            st.session_state.recommendations = recommend_careers(education, interests, skills, goal)
            st.session_state.profile = {
                "name": name.strip() or "Career Explorer", "education": education,
                "experience": experience, "goal": goal, "hours": hours,
                "interests": interests, "skills": skills
            }
            st.success("Your career profile has been analyzed. Open **My Roadmap** or review your matches below.")
    if st.session_state.recommendations:
        st.markdown("---")
        st.subheader("Your top career matches")
        for score, career, skill_matches in st.session_state.recommendations[:3]:
            with st.container():
                st.markdown(f"""
                <div class="career-card">
                  <div class="pill">{career['field']}</div>
                  <h3 style="margin:12px 0 5px">{career['icon']} {career['title']}</h3>
                  <p style="color:#a9bad0">{career['description']}</p>
                  <b style="color:#78e2ed">Profile alignment: {score}%</b>
                  <p style="color:#a9bad0;font-size:13px">Matched skills: {skill_matches} · Typical level: {career['level']}</p>
                </div>""", unsafe_allow_html=True)
                st.progress(score / 100)
                missing = [s for s in career["skills"] if s not in st.session_state.profile.get("skills", [])]
                st.caption("Skills to develop: " + (", ".join(missing) if missing else "Keep strengthening your current skill set."))

# -------------------- CAREER EXPLORER --------------------
elif page == "Career Explorer":
    st.subheader("🔎 Explore career paths")
    chosen_field = st.selectbox("Filter by career field", ["All fields"] + sorted({c["field"] for c in CAREERS}))
    filtered = [c for c in CAREERS if chosen_field == "All fields" or c["field"] == chosen_field]
    for start in range(0, len(filtered), 2):
        cols = st.columns(2)
        for col, career in zip(cols, filtered[start:start+2]):
            with col:
                st.markdown(f"""
                <div class="career-card">
                  <div class="pill">{career['field']}</div>
                  <h3>{career['icon']} {career['title']}</h3>
                  <p style="color:#a9bad0;min-height:60px">{career['description']}</p>
                  <p><b>Typical level:</b> {career['level']}</p>
                  <p><b>Core skills:</b> {', '.join(career['skills'])}</p>
                </div>""", unsafe_allow_html=True)

# -------------------- ROADMAP --------------------
elif page == "My Roadmap":
    st.subheader("🗺️ Your learning roadmap")
    if not st.session_state.recommendations:
        st.info("Complete the Career Assessment first. Your recommended learning roadmap will appear here.")
        if st.button("Go to Career Assessment"):
            st.session_state.active_page = "Career Assessment"
            st.rerun()
    else:
        profile = st.session_state.profile
        st.write(f"Personalized starting point for **{profile.get('name', 'Career Explorer')}** · {profile.get('hours', 'Flexible study time')} per week")
        options = [item[1]["title"] for item in st.session_state.recommendations[:5]]
        selected = st.selectbox("Choose a career roadmap", options)
        career = next(c for c in CAREERS if c["title"] == selected)
        st.markdown(f'<div class="panel"><span class="pill">{career["field"]}</span><h2>{career["icon"]} {career["title"]}</h2><p style="color:#a9bad0">{career["description"]}</p></div>', unsafe_allow_html=True)
        missing = [s for s in career["skills"] if s not in profile.get("skills", [])]
        st.markdown("#### Your skill gap")
        if missing:
            st.write("Prioritize developing these skills:")
            st.write(" · ".join(missing))
        else:
            st.success("Your selected skills cover the listed core skills. Focus on projects and deeper practice.")
        st.markdown("#### Recommended learning steps")
        for i, step in enumerate(career["roadmap"], 1):
            st.markdown(f'<div class="panel" style="padding:14px 18px"><span class="pill">STEP {i:02d}</span> &nbsp; {step}</div>', unsafe_allow_html=True)
        report = f"""CAREERPATH AI - CAREER GUIDANCE REPORT
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}
Name: {profile.get('name')}
Education: {profile.get('education')}
Experience: {profile.get('experience')}
Interests: {', '.join(profile.get('interests', []))}
Current skills: {', '.join(profile.get('skills', [])) or 'Not specified'}

SELECTED CAREER: {career['title']}
FIELD: {career['field']}
DESCRIPTION: {career['description']}

SKILLS TO DEVELOP: {', '.join(missing) or 'Continue improving current skills'}

LEARNING ROADMAP:
""" + "\n".join(f"{i}. {step}" for i, step in enumerate(career["roadmap"], 1))
        st.download_button("⬇️ Download my career report", report, file_name="careerpath_ai_report.txt", mime="text/plain", use_container_width=True)

# -------------------- ABOUT --------------------
elif page == "About":
    st.subheader("About CareerPath AI")
    st.markdown("""
    <div class="panel">
      <h3>Purpose</h3>
      <p style="color:#a9bad0">CareerPath AI is a career exploration prototype that helps learners connect their education, interests, and current skills with possible career paths.</p>
      <h3>How recommendations are generated</h3>
      <p style="color:#a9bad0">This starter version uses a transparent, rule-based matching score. It compares selected interests, skills, education background, and career direction against a small career knowledge base. The percentage is a profile-alignment indicator, not a probability of getting a job or a validated psychometric score.</p>
      <h3>Important note</h3>
      <p style="color:#a9bad0">Use the suggestions as a starting point for research. Career decisions should also consider your goals, local job market, finances, and advice from qualified mentors.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")
st.markdown("<p style='text-align:center;color:#71839c;font-size:12px'>CAREERPATH AI · Discover your direction. Build your future.</p>", unsafe_allow_html=True)
