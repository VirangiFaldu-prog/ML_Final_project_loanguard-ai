import streamlit as st
import matplotlib.pyplot as plt


# st.set_page_config(page_title="About | LoanGuard AI", page_icon="📘", layout="wide", initial_sidebar_state="expanded")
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
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500;600&display=swap');
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp { background: #060C18; color: #E2E8F0; }
.block-container { padding: 1.5rem 2.5rem 3rem; }
#MainMenu, footer {visibility: hidden;}
[data-testid="stHeader"] {background: transparent;}

/* Hide default multipage navigation */
[data-testid="stSidebarNav"] {
    display: none;
}

.badge { display:inline-block; background:rgba(66,153,225,0.12); border:1px solid rgba(66,153,225,0.28); color:#63B3ED; padding:5px 16px; border-radius:100px; font-size:11px; font-weight:700; letter-spacing:1.8px; text-transform:uppercase; margin-bottom:14px; }
.page-title { font-family:'Syne',sans-serif; font-size:38px; font-weight:800; line-height:1.1; color:#FFF; margin:0 0 8px; }
.page-title span { background:linear-gradient(135deg,#90CDF4,#63B3ED,#3182CE); -webkit-background-clip:text; -webkit-text-fill-color:transparent; background-clip:text; }
.page-sub { font-size:15px; color:#64748B; margin:0 0 24px; font-weight:300; }
.hdivider { height:1px; background:linear-gradient(90deg,transparent,rgba(99,179,237,0.18),transparent); margin:24px 0; }
.glass { background:#0D1525; border:1px solid rgba(99,179,237,0.1); border-radius:16px; padding:26px; margin-bottom:16px; }
.sec-title { font-family:'Syne',sans-serif; font-size:18px; font-weight:700; color:#E2E8F0; margin:0 0 14px; }
.risk-row { display:flex; align-items:flex-start; gap:14px; padding:16px 0; border-bottom:1px solid rgba(99,179,237,0.07); }
.risk-row:last-child { border-bottom:none; }
.risk-bar { width:4px; border-radius:4px; flex-shrink:0; min-height:56px; margin-top:3px; }
.risk-title { font-family:'Syne',sans-serif; font-size:15px; font-weight:700; color:#E2E8F0; margin:0 0 5px; }
.risk-desc { font-size:13px; color:#64748B; margin:0 0 8px; line-height:1.6; }
.tags { display:flex; gap:7px; flex-wrap:wrap; }
.tag { font-size:12px; padding:3px 10px; border-radius:100px; font-weight:500; }
.why-item { display:flex; gap:13px; align-items:flex-start; margin-bottom:16px; }
.why-item:last-child { margin-bottom:0; }
.why-icon { width:40px; height:40px; background:rgba(49,130,206,0.14); border-radius:10px; display:flex; align-items:center; justify-content:center; font-size:17px; flex-shrink:0; }
.why-title { font-weight:600; color:#E2E8F0; font-size:14px; margin:0 0 2px; }
.why-desc { font-size:13px; color:#64748B; margin:0; }
.step { display:flex; gap:13px; margin-bottom:12px; }
.step-num { width:34px; height:34px; border-radius:50%; background:rgba(49,130,206,0.18); border:2px solid #3182CE; display:flex; align-items:center; justify-content:center; font-size:13px; font-weight:800; color:#63B3ED; flex-shrink:0; margin-top:2px; }
.step-title { font-weight:600; color:#E2E8F0; font-size:14px; margin:0 0 2px; }
.step-desc { font-size:13px; color:#64748B; margin:0; }
.step-line { width:2px; background:rgba(49,130,206,0.18); margin:-6px 0 -6px 16px; height:10px; }
</style>
""", unsafe_allow_html=True)

# --- IMPROVED SIDEBAR LOGIC ---
# if st.session_state.sidebar_open:
#     with st.sidebar:
#         # Using a columns layout inside sidebar for the close button
#         # st.button("✕ Close Navigation", on_click=toggle_sidebar, use_container_width=True)
        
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
#     # This button appears on the MAIN page when sidebar is closed
    
#     st.button("☰ Open Sidebar", on_click=toggle_sidebar)
#     st.markdown('<div class="sidebar-logo">🏦 LoanGuard AI</div>', unsafe_allow_html=True)
#     st.markdown('<div class="sidebar-tagline">Intelligent Loan Risk Assessment</div>', unsafe_allow_html=True)
#     st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)
    
#     st.markdown("""
#     <div style="font-size:11px; color:#475569; text-transform:uppercase; letter-spacing:1px; margin-bottom:10px; font-weight:600;">Navigation</div>
#     """, unsafe_allow_html=True)
    
#     pages = [
#         ("🏠", "Home", True),
#         ("📘", "About Loan Risk", False),
#         ("🔮", "Live Prediction", False),
#         ("📈", "Model Performance", False),
#     ]
#     for icon, name, active in pages:
#         cls = "nav-item active" if active else "nav-item"
#         st.markdown(f'<div class="{cls}">{icon} &nbsp; {name}</div>', unsafe_allow_html=True)
    
#     st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)
#     st.markdown("""
#     <div style="font-size:12px; color:#475569; line-height:1.6;">
#     Final Year ML Project<br>
#     <span style="color:#3182CE;">v2.0 Production</span>
#     </div>
#     """, unsafe_allow_html=True)
#     st.markdown("""<div style="padding:28px 20px 16px;"><div style="font-family:Syne,sans-serif;font-size:22px;font-weight:800;color:#63B3ED;margin-bottom:2px;">🏦 LoanGuard AI</div><div style="font-size:12px;color:#334155;margin-bottom:22px;">Intelligent Loan Risk Assessment</div><div style="height:1px;background:linear-gradient(90deg,transparent,rgba(99,179,237,0.2),transparent);margin-bottom:18px;"></div><div style="font-size:10px;color:#475569;text-transform:uppercase;letter-spacing:1.5px;font-weight:700;margin-bottom:8px;">Navigation</div></div>""", unsafe_allow_html=True)
#     if st.button("🏠  Home", key="nav_home", use_container_width=True): st.switch_page("app.py")
#     if st.button("📘  About Loan Risk", key="nav_about", use_container_width=True): st.switch_page("pages/1_About_Project.py")
#     if st.button("📊  Dataset Analysis", key="nav_data", use_container_width=True): st.switch_page("pages/2_Project_Assessment.py")
#     if st.button("🔮  Live Prediction", key="nav_pred", use_container_width=True): st.switch_page("pages/3_Live_Prediction.py")
#     if st.button("📈  Model Performance", key="nav_perf", use_container_width=True): st.switch_page("pages/4_Model_Performance.py")
#     st.markdown("""<div style="padding:16px 20px 20px;"><div style="height:1px;background:linear-gradient(90deg,transparent,rgba(99,179,237,0.15),transparent);margin-bottom:16px;"></div><div style="background:rgba(49,130,206,0.08);border:1px solid rgba(66,153,225,0.15);border-radius:10px;padding:14px;"><div style="font-size:11px;color:#63B3ED;font-weight:700;margin-bottom:8px;">⚡ Risk Thresholds</div><div style="font-size:12px;color:#64748B;line-height:1.9;">🟢 &lt;40% → Approved<br>🟡 40–60% → Review<br>🔴 &gt;60% → Rejected</div></div></div>""", unsafe_allow_html=True)

# Page Header
st.markdown('<div class="badge">📘 Knowledge Base</div>', unsafe_allow_html=True)
st.markdown('<h1 class="page-title">Understanding <span>Loan Risk</span></h1>', unsafe_allow_html=True)
st.markdown('<p class="page-sub">How loan default risk is assessed, categorized, and predicted using machine learning.</p>', unsafe_allow_html=True)
st.markdown('<div class="hdivider"></div>', unsafe_allow_html=True)

col1, col2 = st.columns([3, 2])

with col1:
    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.markdown('<p class="sec-title">🎯 Risk Categories Explained</p>', unsafe_allow_html=True)
    st.markdown("""
    <div class="risk-row">
        <div class="risk-bar" style="background:linear-gradient(180deg,#48BB78,#38A169);"></div>
        <div>
            <p class="risk-title">🟢 Low Risk — Auto Approved</p>
            <p class="risk-desc">Strong financial profile with excellent repayment likelihood. Default probability below 40%.</p>
            <div class="tags">
                <span class="tag" style="background:rgba(72,187,120,0.1);color:#48BB78;border:1px solid rgba(72,187,120,0.25);">Credit Score &gt;700</span>
                <span class="tag" style="background:rgba(72,187,120,0.1);color:#48BB78;border:1px solid rgba(72,187,120,0.25);">DTI &lt;0.4</span>
                <span class="tag" style="background:rgba(72,187,120,0.1);color:#48BB78;border:1px solid rgba(72,187,120,0.25);">Stable Employment</span>
            </div>
        </div>
    </div>
    <div class="risk-row">
        <div class="risk-bar" style="background:linear-gradient(180deg,#ECC94B,#D69E2E);"></div>
        <div>
            <p class="risk-title">🟡 Medium Risk — Manual Review</p>
            <p class="risk-desc">Borderline cases needing human underwriter review. Default probability between 40–60%.</p>
            <div class="tags">
                <span class="tag" style="background:rgba(236,201,75,0.1);color:#ECC94B;border:1px solid rgba(236,201,75,0.25);">Score 600–700</span>
                <span class="tag" style="background:rgba(236,201,75,0.1);color:#ECC94B;border:1px solid rgba(236,201,75,0.25);">Moderate DTI</span>
                <span class="tag" style="background:rgba(236,201,75,0.1);color:#ECC94B;border:1px solid rgba(236,201,75,0.25);">Short Employment</span>
            </div>
        </div>
    </div>
    <div class="risk-row">
        <div class="risk-bar" style="background:linear-gradient(180deg,#FC8181,#E53E3E);"></div>
        <div>
            <p class="risk-title">🔴 High Risk — Rejected</p>
            <p class="risk-desc">High default probability from poor credit signals and financial instability. Above 60%.</p>
            <div class="tags">
                <span class="tag" style="background:rgba(252,129,129,0.1);color:#FC8181;border:1px solid rgba(252,129,129,0.25);">Score &lt;600</span>
                <span class="tag" style="background:rgba(252,129,129,0.1);color:#FC8181;border:1px solid rgba(252,129,129,0.25);">DTI &gt;0.6</span>
                <span class="tag" style="background:rgba(252,129,129,0.1);color:#FC8181;border:1px solid rgba(252,129,129,0.25);">Unstable Income</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # Chart
    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.markdown('<p class="sec-title">📊 Typical Risk Distribution</p>', unsafe_allow_html=True)
    fig, ax = plt.subplots(figsize=(7, 3.5))
    fig.patch.set_facecolor('#0D1525')
    ax.set_facecolor('#0D1525')
    cats = ['Low Risk\n(Approved)', 'Medium Risk\n(Review)', 'High Risk\n(Rejected)']
    vals = [60, 25, 15]
    cols = ['#48BB78', '#ECC94B', '#FC8181']
    bars = ax.bar(cats, vals, color=cols, edgecolor='#070B14', linewidth=2, width=0.5, zorder=3)
    for bar, v in zip(bars, vals):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1.2, f'{v}%',
                ha='center', va='bottom', color='#E2E8F0', fontweight='bold', fontsize=13)
    ax.set_ylim(0, 75)
    ax.set_ylabel('Percentage (%)', color='#64748B', fontsize=11)
    ax.tick_params(colors='#64748B', labelsize=11)
    for sp in ['top','right']: ax.spines[sp].set_visible(False)
    ax.spines['left'].set_color('#1E293B'); ax.spines['bottom'].set_color('#1E293B')
    ax.yaxis.grid(True, color='#1E293B', zorder=0); ax.set_axisbelow(True)
    plt.tight_layout()
    st.pyplot(fig); plt.close()
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="glass">
        <p class="sec-title">🤖 Why AI for Loan Risk?</p>
        <div class="why-item"><div class="why-icon">🔍</div><div><p class="why-title">Pattern Detection</p><p class="why-desc">Detects complex financial patterns invisible to traditional rule-based systems.</p></div></div>
        <div class="why-item"><div class="why-icon">⚖️</div><div><p class="why-title">Unbiased Decisions</p><p class="why-desc">Removes human bias from loan decisions — purely data-driven outcomes.</p></div></div>
        <div class="why-item"><div class="why-icon">⚡</div><div><p class="why-title">Speed at Scale</p><p class="why-desc">Processes thousands of applications in seconds vs days for manual review.</p></div></div>
        <div class="why-item"><div class="why-icon">🎯</div><div><p class="why-title">89% Accuracy</p><p class="why-desc">High precision using 24 engineered features with Random Forest classifier.</p></div></div>
        <div class="why-item"><div class="why-icon">💰</div><div><p class="why-title">Loss Reduction</p><p class="why-desc">Identifying high-risk loans before disbursement saves significant capital.</p></div></div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="glass" style="margin-top:0;">
        <p class="sec-title">🧬 Key Input Features</p>
        <div class="step"><div class="step-num">1</div><div><p class="step-title">Financial Data</p><p class="step-desc">Income, Loan Amount, Interest Rate, Loan Term</p></div></div>
        <div class="step-line"></div>
        <div class="step"><div class="step-num">2</div><div><p class="step-title">Credit Profile</p><p class="step-desc">Credit Score, DTI Ratio, Number of Credit Lines</p></div></div>
        <div class="step-line"></div>
        <div class="step"><div class="step-num">3</div><div><p class="step-title">Employment Info</p><p class="step-desc">Employment Type, Months Employed</p></div></div>
        <div class="step-line"></div>
        <div class="step"><div class="step-num">4</div><div><p class="step-title">Personal Details</p><p class="step-desc">Age, Education, Marital Status, Dependents</p></div></div>
        <div class="step-line"></div>
        <div class="step"><div class="step-num">5</div><div><p class="step-title">Loan Context</p><p class="step-desc">Loan Purpose, Co-Signer, Mortgage</p></div></div>
    </div>
    """, unsafe_allow_html=True)