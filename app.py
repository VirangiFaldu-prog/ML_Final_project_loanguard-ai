import streamlit as st

st.set_page_config(
    page_title="LoanGuard AI",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"  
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
