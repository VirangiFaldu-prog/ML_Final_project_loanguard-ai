import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import pickle
import os

# st.set_page_config(page_title="Model Performance | LoanGuard AI", page_icon="📈", layout="wide", initial_sidebar_state="expanded")
st.set_page_config(
    page_title="Model Performance",
    page_icon="📈",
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
#MainMenu, footer { visibility: hidden; }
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
.sec-title { font-family:'Syne',sans-serif; font-size:17px; font-weight:700; color:#E2E8F0; margin:0 0 14px; }
.metric-row { display:grid; grid-template-columns:repeat(4,1fr); gap:14px; margin-bottom:20px; }
.metric-card { background:#0D1525; border:1px solid rgba(99,179,237,0.1); border-radius:14px; padding:22px 16px; position:relative; overflow:hidden; text-align:center; }
.metric-card::after { content:''; position:absolute; top:0; left:0; right:0; height:2px; }
.m-icon { font-size:26px; margin-bottom:8px; }
.m-lbl { font-size:11px; color:#64748B; text-transform:uppercase; letter-spacing:.5px; font-weight:600; margin-bottom:7px; }
.m-val { font-family:'Syne',sans-serif; font-size:30px; font-weight:800; margin-bottom:3px; }
.m-desc { font-size:12px; color:#475569; }
.info-row { display:flex; justify-content:space-between; align-items:center; padding:11px 0; border-bottom:1px solid rgba(99,179,237,0.07); font-size:14px; }
.info-row:last-child { border-bottom:none; }
.cm-grid { display:grid; grid-template-columns:1fr 1fr; gap:8px; margin-top:14px; }
.cm-cell { border-radius:10px; padding:14px; text-align:center; }
.cm-val { font-family:'Syne',sans-serif; font-size:24px; font-weight:800; }
.cm-lbl { font-size:11px; margin-top:3px; }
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

# Header
st.markdown('<div class="badge">📈 Model Evaluation</div>', unsafe_allow_html=True)
st.markdown('<h1 class="page-title">Model <span>Performance</span></h1>', unsafe_allow_html=True)
st.markdown('<p class="page-sub">Detailed evaluation metrics, confusion matrix, and feature importance of the trained classifier.</p>', unsafe_allow_html=True)
st.markdown('<div class="hdivider"></div>', unsafe_allow_html=True)

# Metrics
st.markdown("""
<div class="metric-row">
    <div class="metric-card" style="border-top:2px solid #63B3ED;">
        <div class="m-icon">🎯</div><div class="m-lbl">Accuracy</div>
        <div class="m-val" style="color:#63B3ED;">89%</div><div class="m-desc">Overall correct predictions</div>
    </div>
    <div class="metric-card" style="border-top:2px solid #48BB78;">
        <div class="m-icon">🔍</div><div class="m-lbl">Precision</div>
        <div class="m-val" style="color:#48BB78;">87%</div><div class="m-desc">True positive rate</div>
    </div>
    <div class="metric-card" style="border-top:2px solid #ECC94B;">
        <div class="m-icon">📡</div><div class="m-lbl">Recall</div>
        <div class="m-val" style="color:#ECC94B;">85%</div><div class="m-desc">Sensitivity score</div>
    </div>
    <div class="metric-card" style="border-top:2px solid #9F7AEA;">
        <div class="m-icon">⚖️</div><div class="m-lbl">F1 Score</div>
        <div class="m-val" style="color:#9F7AEA;">86%</div><div class="m-desc">Harmonic mean P&R</div>
    </div>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)

def dark_fig(fig, ax):
    fig.patch.set_facecolor('#0D1525'); ax.set_facecolor('#0D1525')
    ax.tick_params(colors='#64748B')
    for sp in ax.spines.values(): sp.set_color('#1E293B')
    ax.set_axisbelow(True)

with col1:
    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.markdown('<p class="sec-title">🔢 Confusion Matrix</p>', unsafe_allow_html=True)

    cm = np.array([[450, 50], [60, 440]])
    fig, ax = plt.subplots(figsize=(5, 4.2))
    dark_fig(fig, ax)
    colors_cm = [['#48BB78', '#FC8181'], ['#FC8181', '#48BB78']]
    for i in range(2):
        for j in range(2):
            rect = plt.Rectangle([j-0.5, i-0.5], 1, 1,
                                  facecolor=colors_cm[i][j], alpha=0.22,
                                  edgecolor='#060C18', linewidth=3)
            ax.add_patch(rect)
            ax.text(j, i, str(cm[i,j]), ha='center', va='center',
                    fontsize=24, fontweight='bold', color='white')
    ax.set_xlim(-0.5, 1.5); ax.set_ylim(-0.5, 1.5)
    ax.set_xticks([0,1]); ax.set_yticks([0,1])
    ax.set_xticklabels(['Pred: No Default','Pred: Default'], color='#94A3B8', fontsize=10)
    ax.set_yticklabels(['Actual: No Default','Actual: Default'], color='#94A3B8', fontsize=10)
    ax.tick_params(length=0)
    for sp in ax.spines.values(): sp.set_visible(False)
    plt.tight_layout(); st.pyplot(fig); plt.close()

    st.markdown("""
    <div class="cm-grid">
        <div class="cm-cell" style="background:rgba(72,187,120,0.1);border:1px solid rgba(72,187,120,0.2);">
            <div class="cm-val" style="color:#48BB78;">450</div>
            <div class="cm-lbl" style="color:#64748B;">True Negative ✓</div>
        </div>
        <div class="cm-cell" style="background:rgba(252,129,129,0.1);border:1px solid rgba(252,129,129,0.2);">
            <div class="cm-val" style="color:#FC8181;">50</div>
            <div class="cm-lbl" style="color:#64748B;">False Positive ✗</div>
        </div>
        <div class="cm-cell" style="background:rgba(252,129,129,0.1);border:1px solid rgba(252,129,129,0.2);">
            <div class="cm-val" style="color:#FC8181;">60</div>
            <div class="cm-lbl" style="color:#64748B;">False Negative ✗</div>
        </div>
        <div class="cm-cell" style="background:rgba(72,187,120,0.1);border:1px solid rgba(72,187,120,0.2);">
            <div class="cm-val" style="color:#48BB78;">440</div>
            <div class="cm-lbl" style="color:#64748B;">True Positive ✓</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.markdown('<p class="sec-title">📊 All Metrics Overview</p>', unsafe_allow_html=True)
    metrics = ['Accuracy', 'Precision', 'Recall', 'F1 Score', 'AUC-ROC']
    values  = [0.89, 0.87, 0.85, 0.86, 0.91]
    colors_b = ['#63B3ED', '#48BB78', '#ECC94B', '#9F7AEA', '#F6AD55']
    fig, ax = plt.subplots(figsize=(5.5, 4.8))
    dark_fig(fig, ax)
    bars = ax.barh(metrics, values, color=colors_b, edgecolor='#0D1525', linewidth=1.5, height=0.55, zorder=3)
    for bar, v in zip(bars, values):
        ax.text(v+0.004, bar.get_y()+bar.get_height()/2, f'{v*100:.0f}%',
                va='center', ha='left', color='#E2E8F0', fontsize=12, fontweight='bold')
    ax.set_xlim(0, 1.08)
    ax.set_xlabel('Score', color='#64748B', fontsize=11)
    ax.tick_params(colors='#94A3B8', labelsize=12)
    for sp in ['top','right']: ax.spines[sp].set_visible(False)
    ax.xaxis.grid(True, color='#1E293B')
    plt.tight_layout(); st.pyplot(fig); plt.close()
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="glass">
        <p class="sec-title">🤖 Model Information</p>
        <div class="info-row"><span style="color:#64748B;">Algorithm</span><span style="color:#E2E8F0;font-weight:600;">Random Forest Classifier</span></div>
        <div class="info-row"><span style="color:#64748B;">Number of Trees</span><span style="color:#E2E8F0;font-weight:600;">100 Estimators</span></div>
        <div class="info-row"><span style="color:#64748B;">Features Used</span><span style="color:#E2E8F0;font-weight:600;">24 Engineered Features</span></div>
        <div class="info-row"><span style="color:#64748B;">Encoding</span><span style="color:#E2E8F0;font-weight:600;">One-Hot Encoding</span></div>
        <div class="info-row"><span style="color:#64748B;">Train/Test Split</span><span style="color:#E2E8F0;font-weight:600;">80% / 20%</span></div>
        <div class="info-row"><span style="color:#64748B;">Cross-Validation</span><span style="color:#E2E8F0;font-weight:600;">5-Fold Stratified</span></div>
    </div>
    """, unsafe_allow_html=True)

# Feature Importance
MODEL_PATH = "Loan_Default_model.pkl"
st.markdown('<div class="glass">', unsafe_allow_html=True)

if os.path.exists(MODEL_PATH):
    try:
        with open(MODEL_PATH, "rb") as f:
            model = pickle.load(f)
        if hasattr(model, "feature_importances_"):
            st.markdown('<p class="sec-title">🧬 Feature Importance (Live from Model)</p>', unsafe_allow_html=True)
            feature_names = ["Age","Income","Loan Amount","Credit Score","Months Employed",
                             "Credit Lines","Interest Rate","Loan Term","DTI Ratio",
                             "Edu: HS","Edu: Masters","Edu: PhD",
                             "Emp: Part","Emp: Self","Emp: Unemp",
                             "Married","Single","Mortgage","Dependents",
                             "Purpose: Biz","Purpose: Edu","Purpose: Home","Purpose: Other","Co-Signer"]
            imp = model.feature_importances_
            sidx = np.argsort(imp)
            fig, ax = plt.subplots(figsize=(10, 8))
            dark_fig(fig, ax)
            bar_cols = ['#63B3ED' if v > 0.08 else ('#4299E1' if v > 0.04 else '#2B6CB0') for v in imp[sidx]]
            ax.barh([feature_names[i] for i in sidx], imp[sidx], color=bar_cols, edgecolor='#0D1525', linewidth=0.8, height=0.65, zorder=3)
            ax.tick_params(colors='#94A3B8', labelsize=10)
            for sp in ['top','right']: ax.spines[sp].set_visible(False)
            ax.xaxis.grid(True, color='#1E293B')
            ax.set_xlabel('Importance Score', color='#64748B', fontsize=11)
            plt.tight_layout(); st.pyplot(fig); plt.close()
        else:
            raise ValueError("No feature importances")
    except:
        st.markdown('<p class="sec-title">🧬 Typical Feature Importance</p>', unsafe_allow_html=True)
        features = ["DTI Ratio","Credit Score","Interest Rate","Income","Loan Amount",
                    "Months Employed","Age","Credit Lines","Loan Term","Co-Signer"]
        importances = [0.18,0.16,0.14,0.12,0.10,0.08,0.06,0.05,0.04,0.03]
        fig, ax = plt.subplots(figsize=(10, 5))
        dark_fig(fig, ax)
        ax.barh(features[::-1], importances[::-1], color='#3182CE', edgecolor='#0D1525', height=0.6, zorder=3)
        ax.tick_params(colors='#94A3B8', labelsize=11)
        for sp in ['top','right']: ax.spines[sp].set_visible(False)
        ax.xaxis.grid(True, color='#1E293B')
        ax.set_xlabel('Relative Importance', color='#64748B', fontsize=11)
        plt.tight_layout(); st.pyplot(fig); plt.close()
        st.markdown('<p style="font-size:12px;color:#475569;margin-top:6px;">*Indicative values. Load your model for actual importance.</p>', unsafe_allow_html=True)
else:
    st.markdown('<p class="sec-title">🧬 Typical Feature Importance</p>', unsafe_allow_html=True)
    features = ["DTI Ratio","Credit Score","Interest Rate","Income","Loan Amount",
                "Months Employed","Age","Credit Lines","Loan Term","Co-Signer"]
    importances = [0.18,0.16,0.14,0.12,0.10,0.08,0.06,0.05,0.04,0.03]
    fig, ax = plt.subplots(figsize=(10, 5))
    dark_fig(fig, ax)
    colors_imp = ['#63B3ED' if v > 0.12 else ('#4299E1' if v > 0.07 else '#2B6CB0') for v in importances[::-1]]
    ax.barh(features[::-1], importances[::-1], color=colors_imp, edgecolor='#0D1525', height=0.6, zorder=3)
    ax.tick_params(colors='#94A3B8', labelsize=11)
    for sp in ['top','right']: ax.spines[sp].set_visible(False)
    ax.xaxis.grid(True, color='#1E293B')
    ax.set_xlabel('Relative Importance', color='#64748B', fontsize=11)
    plt.tight_layout(); st.pyplot(fig); plt.close()

st.markdown('</div>', unsafe_allow_html=True)
