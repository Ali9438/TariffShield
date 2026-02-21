import streamlit as st
from openai import OpenAI
from fpdf import FPDF
from datetime import datetime

client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

# --- ADVANCED BRANDING & UI ---
st.set_page_config(page_title="Tariff Shield Pro", page_icon="🛡️", layout="wide")

st.markdown("""
    <style>
    .stApp { background-color: #f8f9fa; }
    /* Top Navigation Bar */
    .nav-bar {
        background-color: #ffffff;
        padding: 10px 30px;
        border-bottom: 1px solid #e2e8f0;
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 30px;
    }
    .stat-card {
        background-color: white;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #e2e8f0;
        text-align: center;
    }
    .report-card {
        background-color: white;
        padding: 35px;
        border-radius: 15px;
        box-shadow: 0 10px 15px -3px rgba(0,0,0,0.1);
        border: 1px solid #e2e8f0;
    }
    </style>
    """, unsafe_allow_html=True)

# 1. Fake "Navigation Bar"
st.markdown("""
    <div class="nav-bar">
        <span style="font-weight:bold; color:#1e293b; font-size:20px;">🛡️ TARIFF SHIELD PRO</span>
        <span style="color:#64748b;">Welcome, AA Home Projects | <a href="#">Sign Out</a></span>
    </div>
    """, unsafe_allow_html=True)

# 2. Dashboard Statistics (The "Missing" Info)
col_a, col_b, col_c = st.columns(3)
with col_a:
    st.markdown('<div class="stat-card"><small>CURRENT PLAN</small><br><b>Professional Tier</b></div>', unsafe_allow_html=True)
with col_b:
    st.markdown('<div class="stat-card"><small>AUDITS REMAINING</small><br><b>48 / 50</b></div>', unsafe_allow_html=True)
with col_c:
    st.markdown('<div class="stat-card"><small>RISK ALERTS</small><br><b style="color:red;">3 High Priority</b></div>', unsafe_allow_html=True)

st.write("##")

# 3. Main Search UI
st.title("Customs Compliance Portal")
st.markdown("##### Global Trade Risk Intelligence for 2026 Regulations")

# Center the search
c1, c2, c3 = st.columns([1, 2, 1])
with c2:
    hts_input = st.text_input("Enter HTS Code for Analysis", placeholder="8542.31")
    run_audit = st.button("Generate Certified Audit", use_container_width=True, type="primary")

# 4. Results Section
if run_audit:
    if hts_input:
        with st.spinner("Analyzing Federal Proclamations..."):
            response = client.chat.completions.create(
                model="gpt-4o",
                messages=[
                    {"role": "system", "content": "Analyze HTS codes professionally."},
                    {"role": "user", "content": f"Analyze HTS code {hts_input}."}
                ]
            )
            report = response.choices[0].message.content
            
            st.markdown('<div class="report-card">', unsafe_allow_html=True)
            st.subheader(f"Results for Code: {hts_input}")
            st.markdown(report)
            
            # PDF Download
            pdf = FPDF()
            pdf.add_page()
            pdf.set_font("Arial", 'B', 16)
            pdf.cell(200, 10, txt="AA HOME PROJECTS: CERTIFIED TARIFF AUDIT", ln=True, align='C')
            pdf.ln(10)
            pdf.set_font("Arial", size=11)
            clean_text = report.encode('latin-1', 'ignore').decode('latin-1')
            pdf.multi_cell(0, 8, txt=clean_text)
            
            pdf_bytes = pdf.output(dest='S')
            st.download_button(
                label="📥 Download Certified PDF Report", 
                data=pdf_bytes, 
                file_name=f"AA_Audit_{hts_input}.pdf", 
                mime="application/pdf"
            )
            st.markdown('</div>', unsafe_allow_html=True)