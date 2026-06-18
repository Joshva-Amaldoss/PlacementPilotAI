import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import streamlit as st

def generate_pdf_report(data, filename="report.pdf"):
    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter
    
    c.setFont("Helvetica-Bold", 20)
    c.drawString(50, height - 50, "PlacementPilot AI - Report")
    
    c.setFont("Helvetica", 12)
    y = height - 100
    
    for key, value in data.items():
        if isinstance(value, list):
            c.drawString(50, y, f"{key}:")
            y -= 20
            for item in value:
                c.drawString(70, y, f"- {item}")
                y -= 15
        else:
            c.drawString(50, y, f"{key}: {value}")
            y -= 25
        
        if y < 50:
            c.showPage()
            y = height - 50
            
    c.save()
    return filename

def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

# CSS for a premium look
CUSTOM_CSS = """
<style>

/* Main App */
.stApp {
    background: linear-gradient(135deg, #F8FAFC, #EEF4FF);
    color: #0F172A;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid #E2E8F0;
}

/* Headers */
h1 {
    color: #2563EB !important;
    font-weight: 800 !important;
}

h2, h3, h4, h5, h6 {
    color: white !important;
}

/* Metric Cards */
.metric-card {

    background: linear-gradient(
        135deg,
        #2563EB,
        #7C3AED
    );

    padding: 25px;

    border-radius: 20px;

    border: none;

    box-shadow:
        0 10px 30px rgba(0,0,0,0.25);

    margin-bottom: 20px;

    transition: all 0.3s ease;
}

.metric-card:hover {

    transform: translateY(-6px);

    box-shadow:
        0 15px 40px rgba(124,58,237,0.4);
}

.metric-value {

    font-size: 36px;

    font-weight: bold;

    color: white;
}

.metric-label {

    font-size: 14px;

    color: rgba(255,255,255,0.85);

    text-transform: uppercase;

    letter-spacing: 1px;
}

/* Roadmap Cards */
.roadmap-card {
    background: white;
    padding: 18px;
    border-radius: 14px;
    border-left: 6px solid #2563EB;
    box-shadow: 0 6px 18px rgba(0,0,0,0.08);
    margin-bottom: 15px;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, #2563EB, #3B82F6);
    color: white !important;
    border: none;
    border-radius: 10px;
    padding: 10px 20px;
    font-weight: 600;
}

.stButton > button:hover {
    transform: scale(1.03);
}

/* Text Inputs */
.stTextInput input {
    background-color: white !important;
    color: black !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 10px !important;
}

/* Text Areas */
.stTextArea textarea {
    background-color: white !important;
    color: black !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 10px !important;
}

/* Number Inputs */
.stNumberInput input {
    background-color: white !important;
    color: black !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 10px !important;
}

/* Select Boxes */
.stSelectbox div[data-baseweb="select"] {
    background-color: white !important;
    color: black !important;
}

/* Chat Cards */
.chat-card {
    background: white;
    padding: 15px;
    border-radius: 14px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 4px 12px rgba(0,0,0,0.08);
    margin-bottom: 10px;
}

/* Success Box */
.success-box {
    background: #ECFDF5;
    border-left: 5px solid #10B981;
    padding: 15px;
    border-radius: 10px;
}

/* Warning Box */
.warning-box {
    background: #FEF3C7;
    border-left: 5px solid #F59E0B;
    padding: 15px;
    border-radius: 10px;
}

</style>
"""
