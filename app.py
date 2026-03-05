
# import streamlit as st

# # MUST be first Streamlit command
# st.set_page_config(
#     page_title="LoanGuard AI",
#     page_icon="🏦",
#     layout="wide",
#     initial_sidebar_state="expanded"   # Always open on first load
# )

# with st.sidebar:
#     st.markdown("## 🏦 LoanGuard AI")
#     st.markdown("Intelligent Risk Assessment")
#     st.markdown("---")

#     st.page_link("app.py", label="🏠 Home")
#     st.page_link("pages/1_About_Project.py", label="📘 About Loan Risk")
#     st.page_link("pages/3_Live_Prediction.py", label="🔮 Live Prediction")
#     st.page_link("pages/4_Model_Performance.py", label="📈 Model Performance")


# # # Sidebar toggle state
# # if "sidebar_open" not in st.session_state:
# #     st.session_state.sidebar_open = True

# # def toggle_sidebar():
# #     st.session_state.sidebar_open = not st.session_state.sidebar_open



# st.markdown("""
# <style>
# @import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:ital,wght@0,300;0,400;0,500;1,300&display=swap');

# html, body, [class*="css"] {
#     font-family: 'DM Sans', sans-serif;
# }

# /* Dark background */
# .stApp {
#     background: #070B14;
#     color: #E2E8F0;
# }




# #MainMenu, footer {visibility: hidden;}
# [data-testid="stHeader"] {background: transparent;}

# /* Hide default multipage navigation */
# [data-testid="stSidebarNav"] {
#     display: none;
# }

# /* Hero Section */
# .hero-section {
#     background: linear-gradient(135deg, #0D1525 0%, #0A1628 50%, #061020 100%);
#     border: 1px solid rgba(99,179,237,0.2);
#     border-radius: 24px;
#     padding: 60px 50px;
#     margin-bottom: 30px;
#     position: relative;
#     overflow: hidden;
# }

# .hero-section::before {
#     content: '';
#     position: absolute;
#     top: -50%;
#     right: -10%;
#     width: 500px;
#     height: 500px;
#     background: radial-gradient(circle, rgba(66,153,225,0.08) 0%, transparent 60%);
#     border-radius: 50%;
# }

# .hero-section::after {
#     content: '';
#     position: absolute;
#     bottom: -30%;
#     left: 20%;
#     width: 300px;
#     height: 300px;
#     background: radial-gradient(circle, rgba(49,130,206,0.06) 0%, transparent 60%);
#     border-radius: 50%;
# }

# .hero-badge {
#     display: inline-block;
#     background: rgba(66,153,225,0.15);
#     border: 1px solid rgba(66,153,225,0.3);
#     color: #63B3ED;
#     padding: 6px 16px;
#     border-radius: 100px;
#     font-size: 12px;
#     font-weight: 600;
#     letter-spacing: 1.5px;
#     text-transform: uppercase;
#     margin-bottom: 20px;
# }

# .hero-title {
#     font-family: 'Syne', sans-serif;
#     font-size: 56px;
#     font-weight: 800;
#     line-height: 1.1;
#     color: #FFFFFF;
#     margin: 0 0 16px 0;
# }

# .hero-title span {
#     background: linear-gradient(135deg, #63B3ED, #4299E1, #3182CE);
#     -webkit-background-clip: text;
#     -webkit-text-fill-color: transparent;
#     background-clip: text;
# }

# .hero-subtitle {
#     font-size: 17px;
#     color: #94A3B8;
#     line-height: 1.7;
#     max-width: 560px;
#     margin: 0 0 36px 0;
#     font-weight: 300;
# }

# .hero-cta {
#     display: inline-block;
#     background: linear-gradient(135deg, #3182CE, #2B6CB0);
#     color: white !important;
#     padding: 14px 32px;
#     border-radius: 12px;
#     font-weight: 600;
#     font-size: 15px;
#     text-decoration: none;
#     border: none;
#     cursor: pointer;
#     transition: all 0.3s;
#     box-shadow: 0 4px 20px rgba(49,130,206,0.35);
# }

# /* Stat Cards */
# .stat-row {
#     display: grid;
#     grid-template-columns: repeat(4, 1fr);
#     gap: 16px;
#     margin-bottom: 30px;
# }

# .stat-card {
#     background: #0D1525;
#     border: 1px solid rgba(99,179,237,0.12);
#     border-radius: 16px;
#     padding: 24px 20px;
#     position: relative;
#     overflow: hidden;
#     transition: border-color 0.3s;
# }

# .stat-card:hover {
#     border-color: rgba(99,179,237,0.3);
# }

# .stat-card::before {
#     content: '';
#     position: absolute;
#     top: 0;
#     left: 0;
#     right: 0;
#     height: 2px;
#     background: linear-gradient(90deg, #3182CE, #63B3ED);
#     opacity: 0.5;
# }

# .stat-icon {
#     font-size: 24px;
#     margin-bottom: 12px;
# }

# .stat-value {
#     font-family: 'Syne', sans-serif;
#     font-size: 32px;
#     font-weight: 800;
#     color: #FFFFFF;
#     margin: 0 0 4px 0;
# }

# .stat-label {
#     font-size: 13px;
#     color: #64748B;
#     font-weight: 500;
#     text-transform: uppercase;
#     letter-spacing: 0.5px;
# }

# /* Feature Cards */
# .features-grid {
#     display: grid;
#     grid-template-columns: repeat(3, 1fr);
#     gap: 16px;
#     margin-bottom: 30px;
# }

# .feature-card {
#     background: #0D1525;
#     border: 1px solid rgba(99,179,237,0.1);
#     border-radius: 16px;
#     padding: 28px 24px;
#     transition: all 0.3s;
# }

# .feature-card:hover {
#     border-color: rgba(99,179,237,0.25);
#     transform: translateY(-2px);
#     box-shadow: 0 8px 30px rgba(49,130,206,0.1);
# }

# .feature-icon {
#     width: 48px;
#     height: 48px;
#     background: rgba(49,130,206,0.15);
#     border-radius: 12px;
#     display: flex;
#     align-items: center;
#     justify-content: center;
#     font-size: 22px;
#     margin-bottom: 16px;
# }

# .feature-title {
#     font-family: 'Syne', sans-serif;
#     font-size: 17px;
#     font-weight: 700;
#     color: #E2E8F0;
#     margin: 0 0 8px 0;
# }

# .feature-desc {
#     font-size: 14px;
#     color: #64748B;
#     line-height: 1.6;
#     margin: 0;
# }

# /* Risk Tiers */
# .risk-tiers {
#     background: #0D1525;
#     border: 1px solid rgba(99,179,237,0.1);
#     border-radius: 16px;
#     padding: 32px;
#     margin-bottom: 30px;
# }

# .risk-tier {
#     display: flex;
#     align-items: center;
#     gap: 16px;
#     padding: 16px 0;
#     border-bottom: 1px solid rgba(99,179,237,0.08);
# }

# .risk-tier:last-child {
#     border-bottom: none;
# }

# .risk-dot {
#     width: 12px;
#     height: 12px;
#     border-radius: 50%;
#     flex-shrink: 0;
# }

# .risk-tier-title {
#     font-weight: 600;
#     font-size: 15px;
#     color: #E2E8F0;
#     min-width: 100px;
# }

# .risk-tier-desc {
#     font-size: 13px;
#     color: #64748B;
# }

# .risk-badge {
#     margin-left: auto;
#     padding: 4px 12px;
#     border-radius: 100px;
#     font-size: 12px;
#     font-weight: 600;
# }

# /* Section Titles */
# .section-title {
#     font-family: 'Syne', sans-serif;
#     font-size: 24px;
#     font-weight: 700;
#     color: #E2E8F0;
#     margin: 0 0 6px 0;
# }

# .section-sub {
#     font-size: 14px;
#     color: #64748B;
#     margin: 0 0 20px 0;
# }

# /* Sidebar styles */
# .sidebar-logo {
#     font-family: 'Syne', sans-serif;
#     font-size: 20px;
#     font-weight: 800;
#     color: #63B3ED !important;
#     margin-bottom: 4px;
# }

# .sidebar-tagline {
#     font-size: 12px;
#     color: #475569 !important;
#     margin-bottom: 24px;
# }

# .nav-item {
#     display: flex;
#     align-items: center;
#     gap: 10px;
#     padding: 10px 14px;
#     border-radius: 10px;
#     margin-bottom: 4px;
#     font-size: 14px;
#     font-weight: 500;
#     color: #94A3B8;
#     cursor: pointer;
#     transition: all 0.2s;
# }

# .nav-item:hover {
#     background: rgba(99,179,237,0.1);
#     color: #63B3ED;
# }

# .nav-item.active {
#     background: rgba(49,130,206,0.15);
#     color: #63B3ED;
#     border-left: 3px solid #3182CE;
# }

# /* Divider */
# .custom-divider {
#     height: 1px;
#     background: linear-gradient(90deg, transparent, rgba(99,179,237,0.2), transparent);
#     margin: 24px 0;
# }

# /* Stagger animation */
# @keyframes fadeInUp {
#     from { opacity: 0; transform: translateY(20px); }
#     to { opacity: 1; transform: translateY(0); }
# }

# .hero-section { animation: fadeInUp 0.6s ease forwards; }
# .stat-row { animation: fadeInUp 0.6s ease 0.1s both; }
# .features-grid { animation: fadeInUp 0.6s ease 0.2s both; }
# </style>
# """, unsafe_allow_html=True)


# # --- IMPROVED SIDEBAR LOGIC ---
# # if st.session_state.sidebar_open:
# #     with st.sidebar:
# #         # Using a columns layout inside sidebar for the close button
# #         st.button("✕ Close Navigation", on_click=toggle_sidebar, use_container_width=True)
        
# #         st.markdown('<div class="sidebar-logo">🏦 LoanGuard AI</div>', unsafe_allow_html=True)
# #         st.markdown('<div class="sidebar-tagline">Intelligent Risk Assessment</div>', unsafe_allow_html=True)
# #         st.markdown("---")

# #         # Your Navigation Links
        
# #         st.info("🏠 Home")
# #         st.write("📘 About Loan Risk")
# #         st.write("🔮 Live Prediction")
# #         st.write("📈 Model Performance")
        
        
# # else:
# #     # This button appears on the MAIN page when sidebar is closed
# #     st.button("☰ Open Sidebar", on_click=toggle_sidebar)
# #     st.markdown('<div class="sidebar-logo">🏦 LoanGuard AI</div>', unsafe_allow_html=True)
# #     st.markdown('<div class="sidebar-tagline">Intelligent Loan Risk Assessment</div>', unsafe_allow_html=True)
# #     st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)
    
# #     st.markdown("""
# #     <div style="font-size:11px; color:#475569; text-transform:uppercase; letter-spacing:1px; margin-bottom:10px; font-weight:600;">Navigation</div>
# #     """, unsafe_allow_html=True)
    
# #     pages = [
# #         ("🏠", "Home", True),
# #         ("📘", "About Loan Risk", False),
# #         ("🔮", "Live Prediction", False),
# #         ("📈", "Model Performance", False),
# #     ]
# #     for icon, name, active in pages:
# #         cls = "nav-item active" if active else "nav-item"
# #         st.markdown(f'<div class="{cls}">{icon} &nbsp; {name}</div>', unsafe_allow_html=True)
    
# #     st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)
# #     st.markdown("""
# #     <div style="font-size:12px; color:#475569; line-height:1.6;">
# #     Final Year ML Project<br>
# #     <span style="color:#3182CE;">v2.0 Production</span>
# #     </div>
# #     """, unsafe_allow_html=True)



# # Hero Section
# st.markdown("""
# <div class="hero-section">
#     <div class="hero-badge">🤖 AI-Powered Risk Engine</div>
#     <h1 class="hero-title">Loan Default<br><span>Prediction System</span></h1>
#     <p class="hero-subtitle">
#         Advanced machine learning system that analyzes 24+ financial signals 
#         to predict loan default risk with high precision — helping financial 
#         institutions make smarter, faster decisions.
#     </p>
#     <div style="display:flex; gap:12px; flex-wrap:wrap;">
#         <div style="background:rgba(49,130,206,0.15); border:1px solid rgba(66,153,225,0.3); border-radius:100px; padding:8px 18px; font-size:13px; color:#63B3ED; font-weight:500;">✦ 89% Accuracy</div>
#         <div style="background:rgba(49,130,206,0.15); border:1px solid rgba(66,153,225,0.3); border-radius:100px; padding:8px 18px; font-size:13px; color:#63B3ED; font-weight:500;">✦ Real-time Prediction</div>
#         <div style="background:rgba(49,130,206,0.15); border:1px solid rgba(66,153,225,0.3); border-radius:100px; padding:8px 18px; font-size:13px; color:#63B3ED; font-weight:500;">✦ 24 Features</div>
#     </div>
# </div>
# """, unsafe_allow_html=True)

# # Stats Row
# st.markdown("""
# <div class="stat-row">
#     <div class="stat-card">
#         <div class="stat-icon">🎯</div>
#         <div class="stat-value">89%</div>
#         <div class="stat-label">Model Accuracy</div>
#     </div>
#     <div class="stat-card">
#         <div class="stat-icon">⚡</div>
#         <div class="stat-value">24</div>
#         <div class="stat-label">Features Analyzed</div>
#     </div>
#     <div class="stat-card">
#         <div class="stat-icon">📊</div>
#         <div class="stat-value">255K+</div>
#         <div class="stat-label">Training Records</div>
#     </div>
#     <div class="stat-card">
#         <div class="stat-icon">🏆</div>
#         <div class="stat-value">RF</div>
#         <div class="stat-label">Random Forest Model</div>
#     </div>
# </div>
# """, unsafe_allow_html=True)

# # Features
# st.markdown('<p class="section-title">System Capabilities</p><p class="section-sub">What makes LoanGuard AI powerful</p>', unsafe_allow_html=True)

# st.markdown("""
# <div class="features-grid">
#     <div class="feature-card">
#         <div class="feature-icon">🧠</div>
#         <p class="feature-title">Smart Risk Scoring</p>
#         <p class="feature-desc">Analyzes 24 engineered features including income, credit score, DTI ratio, employment history and more to generate precise risk scores.</p>
#     </div>
#     <div class="feature-card">
#         <div class="feature-icon">⚡</div>
#         <p class="feature-title">Instant Predictions</p>
#         <p class="feature-desc">Get real-time loan default probability with confidence intervals and actionable approval/rejection recommendations.</p>
#     </div>
#     <div class="feature-card">
#         <div class="feature-icon">📈</div>
#         <p class="feature-title">Feature Importance</p>
#         <p class="feature-desc">Understand which factors drive risk with visual feature importance charts, making model decisions transparent and explainable.</p>
#     </div>
#     <div class="feature-card">
#         <div class="feature-icon">🔍</div>
#         <p class="feature-title">Dataset Insights</p>
#         <p class="feature-desc">Deep dive into the training data with interactive charts covering income distributions, default rates, and demographic patterns.</p>
#     </div>
#     <div class="feature-card">
#         <div class="feature-icon">📋</div>
#         <p class="feature-title">Detailed Reports</p>
#         <p class="feature-desc">Download comprehensive prediction reports in CSV format for record-keeping, audit trails, and further analysis.</p>
#     </div>
#     <div class="feature-card">
#         <div class="feature-icon">🛡️</div>
#         <p class="feature-title">3-Tier Risk System</p>
#         <p class="feature-desc">Automated loan decisions: Approved, Manual Review Required, or Rejected — based on probability thresholds.</p>
#     </div>
# </div>
# """, unsafe_allow_html=True)

# # Risk Tiers
# st.markdown('<p class="section-title">Risk Assessment Tiers</p><p class="section-sub">How LoanGuard AI classifies loan applications</p>', unsafe_allow_html=True)

# st.markdown("""
# <div class="risk-tiers">
#     <div class="risk-tier">
#         <div class="risk-dot" style="background:#48BB78;"></div>
#         <div class="risk-tier-title">Low Risk</div>
#         <div class="risk-tier-desc">Probability &lt; 40% — Strong credit profile, stable income, low DTI ratio. Fast-track approval recommended.</div>
#         <div class="risk-badge" style="background:rgba(72,187,120,0.15); color:#48BB78; border:1px solid rgba(72,187,120,0.3);">✔ Approved</div>
#     </div>
#     <div class="risk-tier">
#         <div class="risk-dot" style="background:#ECC94B;"></div>
#         <div class="risk-tier-title">Medium Risk</div>
#         <div class="risk-tier-desc">Probability 40–60% — Borderline profile. Manual underwriter review recommended before decision.</div>
#         <div class="risk-badge" style="background:rgba(236,201,75,0.15); color:#ECC94B; border:1px solid rgba(236,201,75,0.3);">⚠ Review</div>
#     </div>
#     <div class="risk-tier">
#         <div class="risk-dot" style="background:#FC8181;"></div>
#         <div class="risk-tier-title">High Risk</div>
#         <div class="risk-tier-desc">Probability &gt; 60% — Poor credit signals, high DTI, unstable employment. Rejection recommended.</div>
#         <div class="risk-badge" style="background:rgba(252,129,129,0.15); color:#FC8181; border:1px solid rgba(252,129,129,0.3);">✗ Rejected</div>
#     </div>
# </div>
# """, unsafe_allow_html=True)

# # Footer
# st.markdown("""
# <div style="text-align:center; padding:20px; color:#334155; font-size:13px;">
#     LoanGuard AI &nbsp;·&nbsp; Final Year Machine Learning Project &nbsp;·&nbsp; Built with Streamlit & Scikit-learn
# </div>
# """, unsafe_allow_html=True)









import streamlit as st

# MUST be first Streamlit command
st.set_page_config(
    page_title="LoanGuard AI",
    page_icon="🏦",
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
    
st.markdown("""
            
<style>
#MainMenu, footer {visibility: hidden;}
[data-testid="stHeader"] {background: transparent;}

/* Hide default multipage navigation */
[data-testid="stSidebarNav"] {
    display: none;
}
</style>
<div style="position:relative;padding:60px 0 40px;overflow:hidden;">
    <div style="position:absolute;top:0;left:0;right:0;bottom:0;
        background-image: linear-gradient(rgba(0,200,255,0.04) 1px, transparent 1px),
                          linear-gradient(90deg, rgba(0,200,255,0.04) 1px, transparent 1px);
        background-size: 40px 40px; pointer-events:none;"></div>
    <div class="badge pulse">⬡ NEURAL RISK ASSESSMENT ENGINE</div>
    <h1 class="page-title">
        Predict Loan<br>
        <span class="grad-text">Default Risk</span><br>
        <span style="font-size:28px;color:#2A5A7A;font-weight:400;">with AI Precision</span>
    </h1>
    <p style="font-size:15px;color:#3A6A8A;max-width:520px;line-height:1.7;margin-bottom:32px;">
        LoanGuard AI uses a trained Random Forest classifier across 24 engineered features
        to deliver real-time loan default probability scoring with 89% accuracy.
    </p>
    <div style="display:flex;gap:12px;flex-wrap:wrap;">
        <div style="background:rgba(0,200,255,0.08);border:1px solid rgba(0,200,255,0.2);border-radius:6px;padding:8px 18px;font-family:'Share Tech Mono',monospace;font-size:12px;color:#00C8FF;">⚡ REAL-TIME SCORING</div>
        <div style="background:rgba(0,255,136,0.06);border:1px solid rgba(0,255,136,0.2);border-radius:6px;padding:8px 18px;font-family:'Share Tech Mono',monospace;font-size:12px;color:#00FF88;">✓ 89% ACCURACY</div>
        <div style="background:rgba(123,47,255,0.08);border:1px solid rgba(123,47,255,0.2);border-radius:6px;padding:8px 18px;font-family:'Share Tech Mono',monospace;font-size:12px;color:#A855F7;">⬡ 24 FEATURES</div>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<style>

/* Metric Grid Layout */
.metric-grid{
    display:grid;
    grid-template-columns:repeat(4,1fr);
    gap:20px;
    margin-top:20px;
}

/* Metric Card Style */
.metric-card{
    background:rgba(15,23,42,0.7);
    border:1px solid rgba(0,200,255,0.15);
    border-radius:14px;
    padding:22px;
    backdrop-filter: blur(10px);
    transition: all 0.25s ease;
    box-shadow:0 8px 24px rgba(0,0,0,0.45);
}

/* Hover effect */
.metric-card:hover{
    transform: translateY(-6px);
    box-shadow:0 12px 40px rgba(0,200,255,0.15);
    border:1px solid rgba(0,200,255,0.35);
}

/* Mobile responsive */
@media (max-width:900px){
.metric-grid{
    grid-template-columns:repeat(2,1fr);
}
}

</style>
""", unsafe_allow_html=True)


st.markdown("""
<div class="metric-grid">
    <div class="metric-card" style="border-bottom:2px solid #00C8FF;">
        <div style="font-family:'Share Tech Mono',monospace;font-size:9px;color:#1A3A5A;letter-spacing:1px;margin-bottom:8px;">MODEL ACCURACY</div>
        <div style="font-family:'Rajdhani',sans-serif;font-size:34px;font-weight:700;color:#00C8FF;">89%</div>
        <div style="font-size:11px;color:#1A3A4A;">Random Forest Classifier</div>
    </div>
    <div class="metric-card" style="border-bottom:2px solid #00FF88;">
        <div style="font-family:'Share Tech Mono',monospace;font-size:9px;color:#1A5A2A;letter-spacing:1px;margin-bottom:8px;">FEATURES USED</div>
        <div style="font-family:'Rajdhani',sans-serif;font-size:34px;font-weight:700;color:#00FF88;">24</div>
        <div style="font-size:11px;color:#1A4A2A;">Engineered signals</div>
    </div>
    <div class="metric-card" style="border-bottom:2px solid #FFD600;">
        <div style="font-family:'Share Tech Mono',monospace;font-size:9px;color:#4A4A1A;letter-spacing:1px;margin-bottom:8px;">RISK TIERS</div>
        <div style="font-family:'Rajdhani',sans-serif;font-size:34px;font-weight:700;color:#FFD600;">3</div>
        <div style="font-size:11px;color:#3A3A1A;">Approve / Review / Reject</div>
    </div>
    <div class="metric-card" style="border-bottom:2px solid #A855F7;">
        <div style="font-family:'Share Tech Mono',monospace;font-size:9px;color:#2A1A5A;letter-spacing:1px;margin-bottom:8px;">AUC-ROC SCORE</div>
        <div style="font-family:'Rajdhani',sans-serif;font-size:34px;font-weight:700;color:#A855F7;">0.91</div>
        <div style="font-size:11px;color:#2A1A4A;">Model discrimination</div>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="hdivider"></div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("""
    <div class="glass">
        <div style="font-size:28px;margin-bottom:12px;">◎</div>
        <div class="sec-title" style="color:#00C8FF;">Live Prediction</div>
        <p style="font-size:13px;color:#3A6A8A;line-height:1.7;margin-bottom:16px;">
            Input applicant data and get an instant AI-powered default risk score with full breakdown.
        </p>
        <div style="font-family:'Share Tech Mono',monospace;font-size:11px;color:#1A4A6A;">
            → Real-time inference<br>→ Risk signal breakdown<br>→ CSV export report
        </div>
    </div>""", unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="glass">
        <div style="font-size:28px;margin-bottom:12px;">◉</div>
        <div class="sec-title" style="color:#00FF88;">Data Analysis</div>
        <p style="font-size:13px;color:#3A6A8A;line-height:1.7;margin-bottom:16px;">
            Explore training dataset with visualizations — default distribution, credit zones, and more.
        </p>
        <div style="font-family:'Share Tech Mono',monospace;font-size:11px;color:#1A4A2A;">
            → Default distribution<br>→ Credit score zones<br>→ Loan amount analysis
        </div>
    </div>""", unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="glass">
        <div style="font-size:28px;margin-bottom:12px;">◈</div>
        <div class="sec-title" style="color:#A855F7;">Model Metrics</div>
        <p style="font-size:13px;color:#3A6A8A;line-height:1.7;margin-bottom:16px;">
            Confusion matrix, F1 score, precision, recall, ROC curve and live feature importance.
        </p>
        <div style="font-family:'Share Tech Mono',monospace;font-size:11px;color:#3A1A6A;">
            → Confusion matrix<br>→ Feature importance<br>→ AUC-ROC analysis
        </div>
    </div>""", unsafe_allow_html=True)

st.markdown('<div class="glass" style="margin-top:8px;">', unsafe_allow_html=True)
st.markdown('<p class="sec-title">// HOW IT WORKS</p>', unsafe_allow_html=True)
cols = st.columns(5)
steps = [
    ("01","#00C8FF","INPUT DATA","Enter applicant financial & personal details"),
    ("02","#0066FF","ENCODE","24 features one-hot encoded & normalized"),
    ("03","#7B2FFF","INFERENCE","Random Forest runs probability estimation"),
    ("04","#FF6B35","THRESHOLD","Score mapped to Approve / Review / Reject"),
    ("05","#00FF88","REPORT","Full breakdown exported with risk signals"),
]
for col, (num, clr, title, desc) in zip(cols, steps):
    with col:
        st.markdown(f"""
        <div style="text-align:center;padding:16px 8px;">
            <div style="width:44px;height:44px;border-radius:50%;border:2px solid {clr};
                background:rgba(0,0,0,0.4);display:flex;align-items:center;justify-content:center;
                margin:0 auto 10px;font-family:'Share Tech Mono',monospace;font-size:13px;color:{clr};
                box-shadow:0 0 16px {clr}33;">{num}</div>
            <div style="font-family:'Rajdhani',sans-serif;font-size:13px;font-weight:700;color:{clr};letter-spacing:1px;margin-bottom:4px;">{title}</div>
            <div style="font-size:11px;color:#2A4A5A;line-height:1.5;">{desc}</div>
        </div>""", unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)
