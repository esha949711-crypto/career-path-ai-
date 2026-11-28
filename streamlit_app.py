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
            st.info("Select **Career Assessment** from the left navigation.")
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

