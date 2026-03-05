import streamlit as st
import numpy as np
import pandas as pd
import pickle
import os

# st.set_page_config(page_title="Live Prediction | LoanGuard AI", page_icon="🔮", layout="wide", initial_sidebar_state="expanded")
# MUST be first Streamlit command
st.set_page_config(
    page_title="Live Prediction",
    page_icon="🔮",
    layout="wide",
    initial_sidebar_state="expanded"   # Always open on first load
)

with st.sidebar:
    st.markdown("## 🏦 LoanGuard AI")
    st.markdown("Intelligent Risk Assessment")
    st.markdown("---")

    st.page_link("app.py", label="🏠 Home")
    st.page_link("pages/1_About_Project.py", label="📘 About Loan Risk")
    st.page_link("pages/3_Live_Prediction.py", label="🔮 Live Prediction")
    st.page_link("pages/4_Model_Performance.py", label="📈 Model Performance")


# Sidebar toggle state
# if "sidebar_open" not in st.session_state:
#     st.session_state.sidebar_open = True

# def toggle_sidebar():
#     st.session_state.sidebar_open = not st.session_state.sidebar_open


st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500;600&display=swap');
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp { background: #060C18; color: #E2E8F0; }
.block-container { padding: 1.5rem 2.5rem 3rem; }
#MainMenu, footer{ visibility: hidden; }
[data-testid="stSidebarNav"] { display: none !important; }
[data-testid="stSidebar"] { background: #080F1E !important; border-right: 1px solid rgba(99,179,237,0.1) !important; }
div[data-testid="stSidebar"] .stButton > button { background: transparent !important; border: none !important; border-radius: 10px !important; color: #94A3B8 !important; font-size: 14px !important; font-weight: 500 !important; padding: 10px 14px !important; width: 100% !important; text-align: left !important; box-shadow: none !important; transition: all 0.2s !important; margin-bottom: 2px !important; }
div[data-testid="stSidebar"] .stButton > button:hover { background: rgba(49,130,206,0.12) !important; color: #63B3ED !important; transform: none !important; }
.badge { display:inline-block; background:rgba(66,153,225,0.12); border:1px solid rgba(66,153,225,0.28); color:#63B3ED; padding:5px 16px; border-radius:100px; font-size:11px; font-weight:700; letter-spacing:1.8px; text-transform:uppercase; margin-bottom:14px; }
.page-title { font-family:'Syne',sans-serif; font-size:38px; font-weight:800; color:#FFF; margin:0 0 8px; }
.page-title span { background:linear-gradient(135deg,#90CDF4,#63B3ED,#3182CE); -webkit-background-clip:text; -webkit-text-fill-color:transparent; background-clip:text; }
.page-sub { font-size:15px; color:#64748B; margin:0 0 24px; font-weight:300; }
.hdivider { height:1px; background:linear-gradient(90deg,transparent,rgba(99,179,237,0.18),transparent); margin:24px 0; }
.glass { background:#0D1525; border:1px solid rgba(99,179,237,0.1); border-radius:16px; padding:24px; margin-bottom:16px; }
.form-section { font-family:'Syne',sans-serif; font-size:13px; font-weight:700; color:#63B3ED; text-transform:uppercase; letter-spacing:1px; margin:0 0 14px; padding-bottom:8px; border-bottom:1px solid rgba(99,179,237,0.1); }
/* Inputs */
.stNumberInput label, .stSlider label, .stSelectbox label, .stRadio label { color:#94A3B8 !important; font-size:13px !important; }
.stNumberInput input { background:#111827 !important; border:1px solid rgba(99,179,237,0.18) !important; border-radius:8px !important; color:#E2E8F0 !important; }
.stSelectbox > div > div { background:#111827 !important; border:1px solid rgba(99,179,237,0.18) !important; color:#E2E8F0 !important; }
/* Submit button */
div[data-testid="stForm"] .stButton > button { background:linear-gradient(135deg,#3182CE,#2B6CB0) !important; color:white !important; border:none !important; border-radius:12px !important; padding:14px 28px !important; font-weight:700 !important; font-size:16px !important; box-shadow:0 4px 20px rgba(49,130,206,0.4) !important; width:100% !important; }
/* Download button */
.stDownloadButton > button { background:transparent !important; border:1px solid rgba(99,179,237,0.3) !important; color:#63B3ED !important; border-radius:10px !important; font-weight:500 !important; }
/* Summary grid */
.sum-grid { display:grid; grid-template-columns:repeat(3,1fr); gap:10px; margin:14px 0; }
.sum-item { background:#111827; border:1px solid rgba(99,179,237,0.1); border-radius:10px; padding:12px 14px; }
.sum-key { font-size:11px; color:#64748B; text-transform:uppercase; letter-spacing:.4px; margin-bottom:3px; }
.sum-val { font-family:'Syne',sans-serif; font-size:15px; font-weight:700; color:#E2E8F0; }
</style>
""", unsafe_allow_html=True)

# --- IMPROVED SIDEBAR LOGIC ---
# if st.session_state.sidebar_open:
#     with st.sidebar:
#         # Using a columns layout inside sidebar for the close button
#         st.button("✕ Close Navigation", on_click=toggle_sidebar, use_container_width=True)
        
#         st.markdown('<div class="sidebar-logo">🏦 LoanGuard AI</div>', unsafe_allow_html=True)
#         st.markdown('<div class="sidebar-tagline">Intelligent Risk Assessment</div>', unsafe_allow_html=True)
#         st.markdown("---")

#         # Your Navigation Links
#         st.markdown("### 📍 Navigation")
#         st.info("🏠 Home")
#         st.write("📘 About Loan Risk")
#         st.write("🔮 Live Prediction")
#         st.write("📈 Model Performance")
        
#         st.markdown("---")
#         st.caption("v2.0 Production • ML Project")
# else:
#     st.markdown("""<div style="padding:28px 20px 16px;"><div style="font-family:Syne,sans-serif;font-size:22px;font-weight:800;color:#63B3ED;margin-bottom:2px;">🏦 LoanGuard AI</div><div style="font-size:12px;color:#334155;margin-bottom:22px;">Intelligent Loan Risk Assessment</div><div style="height:1px;background:linear-gradient(90deg,transparent,rgba(99,179,237,0.2),transparent);margin-bottom:18px;"></div><div style="font-size:10px;color:#475569;text-transform:uppercase;letter-spacing:1.5px;font-weight:700;margin-bottom:8px;">Navigation</div></div>""", unsafe_allow_html=True)
#     if st.button("🏠  Home", key="nav_home", use_container_width=True): st.switch_page("app.py")
#     if st.button("📘  About Loan Risk", key="nav_about", use_container_width=True): st.switch_page("pages/1_About_Project.py")
#     if st.button("📊  Dataset Analysis", key="nav_data", use_container_width=True): st.switch_page("pages/2_Project_Assessment.py")
#     if st.button("🔮  Live Prediction", key="nav_pred", use_container_width=True): st.switch_page("pages/3_Live_Prediction.py")
#     if st.button("📈  Model Performance", key="nav_perf", use_container_width=True): st.switch_page("pages/4_Model_Performance.py")
#     st.markdown("""<div style="padding:16px 20px 20px;"><div style="height:1px;background:linear-gradient(90deg,transparent,rgba(99,179,237,0.15),transparent);margin-bottom:16px;"></div><div style="background:rgba(49,130,206,0.08);border:1px solid rgba(66,153,225,0.15);border-radius:10px;padding:14px;"><div style="font-size:11px;color:#63B3ED;font-weight:700;margin-bottom:8px;">⚡ Risk Thresholds</div><div style="font-size:12px;color:#64748B;line-height:1.9;">🟢 &lt;40% → Approved<br>🟡 40–60% → Review<br>🔴 &gt;60% → Rejected</div></div></div>""", unsafe_allow_html=True)

# Load model
MODEL_PATH = "Loan_Default_model.pkl"
if not os.path.exists(MODEL_PATH):
    st.markdown("""<div style="background:#0D1525;border:1px solid rgba(252,129,129,0.25);border-radius:14px;padding:32px;text-align:center;"><div style="font-size:36px;margin-bottom:10px;">⚠️</div><div style="font-family:Syne,sans-serif;font-size:20px;font-weight:700;color:#FC8181;margin-bottom:8px;">Model Not Found</div><div style="color:#64748B;font-size:14px;">Place <code style="background:#111827;padding:2px 8px;border-radius:4px;color:#63B3ED;">Loan_Default_model.pkl</code> in the same folder.</div></div>""", unsafe_allow_html=True)
    st.stop()

try:
    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)
except Exception as e:
    st.error(f"Error loading model: {e}"); st.stop()

# Page Header
st.markdown('<div class="badge">🔮 AI Engine</div>', unsafe_allow_html=True)
st.markdown('<h1 class="page-title">Live <span>Prediction</span></h1>', unsafe_allow_html=True)
st.markdown('<p class="page-sub">Fill in applicant details and get an instant AI-powered loan default risk assessment.</p>', unsafe_allow_html=True)
st.markdown('<div class="hdivider"></div>', unsafe_allow_html=True)

# Form
with st.form("loan_form"):
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown('<p class="form-section">💰 Financial Details</p>', unsafe_allow_html=True)
        age = st.number_input("Age", min_value=18, max_value=100, value=35)
        income = st.number_input("Annual Income ($)", min_value=0, value=65000, step=1000)
        loan_amount = st.number_input("Loan Amount ($)", min_value=0, value=150000, step=5000)
        credit_score = st.slider("Credit Score", 300, 850, 680)
        months_employed = st.number_input("Months Employed", min_value=0, value=36)

    with col2:
        st.markdown('<p class="form-section">📋 Loan Parameters</p>', unsafe_allow_html=True)
        num_credit_lines = st.number_input("Credit Lines", min_value=0, value=3)
        interest_rate = st.slider("Interest Rate (%)", 0.0, 50.0, 8.5, step=0.1)
        loan_term = st.selectbox("Loan Term (Months)", [12, 24, 36, 48, 60], index=2)
        dti_ratio = st.slider("DTI Ratio", 0.0, 1.0, 0.30, step=0.01)
        loan_purpose = st.selectbox("Loan Purpose", ["Business", "Education", "Home", "Other"])

    with col3:
        st.markdown('<p class="form-section">👤 Personal Profile</p>', unsafe_allow_html=True)
        education = st.selectbox("Education Level", ["High School", "Master's", "PhD"])
        employment = st.selectbox("Employment Type", ["Part-time", "Self-employed", "Unemployed"])
        marital = st.selectbox("Marital Status", ["Married", "Single"])
        has_mortgage = st.radio("Has Mortgage?", ["Yes", "No"], horizontal=True)
        has_dependents = st.radio("Has Dependents?", ["Yes", "No"], horizontal=True)
        has_cosigner = st.radio("Has Co-Signer?", ["Yes", "No"], horizontal=True)

    st.markdown("<br>", unsafe_allow_html=True)
    submitted = st.form_submit_button("🔍  Analyze Loan Risk Now")

if submitted:
    if income <= 0 or loan_amount <= 0:
        st.markdown('<div style="background:rgba(236,201,75,0.1);border:1px solid rgba(236,201,75,0.3);border-radius:10px;padding:14px;color:#ECC94B;font-size:14px;">⚠️ Income and Loan Amount must be greater than 0.</div>', unsafe_allow_html=True)
        st.stop()

    # Encode
    input_data = np.array([[
        age, income, loan_amount, credit_score, months_employed,
        num_credit_lines, interest_rate, loan_term, dti_ratio,
        1 if education=="High School" else 0, 1 if education=="Master's" else 0, 1 if education=="PhD" else 0,
        1 if employment=="Part-time" else 0, 1 if employment=="Self-employed" else 0, 1 if employment=="Unemployed" else 0,
        1 if marital=="Married" else 0, 1 if marital=="Single" else 0,
        1 if has_mortgage=="Yes" else 0, 1 if has_dependents=="Yes" else 0,
        1 if loan_purpose=="Business" else 0, 1 if loan_purpose=="Education" else 0,
        1 if loan_purpose=="Home" else 0, 1 if loan_purpose=="Other" else 0,
        1 if has_cosigner=="Yes" else 0
    ]])

    try:
        prediction = model.predict(input_data)[0]
        probability = model.predict_proba(input_data)[0][1] if hasattr(model, "predict_proba") else 0.5
    except Exception as e:
        st.error(f"Prediction Error: {e}"); st.stop()

    pct = int(probability * 100)
    st.markdown('<div class="hdivider"></div>', unsafe_allow_html=True)
    st.markdown('<h2 style="font-family:Syne,sans-serif;color:#E2E8F0;font-size:22px;font-weight:700;margin:0 0 18px;">📊 Risk Assessment Results</h2>', unsafe_allow_html=True)

    r1, r2, r3 = st.columns([1.6, 1, 1])

    with r1:
        if pct > 60:
            st.markdown(f"""<div style="background:linear-gradient(135deg,rgba(252,129,129,0.14),rgba(229,62,62,0.08));border:1px solid rgba(252,129,129,0.32);border-radius:16px;padding:28px;text-align:center;">
                <div style="font-size:46px;margin-bottom:10px;">🚫</div>
                <div style="font-family:Syne,sans-serif;font-size:22px;font-weight:800;color:#FC8181;margin-bottom:6px;">Loan Rejected</div>
                <div style="font-size:13px;color:#94A3B8;">High default risk detected. Does not meet minimum thresholds.</div>
            </div>""", unsafe_allow_html=True)
        elif pct > 40:
            st.markdown(f"""<div style="background:linear-gradient(135deg,rgba(236,201,75,0.14),rgba(214,158,46,0.08));border:1px solid rgba(236,201,75,0.32);border-radius:16px;padding:28px;text-align:center;">
                <div style="font-size:46px;margin-bottom:10px;">⚠️</div>
                <div style="font-family:Syne,sans-serif;font-size:22px;font-weight:800;color:#ECC94B;margin-bottom:6px;">Manual Review</div>
                <div style="font-size:13px;color:#94A3B8;">Borderline case. Human underwriter review recommended.</div>
            </div>""", unsafe_allow_html=True)
        else:
            st.markdown(f"""<div style="background:linear-gradient(135deg,rgba(72,187,120,0.14),rgba(56,161,105,0.08));border:1px solid rgba(72,187,120,0.32);border-radius:16px;padding:28px;text-align:center;">
                <div style="font-size:46px;margin-bottom:10px;">✅</div>
                <div style="font-family:Syne,sans-serif;font-size:22px;font-weight:800;color:#48BB78;margin-bottom:6px;">Loan Approved</div>
                <div style="font-size:13px;color:#94A3B8;">Low default risk. Applicant meets risk criteria for approval.</div>
            </div>""", unsafe_allow_html=True)

    with r2:
        color = "#48BB78" if pct < 40 else ("#ECC94B" if pct < 60 else "#FC8181")
        st.markdown(f"""<div style="background:#0D1525;border:1px solid rgba(99,179,237,0.1);border-radius:16px;padding:28px;text-align:center;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;">
            <div style="font-size:12px;color:#64748B;text-transform:uppercase;letter-spacing:.5px;margin-bottom:8px;">Default Probability</div>
            <div style="font-family:Syne,sans-serif;font-size:56px;font-weight:800;color:{color};line-height:1;">{pct}%</div>
            <div style="font-size:12px;color:#475569;margin-top:6px;">Confidence Score</div>
        </div>""", unsafe_allow_html=True)

    with r3:
        dti_sig = "🔴 High" if dti_ratio > 0.6 else ("🟡 Medium" if dti_ratio > 0.4 else "🟢 Good")
        cs_sig = "🟢 Good" if credit_score >= 700 else ("🟡 Fair" if credit_score >= 600 else "🔴 Poor")
        lr_ratio = loan_amount / income if income > 0 else 0
        lr_sig = "🔴 High" if lr_ratio > 4 else ("🟡 Medium" if lr_ratio > 2 else "🟢 Good")
        cos_sig = "🟢 Present" if has_cosigner == "Yes" else "🔴 Absent"
        st.markdown(f"""<div style="background:#0D1525;border:1px solid rgba(99,179,237,0.1);border-radius:16px;padding:22px;height:100%;">
            <div style="font-family:Syne,sans-serif;font-size:14px;font-weight:700;color:#E2E8F0;margin-bottom:14px;">Risk Signals</div>
            <div style="display:flex;justify-content:space-between;padding:9px 0;border-bottom:1px solid rgba(99,179,237,0.07);font-size:13px;"><span style="color:#64748B;">DTI Ratio</span><span>{dti_sig}</span></div>
            <div style="display:flex;justify-content:space-between;padding:9px 0;border-bottom:1px solid rgba(99,179,237,0.07);font-size:13px;"><span style="color:#64748B;">Credit Score</span><span>{cs_sig}</span></div>
            <div style="display:flex;justify-content:space-between;padding:9px 0;border-bottom:1px solid rgba(99,179,237,0.07);font-size:13px;"><span style="color:#64748B;">Loan/Income</span><span>{lr_sig}</span></div>
            <div style="display:flex;justify-content:space-between;padding:9px 0;font-size:13px;"><span style="color:#64748B;">Co-Signer</span><span>{cos_sig}</span></div>
        </div>""", unsafe_allow_html=True)

    # Risk bar
    bar_color = f"linear-gradient(90deg, #48BB78 0%, #ECC94B 40%, #FC8181 70%, #E53E3E 100%)"
    st.markdown(f"""
    <div style="background:#0D1525;border:1px solid rgba(99,179,237,0.1);border-radius:14px;padding:20px;margin-top:14px;">
        <div style="display:flex;justify-content:space-between;margin-bottom:10px;">
            <span style="font-size:13px;color:#64748B;">Risk Level Gauge</span>
            <span style="font-size:13px;font-weight:700;color:#E2E8F0;">{pct}% Default Probability</span>
        </div>
        <div style="background:#111827;border-radius:6px;height:14px;overflow:hidden;position:relative;">
            <div style="height:100%;background:{bar_color};border-radius:6px;opacity:0.3;position:absolute;width:100%;"></div>
            <div style="height:100%;width:{pct}%;background:{bar_color};border-radius:6px;position:relative;"></div>
        </div>
        <div style="display:flex;justify-content:space-between;margin-top:6px;font-size:11px;color:#334155;">
            <span>0%</span><span style="color:#48BB78;">▲ Approve</span><span style="color:#ECC94B;">▲ Review</span><span style="color:#FC8181;">▲ Reject</span><span>100%</span>
        </div>
        <div style="display:flex;margin-top:4px;font-size:10px;color:#1E293B;">
            <span style="flex:1;">Safe Zone</span>
            <span style="margin-left:37%;">40%</span>
            <span style="margin-left:13%;">60%</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Summary
    st.markdown(f"""
    <div style="margin-top:18px;">
        <h3 style="font-family:Syne,sans-serif;color:#E2E8F0;font-size:17px;margin:0 0 12px;">📄 Application Summary</h3>
        <div class="sum-grid">
            <div class="sum-item"><div class="sum-key">Age</div><div class="sum-val">{age} years</div></div>
            <div class="sum-item"><div class="sum-key">Annual Income</div><div class="sum-val">${income:,}</div></div>
            <div class="sum-item"><div class="sum-key">Loan Amount</div><div class="sum-val">${loan_amount:,}</div></div>
            <div class="sum-item"><div class="sum-key">Credit Score</div><div class="sum-val">{credit_score}</div></div>
            <div class="sum-item"><div class="sum-key">Interest Rate</div><div class="sum-val">{interest_rate}%</div></div>
            <div class="sum-item"><div class="sum-key">Loan Term</div><div class="sum-val">{loan_term} months</div></div>
            <div class="sum-item"><div class="sum-key">DTI Ratio</div><div class="sum-val">{dti_ratio:.2f}</div></div>
            <div class="sum-item"><div class="sum-key">Employment</div><div class="sum-val">{employment}</div></div>
            <div class="sum-item"><div class="sum-key">Purpose</div><div class="sum-val">{loan_purpose}</div></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    result_df = pd.DataFrame({
        "Age":[age], "Income":[income], "Loan Amount":[loan_amount], "Credit Score":[credit_score],
        "Interest Rate":[interest_rate], "Loan Term":[loan_term], "DTI Ratio":[dti_ratio],
        "Prediction":["Default" if prediction==1 else "No Default"],
        "Default Probability (%)":[f"{pct}%"],
        "Decision":["Rejected" if pct > 60 else ("Review" if pct > 40 else "Approved")]
    })
    st.download_button("📥 Download Full Report (CSV)", result_df.to_csv(index=False),
                       "loanguard_report.csv", mime="text/csv")

