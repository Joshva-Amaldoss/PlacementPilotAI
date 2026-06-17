import streamlit as st
import pandas as pd
import plotly.express as px
import os
import sys
from datetime import datetime
from PyPDF2 import PdfReader
from docx import Document

# Add src to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.database import (initialize_database, save_activity, get_user_activity, save_resume_score, get_resume_scores, save_interview_score, get_interview_scores)
initialize_database()

from src.ai_engine import ai_engine
from src.skill_analyzer import skill_analyzer
from src.roadmap_generator import roadmap_generator
from src.project_mentor import project_mentor
from src.resume_analyzer import resume_analyzer
from src.interview_assistant import interview_assistant
from src.rag_engine import rag_engine
from src.utils import CUSTOM_CSS, generate_pdf_report
from src.auth import register_user, login_user

# Page Config
st.set_page_config(
    page_title="PlacementPilot AI",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Session State Initialization
if 'profile' not in st.session_state:
    st.session_state.profile = {
        'name': '', 'degree': '', 'department': '', 'current_year': '1st Year',
        'cgpa': 0.0, 'skills': [], 'target_role': 'Software Developer'
    }
if 'analysis' not in st.session_state:
    st.session_state.analysis = None

if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

if 'dark_mode' not in st.session_state:
    st.session_state.dark_mode = False

if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False

if 'current_user' not in st.session_state:
    st.session_state.current_user = None

# Apply Custom CSS
if not st.session_state.dark_mode:
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

if not st.session_state.logged_in:

    st.title("🚀 PlacementPilot AI")

    tab1, tab2 = st.tabs(["Login", "Register"])

    with tab1:

        username = st.text_input("Username")

        password = st.text_input(
            "Password",
            type="password"
        )

        if st.button("Login"):

            user = login_user(
                username,
                password
            )

            if user:

                st.session_state.logged_in = True
                st.session_state.current_user = username

                st.rerun()

            else:
                st.error("Invalid username or password")

    with tab2:

        reg_username = st.text_input(
            "Username",
            key="reg_user"
        )

        reg_email = st.text_input(
            "Email",
            key="reg_email"
        )

        reg_password = st.text_input(
            "Password",
            type="password",
            key="reg_pass"
        )

        if st.button("Register"):

            success, msg = register_user(
                reg_username,
                reg_email,
                reg_password
            )

            if success:
                st.success(msg)
            else:
                st.error(msg)

    st.stop()

# Sidebar Navigation
with st.sidebar:
    st.title("🚀 PlacementPilot AI")

    st.success(
        f"👋 Welcome, {st.session_state.current_user}"
    )

    if st.button("🚪 Logout"):
        st.session_state.logged_in = False
        st.session_state.current_user = None
        st.rerun()

    if ai_engine.is_online:
        st.success("🟢 AI Mode Active")
    else:
        st.warning("🟡 Offline Smart Mode")
    
    st.divider()
    page = st.radio("Navigation",[
        "📊 Dashboard",
        "🔍 Skill Analyzer",
        "🎯 Placement Roadmap",
        "💡 Project Mentor",
        "📄 Resume Analyzer",
        "🎙️ Interview Assistant",
        "💬 Career Mentor Chat",
        "📈 My Activity"
    ])

    #if st.session_state.current_user == "admin":
     #   pages.append("👑 Admin Dashboard")

    #page = st.radio(
     #   "Navigation",
      #  pages
    #)
    
    st.divider()
   # Dark Mode Toggle
    st.session_state.dark_mode = st.checkbox(
        "🌙 Dark Mode",
        value=st.session_state.dark_mode
    )

if st.session_state.dark_mode:

    st.markdown("""
    <style>

    .stApp {
        background-color: #0F172A !important;
        color: white !important;
    }

    section[data-testid="stSidebar"] {
        background-color: #111827 !important;
    }

    section[data-testid="stSidebar"] * {
        color: white !important;
    }

    .main {
        background-color: #0F172A !important;
    }

    [data-testid="stAppViewContainer"] {
        background-color: #0F172A !important;
    }

    [data-testid="stHeader"] {
        background-color: #0F172A !important;
    }

    h1, h2, h3, h4, h5, h6, p, label, span {
        color: white !important;
    }
    /* Buttons */
    .stButton > button {
        background-color: #2563EB !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        font-weight: bold !important;
    }

    /* Text Inputs */
    .stTextInput input,
    .stTextArea textarea,
    .stNumberInput input {
        background-color: #1E293B !important;
        color: white !important;
        border: 1px solid #334155 !important;
    }

    /* Select Boxes */
    .stSelectbox div[data-baseweb="select"] {
        background-color: #1E293B !important;
        color: white !important;
    }

    /* File Uploader */
    [data-testid="stFileUploader"] {
        background-color: #1E293B !important;
        color: white !important;
        border-radius: 10px !important;
    }

    /* Radio Buttons */
    .stRadio label {
        color: white !important;
    }
    /* All buttons */
button {
    background-color: #2563EB !important;
    color: white !important;
}

/* Primary buttons */
.stButton > button {
    background-color: #2563EB !important;
    color: white !important;
    border: none !important;
}

/* File uploader button */
[data-testid="stFileUploader"] button {
    background-color: #2563EB !important;
    color: white !important;
}

/* Download buttons */
.stDownloadButton > button {
    background-color: #2563EB !important;
    color: white !important;
}

/* Form submit buttons */
button[kind="primary"] {
    background-color: #2563EB !important;
    color: white !important;
}

button[kind="secondary"] {
    background-color: #374151 !important;
    color: white !important;
}

    </style>
    """, unsafe_allow_html=True)

# Helper: Render Metric Card
def metric_card(label, value):
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
    </div>
    """, unsafe_allow_html=True)

# Pages
if page == "📊 Dashboard":
    st.title("Placement Dashboard")

    st.success(
        f"Welcome back, {st.session_state.current_user}!"
    )
    
    resume_history = get_resume_scores(
        st.session_state.current_user
    )
    interview_history = get_interview_scores(
        st.session_state.current_user
    )

    if resume_history:
        latest_score = resume_history[0][0]
        best_score = max(
            score[0]
            for score in resume_history
        )

        total_resumes = len(resume_history)

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Latest ATS Score",
                f"{latest_score}%"
            )

        with col2:
            st.metric(
                "Best ATS Score",
                f"{best_score}%"
            )

        with col3:
            st.metric(
                "Resume Analyses",
                total_resumes
            )

    if interview_history:

        latest_interview = interview_history[0][0]

        best_interview = max(
            score[0]
            for score in interview_history
        )

        avg_interview = round(
            sum(score[0] for score in interview_history)
            / len(interview_history),
            1
        )

        st.subheader("🎙️ Interview Statistics")

        c1, c2, c3 = st.columns(3)

        with c1:
            st.metric(
                "Latest Score",
                f"{latest_interview}/10"
            )

        with c2:
            st.metric(
                "Best Score",
                f"{best_interview}/10"
            )

        with c3:
            st.metric(
                "Average Score",
                f"{avg_interview}/10"
            )

    if st.session_state.analysis:
        col1, col2, col3, col4 = st.columns(4)
        with col1: metric_card("Readiness Score", f"{st.session_state.analysis.get('readiness_score', 0)}%")
        with col2: metric_card("Skills Count", len(st.session_state.profile['skills']))
        with col3: metric_card("Resume Score", st.session_state.get('resume_score', 'N/A'))
        with col4: metric_card("Interview Score", st.session_state.get('interview_score', 'N/A'))
        
        st.divider()
        
        c1, c2 = st.columns(2)
        with c1:
            st.subheader("Skill Distribution")
            if st.session_state.profile['skills']:
                df = pd.DataFrame({'Skill': st.session_state.profile['skills'], 'Level': [80]*len(st.session_state.profile['skills'])})
                fig = px.bar(df, x='Skill', y='Level', color_discrete_sequence=['#2563EB'])
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("Add skills in Skill Analyzer to see charts.")
        
        with c2:
            st.subheader("Recruiter Summary")
            st.info(st.session_state.analysis.get('summary', "No analysis available yet."))
            
        st.subheader("Placement Tips")
        tips = rag_engine.search("placement tips", top_n=3)
        st.write(tips)
    else:
        st.info("Welcome! Please go to **🔍 Skill Analyzer** to complete your profile and see your results.")

elif page == "🔍 Skill Analyzer":
    st.title("Skill Analyzer & Profile")
    
    with st.form("profile_form"):
        col1, col2 = st.columns(2)
        with col1:
            name = st.text_input("Name", value=st.session_state.profile['name'])
            degree = st.text_input("Degree", value=st.session_state.profile['degree'])
            dept = st.text_input("Department", value=st.session_state.profile['department'])
        with col2:
            year = st.selectbox("Current Year", ["1st Year", "2nd Year", "3rd Year", "4th Year"], index=["1st Year", "2nd Year", "3rd Year", "4th Year"].index(st.session_state.profile['current_year']))
            cgpa = st.number_input("CGPA", min_value=0.0, max_value=10.0, value=st.session_state.profile['cgpa'], step=0.1)
            target = st.text_input("Target Role", value=st.session_state.profile['target_role'])
        
        skills_text = st.text_area("Skills (comma separated)", value=", ".join(st.session_state.profile['skills']))
        
        submit = st.form_submit_button("Analyze Profile")
        
        if submit:
            st.session_state.profile = {
                'name': name, 'degree': degree, 'department': dept,
                'current_year': year, 'cgpa': cgpa, 
                'skills': [s.strip() for s in skills_text.split(',') if s.strip()],
                'target_role': target
            }
            with st.spinner("Analyzing profile..."):
                st.session_state.analysis = skill_analyzer.analyze(st.session_state.profile)

            save_activity(st.session_state.current_user, "Skill Analyzer")
            st.rerun()

    if st.session_state.analysis:
        st.success("Analysis Complete!")
        res = st.session_state.analysis
        
        c1, c2, c3 = st.columns(3)
        with c1:
            st.subheader("✅ Strengths")
            for s in res.get('strengths', []): st.write(f"- {s}")
        with c2:
            st.subheader("⚠️ Weaknesses")
            for w in res.get('weaknesses', []): st.write(f"- {w}")
        with c3:
            st.subheader("🎯 Skill Gaps")
            for g in res.get('skill_gaps', []): st.write(f"- {g}")
            
        st.divider()
        st.subheader("Why Should A Recruiter Hire You?")
        st.write(res.get('summary', ""))

elif page == "🎯 Placement Roadmap":
    st.title("Placement Roadmap")
    if not st.session_state.analysis:
        st.warning("Please analyze your profile first.")
    else:
        roadmap = roadmap_generator.generate(st.session_state.profile)
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown("### 🗓️ 30 Days")
            for task in roadmap.get('30_day', []):
                st.markdown(f'<div class="roadmap-card">{task}</div>', unsafe_allow_html=True)
        with col2:
            st.markdown("### 🗓️ 60 Days")
            for task in roadmap.get('60_day', []):
                st.markdown(f'<div class="roadmap-card">{task}</div>', unsafe_allow_html=True)
        with col3:
            st.markdown("### 🗓️ 90 Days")
            for task in roadmap.get('90_day', []):
                st.markdown(f'<div class="roadmap-card">{task}</div>', unsafe_allow_html=True)

        if st.button("Download Roadmap PDF"):
            path = generate_pdf_report({"30 Day Plan": roadmap.get('30_day', []), "60 Day Plan": roadmap.get('60_day', []), "90 Day Plan": roadmap.get('90_day', [])}, "roadmap.pdf")
            with open(path, "rb") as f:
                st.download_button("Click here to download", f, "roadmap.pdf")

elif page == "💡 Project Mentor":
    st.title("AI Project Mentor")
    if not st.session_state.profile['skills']:
        st.warning("Please add your skills in the Skill Analyzer first.")
    else:
        projects = project_mentor.recommend(st.session_state.profile['skills'], st.session_state.profile['target_role'])
        
        for p in projects:
            with st.expander(f"{p['title']} ({p['difficulty']})"):
                st.write(f"**Description:** {p['description']}")
                st.write(f"**Technologies:** {p['tech']}")
                st.write(f"**Resume Value:** {p['value']}")
                st.write(f"**Estimated Duration:** {p['duration']}")

elif page == "📄 Resume Analyzer":
    st.title("Resume Analyzer")

    uploaded_file = st.file_uploader(
        "Upload Resume",
        type=["pdf", "docx"]
    )

    resume_text = ""

    if uploaded_file is not None:

        if uploaded_file.name.endswith(".pdf"):
            pdf_reader = PdfReader(uploaded_file)

            for page_pdf in pdf_reader.pages:
                text = page_pdf.extract_text()

                if text:
                    resume_text += text + "\n"

        elif uploaded_file.name.endswith(".docx"):
            doc = Document(uploaded_file)

            for para in doc.paragraphs:
                resume_text += para.text + "\n"

        st.success("Resume uploaded successfully!")

        with st.expander("Preview Extracted Text"):
            st.text_area(
                "Resume Content",
                resume_text,
                height=200
            )

    manual_text = st.text_area(
        "Or paste your resume text here...",
        height=300
    )

    if manual_text.strip():
        resume_text = manual_text

    if st.button("Analyze Resume"):

        if resume_text:

            with st.spinner("Analyzing..."):

                res = resume_analyzer.analyze(
                    resume_text,
                    st.session_state.profile['target_role']
                )

                st.session_state.resume_score = f"{res['ats_score']}%"

                save_resume_score(
                    st.session_state.current_user,
                    res['ats_score']
                )

                st.subheader(f"ATS Score: {res['ats_score']}%")

                st.progress(res['ats_score'] / 100)

                c1, c2 = st.columns(2)

                with c1:
                    st.write("**Missing Keywords/Skills:**")

                    for s in res.get('missing_skills', []):
                        st.write(f"- {s}")

                with c2:
                    st.write("**Weak Sections:**")

                    for w in res.get('weak_sections', []):
                        st.write(f"- {w}")

                st.write("**Suggestions:**")

                for s in res.get('suggestions', []):
                    st.write(f"- {s}")

        else:
            st.error(
                "Please upload a resume or paste resume text."
            )
elif page == "🎙️ Interview Assistant":
    st.title("Interview Assistant")

    questions = interview_assistant.get_questions(
        st.session_state.profile['target_role']
    )

    q_type = st.selectbox(
        "Choose Question Type",
        ["HR", "Technical", "Behavioral"]
    )

    key_map = {
        "HR": "hr",
        "Technical": "tech",
        "Behavioral": "behavioral"
    }

    q_list = questions.get(key_map[q_type], [])

    if q_list:
        q = st.selectbox("Select Question", q_list)
        st.info(q)

        answer = st.text_area("Your Answer")

        if st.button("Submit Answer"):
            with st.spinner("Evaluating..."):
                eval_res = interview_assistant.evaluate_answer(q, answer)

                st.session_state.interview_score = f"{eval_res['score']}/10"

                st.subheader(f"Score: {eval_res['score']}/10")
                st.write(eval_res['feedback'])

    else:
        st.write("No questions found.")

elif page == "💬 Career Mentor Chat":
    st.title("Career Mentor Chat")
    
    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            
    if prompt := st.chat_input("Ask me anything about your career..."):
        st.session_state.chat_history.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
            
        with st.chat_message("assistant"):
            if ai_engine.is_online:
                full_history = "\n".join([f"{m['role']}: {m['content']}" for m in st.session_state.chat_history])
                response = ai_engine.get_completion(f"History:\n{full_history}\n\nUser: {prompt}", system_prompt="You are a wise career mentor.")
            else:
                response = """
            🚀 Career Mentor (Offline Mode)

            Here are some placement tips:

            • Practice DSA daily
            • Build 2-3 strong projects
            • Maintain a good CGPA
            • Prepare HR interview questions
            • Improve communication skills
            • Create an ATS-friendly resume
            • Learn SQL, Git and GitHub
            • Apply for internships regularly

            Note: AI Chat is currently offline because no OpenAI API key is configured.
            """
            
            st.markdown(response)
            st.session_state.chat_history.append({"role": "assistant", "content": response})

elif page == "📈 My Activity":

    st.title("📈 My Activity")

    activities = get_user_activity(
        st.session_state.current_user
    )

    if activities:

        for activity in activities:

            st.info(
                f"{activity[0]} | {activity[1]}"
            )

    else:

        st.warning(
            "No activity found."
        )

elif page == "👑 Admin Dashboard":

    st.title("👑 Admin Dashboard")

    st.success("Admin Access Granted")



# Footer
st.sidebar.divider()
st.sidebar.caption("© 2026 PlacementPilot AI")
