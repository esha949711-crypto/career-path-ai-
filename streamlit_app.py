"""CareerPath AI - Career Guidance System (Streamlit).

Rule-based, transparent matching: no external APIs, no invented statistics.
Run:  pip install -r requirements.txt  ->  streamlit run app.py
"""
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="CareerPath AI", page_icon="🧭", layout="wide")

# ----------------------------------------------------------------- DATA
CAREERS = {
    "Data Scientist": {
        "field": "Data & AI",
        "about": "Turns data into decisions using statistics, programming and modelling.",
        "interests": ["Data & Analytics", "Mathematics", "Research", "Artificial Intelligence"],
        "skills": ["Python", "Statistics", "SQL", "Machine Learning", "Data Visualization", "Problem Solving"],
        "education": "BS in Mathematics, Statistics, Computer Science or related field",
        "roadmap": ["Build a strong base in statistics and linear algebra", "Learn Python, pandas and SQL",
                    "Study machine learning and model evaluation", "Complete 3 portfolio projects with real datasets",
                    "Apply for internships or junior analyst roles"],
    },
    "AI / ML Engineer": {
        "field": "Data & AI",
        "about": "Builds, trains and deploys machine learning systems.",
        "interests": ["Artificial Intelligence", "Programming", "Mathematics", "Research"],
        "skills": ["Python", "Machine Learning", "Linear Algebra", "Statistics", "Problem Solving", "Git"],
        "education": "BS in Computer Science, Mathematics or Engineering",
        "roadmap": ["Master Python and core mathematics", "Learn ML and deep learning frameworks",
                    "Build and deploy a model as a small app", "Contribute to open-source or research projects",
                    "Apply for ML internships"],
    },
    "Operations Research Analyst": {
        "field": "Mathematics & Optimization",
        "about": "Uses optimization and modelling to improve how organizations run.",
        "interests": ["Mathematics", "Data & Analytics", "Business", "Research"],
        "skills": ["Optimization", "Statistics", "Python", "Excel", "Problem Solving", "Communication"],
        "education": "BS in Mathematics, Industrial Engineering or Operations Research",
        "roadmap": ["Study linear programming and optimization theory", "Learn Excel Solver and Python (SciPy / PuLP)",
                    "Model a real problem such as inventory or scheduling", "Practise presenting results to non-technical audiences",
                    "Apply for analyst roles in supply chain, banking or consulting"],
    },
    "Actuary": {
        "field": "Finance & Risk",
        "about": "Measures and manages financial risk using probability and statistics.",
        "interests": ["Mathematics", "Business", "Finance"],
        "skills": ["Statistics", "Probability", "Excel", "Problem Solving", "Communication"],
        "education": "BS in Mathematics or Statistics, followed by professional actuarial exams",
        "roadmap": ["Strengthen probability and financial mathematics", "Check the professional exam path for your region",
                    "Learn Excel and a programming language", "Seek an insurance or consulting internship",
                    "Begin professional exams"],
    },
    "Software Developer": {
        "field": "Technology",
        "about": "Designs and builds software products and tools.",
        "interests": ["Programming", "Technology", "Problem Solving"],
        "skills": ["Python", "JavaScript", "Git", "SQL", "Problem Solving", "Teamwork"],
        "education": "BS in Computer Science or equivalent self-built portfolio",
        "roadmap": ["Learn one language deeply", "Understand data structures and algorithms",
                    "Build and publish three projects on GitHub", "Learn databases and web basics",
                    "Apply for internships"],
    },
    "UI/UX Designer": {
        "field": "Design",
        "about": "Designs how digital products look, feel and work for people.",
        "interests": ["Graphic Design", "Technology", "Creativity"],
        "skills": ["Graphic Design", "Figma", "User Research", "Creativity", "Communication", "Typography"],
        "education": "Degree in design, HCI or a strong self-built portfolio",
        "roadmap": ["Learn design fundamentals: layout, colour, typography", "Practise in Figma",
                    "Study user research and usability testing", "Create 3 case studies for a portfolio",
                    "Apply for design internships"],
    },
    "Video Editor / Content Creator": {
        "field": "Media & Creative",
        "about": "Produces video and digital content, increasingly with AI-assisted tools.",
        "interests": ["Video & Media", "Creativity", "Artificial Intelligence", "Graphic Design"],
        "skills": ["Video Editing", "Creativity", "Graphic Design", "Storytelling", "AI Tools", "Communication"],
        "education": "Portfolio-driven; media or design courses are helpful",
        "roadmap": ["Master one editing tool", "Learn storytelling and pacing", "Explore AI video and image tools",
                    "Publish consistently to build a portfolio", "Take freelance or channel-management work"],
    },
    "Academic / Researcher": {
        "field": "Education & Research",
        "about": "Advances knowledge through research and teaches the next generation.",
        "interests": ["Research", "Mathematics", "Teaching"],
        "skills": ["Research", "Writing", "Statistics", "Problem Solving", "Communication", "Critical Thinking"],
        "education": "BS, then MS/MPhil and PhD in your chosen subject",
        "roadmap": ["Maintain a strong academic record", "Find a supervisor and join a research group",
                    "Write and present a small research paper", "Apply for MS/MPhil and scholarships",
                    "Pursue a PhD"],
    },
    "Digital Marketer": {
        "field": "Business & Media",
        "about": "Grows audiences and customers through digital channels.",
        "interests": ["Business", "Creativity", "Video & Media"],
        "skills": ["Communication", "Creativity", "Data Visualization", "Storytelling", "Graphic Design", "Excel"],
        "education": "Any degree; marketing certifications are helpful",
        "roadmap": ["Learn SEO, social and email basics", "Run a small campaign for a real page or club",
                    "Learn analytics tools", "Build a results-focused portfolio", "Apply for junior marketing roles"],
    },
}
ALL_SKILLS = sorted({s for c in CAREERS.values() for s in c["skills"]})
ALL_INTERESTS = sorted({i for c in CAREERS.values() for i in c["interests"]})


def match(skills, interests):
    rows = []
    for name, c in CAREERS.items():
        s = len(set(skills) & set(c["skills"])) / len(c["skills"])
        i = len(set(interests) & set(c["interests"])) / len(c["interests"])
        rows.append({"Career": name, "Field": c["field"], "Skills match": round(s * 100),
                     "Interest match": round(i * 100), "Overall": round((0.6 * s + 0.4 * i) * 100)})
    return pd.DataFrame(rows).sort_values("Overall", ascending=False).reset_index(drop=True)


# ----------------------------------------------------------------- STYLE
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
:root{--navy:#102542;--deep:#091A30;--purple:#8B7FD6;--soft:#EEEBFB;--bg:#F4F7FB;--ink:#172033;--mute:#64748B;--line:#E2E8F0;}
html,body,[class*="css"],.stApp{font-family:'Inter',sans-serif;color:var(--ink);}
.stApp{background:var(--bg);}
[data-testid="stSidebar"]{background:var(--deep);}
[data-testid="stSidebar"] *{color:#E8EDF5 !important;}
h1,h2,h3{font-weight:600;color:var(--navy);letter-spacing:-0.01em;}
.hero{background:linear-gradient(135deg,var(--deep),var(--navy));border-radius:16px;padding:48px 44px;color:#fff;margin-bottom:24px;}
.hero h1{color:#fff;font-size:2.4rem;margin:0 0 10px;}
.hero p{color:#C9D3E3;max-width:640px;font-size:1.05rem;line-height:1.6;margin:0;}
.card{background:#fff;border:1px solid var(--line);border-radius:12px;padding:20px 22px;box-shadow:0 1px 3px rgba(16,37,66,.06);height:100%;}
.card h4{margin:0 0 6px;color:var(--navy);font-weight:600;}
.card p{margin:0;color:var(--mute);font-size:.93rem;line-height:1.55;}
.tag{display:inline-block;background:var(--soft);color:#4B3FA8;border-radius:999px;padding:3px 11px;font-size:.8rem;font-weight:500;margin:2px 4px 2px 0;}
.tag.ok{background:#DCFCE7;color:#166534;} .tag.gap{background:#FEF3C7;color:#92400E;}
.score{font-size:2rem;font-weight:700;color:var(--navy);}
.stButton>button{background:var(--navy);color:#fff;border:0;border-radius:8px;font-weight:500;padding:.55rem 1.3rem;}
.stButton>button:hover{background:var(--purple);color:#fff;}
.stProgress>div>div>div>div{background:var(--purple);}
.kpi{background:#fff;border:1px solid var(--line);border-left:4px solid var(--purple);border-radius:12px;padding:18px 20px;box-shadow:0 1px 3px rgba(16,37,66,.06);}
.kv{font-size:1.5rem;font-weight:700;color:var(--navy);line-height:1.25;} .kl{color:var(--mute);font-size:.85rem;font-weight:500;margin-top:2px;}
.card{transition:box-shadow .2s;} .card:hover{box-shadow:0 6px 18px rgba(16,37,66,.12);}
footer,#MainMenu{visibility:hidden;}
</style>""", unsafe_allow_html=True)


def style(fig, title):
    fig.update_layout(title=title, title_font_size=15, font_family="Inter", paper_bgcolor="rgba(0,0,0,0)",
                      plot_bgcolor="rgba(0,0,0,0)", margin=dict(l=10, r=10, t=50, b=10), height=340,
                      colorway=["#8B7FD6", "#102542", "#2563EB", "#C4B8F5", "#64748B"])
    return fig


def tags(items, cls=""):
    return "".join(f'<span class="tag {cls}">{t}</span>' for t in items) or "<span class='tag'>None</span>"


# ----------------------------------------------------------------- NAV
st.sidebar.markdown("## 🧭 CareerPath AI")
st.sidebar.caption("Career Guidance System")
page = st.sidebar.radio("Navigate", ["Home", "Dashboard", "Career Assessment", "Career Explorer", "Skill Gap Analyzer",
                                     "Roadmap", "About"], label_visibility="collapsed")
st.session_state.setdefault("skills", [])
st.session_state.setdefault("interests", [])

# ----------------------------------------------------------------- PAGES
if page == "Home":
    st.markdown("""<div class="hero"><h1>Find the career that fits you</h1>
    <p>Tell CareerPath AI what you are good at and what interests you. Get ranked career matches,
    the skills you still need, and a step-by-step roadmap.</p></div>""", unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns(4)
    for col, (t, d) in zip([c1, c2, c3, c4], [
        ("Career Assessment", "Select your skills and interests to get ranked matches."),
        ("Career Explorer", "Search and filter careers by field and skill."),
        ("Skill Gap Analyzer", "See which skills you have and which to learn next."),
        ("Roadmap", "Follow clear steps toward your chosen career.")]):
        col.markdown(f'<div class="card"><h4>{t}</h4><p>{d}</p></div>', unsafe_allow_html=True)
    st.write("")
    st.info("Start with **Career Assessment** in the sidebar.")

elif page == "Dashboard":
    st.title("Dashboard")
    sk, it = st.session_state.skills, st.session_state.interests
    fields = pd.DataFrame([{"Career": n, "Field": c["field"]} for n, c in CAREERS.items()])
    ready = bool(sk and it)
    if ready:
        df = match(sk, it)
        top = df.iloc[0]
        vals = [(top["Career"], "Top match"), (f'{top["Overall"]}%', "Best overall score"),
                (len(sk), "Skills selected"), (len(it), "Interests selected")]
    else:
        vals = [(len(CAREERS), "Careers in database"), (fields["Field"].nunique(), "Career fields"),
                (len(ALL_SKILLS), "Skills tracked"), (len(ALL_INTERESTS), "Interest areas")]
    for col, (v, l) in zip(st.columns(4), vals):
        col.markdown(f'<div class="kpi"><div class="kv">{v}</div><div class="kl">{l}</div></div>', unsafe_allow_html=True)
    st.write("")
    if not ready:
        st.info("Complete the Career Assessment to personalise this dashboard with your own matches.")
    a, b = st.columns(2)
    if ready:
        a.plotly_chart(style(px.bar(df.sort_values("Overall"), x="Overall", y="Career", orientation="h",
                                    range_x=[0, 100]), "Career match scores (%)"), use_container_width=True)
        radar = go.Figure()
        for _, r in df.head(3).iterrows():
            v = [r["Skills match"], r["Interest match"], r["Overall"]]
            radar.add_trace(go.Scatterpolar(r=v + v[:1], theta=["Skills", "Interests", "Overall", "Skills"],
                                            fill="toself", name=r["Career"], opacity=0.6))
        radar.update_layout(polar=dict(radialaxis=dict(range=[0, 100])))
        b.plotly_chart(style(radar, "Top 3 matches compared"), use_container_width=True)
    else:
        counts = fields["Field"].value_counts().reset_index()
        a.plotly_chart(style(px.pie(counts, names="Field", values="count", hole=0.55), "Careers by field"),
                       use_container_width=True)
    demand = pd.Series([s for c in CAREERS.values() for s in c["skills"]]).value_counts().head(8).reset_index()
    demand.columns = ["Skill", "Careers requiring it"]
    (b if not ready else st).plotly_chart(
        style(px.bar(demand.sort_values("Careers requiring it"), x="Careers requiring it", y="Skill",
                     orientation="h"), "Most transferable skills in this dataset"), use_container_width=True)

elif page == "Career Assessment":
    st.title("Career Assessment")
    st.caption("Your matches are calculated as 60% skills overlap and 40% interest overlap.")
    with st.form("assess"):
        name = st.text_input("Your name (optional)")
        skills = st.multiselect("Skills you already have", ALL_SKILLS, default=st.session_state.skills)
        interests = st.multiselect("Areas that interest you", ALL_INTERESTS, default=st.session_state.interests)
        go = st.form_submit_button("Get my career matches")
    if go:
        if not skills or not interests:
            st.error("Select at least one skill and one interest to calculate matches.")
        else:
            st.session_state.skills, st.session_state.interests = skills, interests
            st.success(f"Matches ready{', ' + name if name else ''}.")
    if st.session_state.skills and st.session_state.interests:
        df = match(st.session_state.skills, st.session_state.interests)
        st.subheader("Top matches")
        for _, r in df.head(3).iterrows():
            c = CAREERS[r["Career"]]
            st.markdown(f'<div class="card"><span class="score">{r["Overall"]}%</span> '
                        f'<b>&nbsp;{r["Career"]}</b><p>{c["about"]}</p></div>', unsafe_allow_html=True)
            st.progress(int(r["Overall"]))
        st.subheader("All careers")
        st.bar_chart(df.set_index("Career")[["Overall"]], color="#8B7FD6")
        st.dataframe(df, use_container_width=True, hide_index=True)
        st.download_button("Download results (CSV)", df.to_csv(index=False), "career_matches.csv", "text/csv")

elif page == "Career Explorer":
    st.title("Career Explorer")
    q = st.text_input("Search careers or skills", placeholder="e.g. Python, design, research")
    fields = st.multiselect("Field", sorted({c["field"] for c in CAREERS.values()}))
    shown = 0
    for name, c in CAREERS.items():
        hay = (name + " " + " ".join(c["skills"])).lower()
        if (q and q.lower() not in hay) or (fields and c["field"] not in fields):
            continue
        shown += 1
        with st.expander(f"{name}  ·  {c['field']}"):
            st.write(c["about"])
            st.markdown("**Key skills**")
            st.markdown(tags(c["skills"]), unsafe_allow_html=True)
            st.markdown(f"**Education path:** {c['education']}")
    if not shown:
        st.warning("No careers match. Clear the search or remove a field filter.")

elif page == "Skill Gap Analyzer":
    st.title("Skill Gap Analyzer")
    target = st.selectbox("Target career", list(CAREERS))
    have = st.multiselect("Skills you have", ALL_SKILLS, default=st.session_state.skills)
    req = CAREERS[target]["skills"]
    got, gap = [s for s in req if s in have], [s for s in req if s not in have]
    pct = round(len(got) / len(req) * 100)
    g = go.Figure(go.Indicator(mode="gauge+number", value=pct, number={"suffix": "%"},
                  gauge={"axis": {"range": [0, 100]}, "bar": {"color": "#8B7FD6"}}))
    st.plotly_chart(style(g, "Skill readiness"), use_container_width=True)
    a, b = st.columns(2)
    a.markdown("**Skills you have**")
    a.markdown(tags(got, "ok"), unsafe_allow_html=True)
    b.markdown("**Skills to build**")
    b.markdown(tags(gap, "gap"), unsafe_allow_html=True)

elif page == "Roadmap":
    st.title("Career Roadmap")
    target = st.selectbox("Choose a career", list(CAREERS))
    c = CAREERS[target]
    st.markdown(f"**Education path:** {c['education']}")
    done = 0
    for i, step in enumerate(c["roadmap"]):
        if st.checkbox(step, key=f"{target}-{i}"):
            done += 1
    st.progress(done / len(c["roadmap"]))
    st.caption(f"{done} of {len(c['roadmap'])} steps completed")

else:
    st.title("About CareerPath AI")
    st.write("CareerPath AI is a rule-based career guidance system. It compares your selected skills and "
             "interests with a built-in career dataset and ranks the closest matches. It does not use "
             "salary or job-market statistics, and results are guidance, not guarantees. "
             "You can extend the `CAREERS` dictionary in `app.py` with more careers.")
