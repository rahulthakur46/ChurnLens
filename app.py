import streamlit as st
import pandas as pd
import numpy as np
import pickle
import os

# ─── PAGE CONFIG ────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ChurnLens · Bank Customer Predictor",
    page_icon="💳",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─── GLOBAL CSS ─────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:ital,wght@0,300;0,400;0,500;1,300&display=swap');

html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }

.stApp {
    background: linear-gradient(135deg, #060b14 0%, #0a1120 40%, #080e1c 70%, #040810 100%);
    min-height: 100vh;
}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0a1a2e 0%, #060f1e 100%);
    border-right: 1px solid rgba(0,212,255,0.1);
}

/* ── Hero ── */
.hero-wrap {
    background: linear-gradient(100deg, rgba(0,212,255,0.06) 0%, rgba(99,102,241,0.07) 50%, rgba(0,212,255,0.03) 100%);
    border: 1px solid rgba(0,212,255,0.15);
    border-radius: 24px;
    padding: 2.8rem 3.5rem;
    margin-bottom: 2rem;
    position: relative;
    overflow: hidden;
}
.hero-wrap::before {
    content:'';position:absolute;top:-80px;right:-60px;width:350px;height:350px;
    background:radial-gradient(circle, rgba(0,212,255,0.05) 0%, transparent 70%);border-radius:50%;
}
.hero-wrap::after {
    content:'';position:absolute;bottom:-60px;left:30%;width:250px;height:250px;
    background:radial-gradient(circle, rgba(99,102,241,0.04) 0%, transparent 70%);border-radius:50%;
}
.creator-pill {
    display:inline-block;
    background:linear-gradient(90deg,rgba(0,212,255,0.12),rgba(99,102,241,0.12));
    border:1px solid rgba(0,212,255,0.25);
    border-radius:50px;padding:0.28rem 1rem;
    font-size:0.72rem;font-weight:600;color:#00d4ff;
    letter-spacing:0.15em;text-transform:uppercase;margin-bottom:0.9rem;
}
.hero-title {
    font-family:'Syne',sans-serif;font-size:3rem;font-weight:800;
    background:linear-gradient(90deg,#00d4ff 0%,#818cf8 50%,#00d4ff 100%);
    background-size:200%;-webkit-background-clip:text;-webkit-text-fill-color:transparent;
    background-clip:text;margin:0 0 0.4rem;letter-spacing:-0.03em;line-height:1.1;
}
.hero-sub {
    color:rgba(160,195,230,0.65);font-size:1rem;font-weight:300;
    margin:0;letter-spacing:0.04em;
}

/* ── KPI cards ── */
.kpi-row { display:grid;grid-template-columns:repeat(4,1fr);gap:1rem;margin-bottom:2rem; }
.kpi-card {
    background:linear-gradient(135deg,rgba(10,24,45,0.95),rgba(7,16,32,0.98));
    border:1px solid rgba(0,212,255,0.1);border-radius:16px;
    padding:1.3rem 1.4rem;position:relative;overflow:hidden;
    transition:transform 0.25s,border-color 0.25s;
}
.kpi-card:hover { transform:translateY(-4px);border-color:rgba(0,212,255,0.3); }
.kpi-card::before {
    content:'';position:absolute;top:0;left:0;right:0;height:2px;
    background:linear-gradient(90deg,transparent,rgba(0,212,255,0.4),transparent);
}
.kpi-num { font-family:'Syne',sans-serif;font-size:2rem;font-weight:800;color:#00d4ff;line-height:1;margin-bottom:0.25rem; }
.kpi-lbl { font-size:0.72rem;color:rgba(120,160,200,0.55);letter-spacing:0.12em;text-transform:uppercase; }
.kpi-icon { position:absolute;right:1rem;top:1rem;font-size:1.4rem;opacity:0.25; }

/* ── Section heading ── */
.sec-head {
    font-family:'Syne',sans-serif;font-size:0.78rem;font-weight:700;
    color:rgba(0,212,255,0.7);letter-spacing:0.18em;text-transform:uppercase;
    margin-bottom:0.8rem;display:flex;align-items:center;gap:0.5rem;
}
.sec-head::after { content:'';flex:1;height:1px;background:linear-gradient(90deg,rgba(0,212,255,0.25),transparent); }

/* ── Form group card ── */
.fcard {
    background:linear-gradient(135deg,rgba(10,22,42,0.8),rgba(7,15,30,0.9));
    border:1px solid rgba(0,212,255,0.08);border-radius:16px;
    padding:1.4rem 1.5rem;margin-bottom:1.2rem;
}

/* ── Widget overrides ── */
div[data-baseweb="select"] > div {
    background-color:rgba(8,18,36,0.9)!important;
    border-color:rgba(0,212,255,0.18)!important;
    color:#c8dff5!important;border-radius:10px!important;
}
div[data-baseweb="select"] > div:hover { border-color:rgba(0,212,255,0.4)!important; }
.stNumberInput input {
    background-color:rgba(8,18,36,0.9)!important;
    border-color:rgba(0,212,255,0.18)!important;
    color:#c8dff5!important;border-radius:10px!important;
}
.stSlider [data-baseweb="slider"] { margin-top:0.3rem; }
label, .stLabel p { color:rgba(160,195,235,0.8)!important;font-size:0.83rem!important; }

/* ── Predict button ── */
div.stButton > button {
    background:linear-gradient(90deg,#00c8f0,#6366f1);
    color:#fff;font-family:'Syne',sans-serif;font-weight:700;
    font-size:0.95rem;letter-spacing:0.12em;text-transform:uppercase;
    border:none;border-radius:50px;padding:0.8rem 2rem;width:100%;
    box-shadow:0 0 24px rgba(0,200,240,0.2);
    transition:opacity 0.2s,transform 0.2s,box-shadow 0.2s;
}
div.stButton > button:hover {
    opacity:0.9;transform:translateY(-2px);box-shadow:0 0 36px rgba(0,200,240,0.35);
}

/* ── Result box ── */
.res-box {
    border-radius:20px;padding:2rem 2rem 1.6rem;text-align:center;margin-bottom:1.2rem;
}
.res-safe { background:linear-gradient(135deg,rgba(0,255,130,0.07),rgba(0,200,100,0.04));border:1.5px solid rgba(0,255,130,0.3); }
.res-risk { background:linear-gradient(135deg,rgba(255,55,80,0.08),rgba(200,20,50,0.04));border:1.5px solid rgba(255,55,80,0.3); }
.res-emoji { font-size:3.2rem;line-height:1;margin-bottom:0.6rem; }
.res-title { font-family:'Syne',sans-serif;font-size:1.6rem;font-weight:800;margin-bottom:0.3rem; }
.res-safe .res-title { color:#00ff88; }
.res-risk .res-title { color:#ff3750; }
.res-desc { color:rgba(160,195,225,0.65);font-size:0.86rem;line-height:1.55; }

/* ── Prob bars ── */
.prob-wrap {
    background:rgba(10,20,40,0.7);border:1px solid rgba(0,212,255,0.08);
    border-radius:14px;padding:1.2rem 1.4rem;margin-bottom:1rem;
}
.pbar-track { background:rgba(255,255,255,0.05);border-radius:50px;height:8px;overflow:hidden;margin:0.35rem 0 0.7rem; }
.pbar-safe { background:linear-gradient(90deg,#00ff88,#00d4ff);border-radius:50px;height:100%; }
.pbar-risk { background:linear-gradient(90deg,#ff3750,#ff8c00);border-radius:50px;height:100%; }
.pbar-row { display:flex;justify-content:space-between;font-size:0.75rem;color:rgba(130,165,200,0.55); }

/* ── Mini insight card ── */
.insight-card {
    background:rgba(10,20,40,0.65);border:1px solid rgba(99,102,241,0.15);
    border-radius:14px;padding:1.1rem 1.3rem;margin-bottom:0.85rem;
}
.insight-title { font-family:'Syne',sans-serif;font-size:0.7rem;color:rgba(99,102,241,0.7);letter-spacing:0.13em;text-transform:uppercase;margin-bottom:0.65rem; }
.insight-row { display:flex;justify-content:space-between;align-items:center;padding:0.3rem 0;border-bottom:1px solid rgba(255,255,255,0.04); }
.insight-row:last-child { border-bottom:none; }
.insight-feat { font-size:0.8rem;color:rgba(170,200,235,0.7); }
.insight-badge { font-size:0.72rem;font-weight:600;padding:0.15rem 0.6rem;border-radius:50px; }
.badge-high { background:rgba(255,55,80,0.15);color:#ff6070; }
.badge-med  { background:rgba(255,180,0,0.12);color:#ffa500; }
.badge-low  { background:rgba(0,255,130,0.1);color:#00cc70; }

/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"] {
    background:rgba(8,16,32,0.6);border-radius:50px;padding:0.28rem;gap:0.15rem;
    border:1px solid rgba(0,212,255,0.08);
}
.stTabs [data-baseweb="tab"] {
    border-radius:50px;color:rgba(130,170,210,0.55);
    font-family:'DM Sans',sans-serif;font-size:0.85rem;padding:0.45rem 1.1rem;
}
.stTabs [aria-selected="true"] {
    background:linear-gradient(90deg,rgba(0,212,255,0.18),rgba(99,102,241,0.18))!important;
    color:#00d4ff!important;
}

/* ── Charts ── */
.stVegaLiteChart, .stPlotlyChart { border-radius:12px;overflow:hidden; }

/* ── Alert boxes ── */
.action-card {
    border-radius:14px;padding:1rem 1.3rem;margin-top:0.6rem;
    display:flex;gap:0.8rem;align-items:flex-start;
}
.action-safe { background:rgba(0,200,100,0.06);border:1px solid rgba(0,200,100,0.2); }
.action-risk { background:rgba(255,100,50,0.06);border:1px solid rgba(255,100,50,0.2); }
.action-icon { font-size:1.3rem;flex-shrink:0;margin-top:0.1rem; }
.action-text { font-size:0.82rem;color:rgba(170,205,240,0.75);line-height:1.55; }
.action-text strong { color:rgba(220,240,255,0.9);display:block;margin-bottom:0.2rem;font-family:'Syne',sans-serif;font-size:0.85rem; }

/* ── Segment gauge ── */
.gauge-wrap { text-align:center;padding:1rem 0; }
.gauge-num { font-family:'Syne',sans-serif;font-size:3.5rem;font-weight:800;line-height:1; }
.gauge-sub { font-size:0.75rem;color:rgba(120,160,200,0.5);letter-spacing:0.1em;text-transform:uppercase;margin-top:0.3rem; }

/* ── Footer ── */
.footer {
    text-align:center;padding:2rem 0 1rem;
    color:rgba(80,120,160,0.35);font-size:0.75rem;letter-spacing:0.08em;
}
.footer span { color:rgba(0,212,255,0.6);font-weight:700; }
.footer .dot { color:rgba(0,212,255,0.2);margin:0 0.4rem; }

/* ── Hide streamlit chrome ── */
#MainMenu,footer,header { visibility:hidden; }
</style>
""", unsafe_allow_html=True)

# ─── PATHS ──────────────────────────────────────────────────────────────────
# Files should be in the SAME folder as app.py
BASE_DIR   = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "naive_bayes_model.pkl")
CSV_PATH   = os.path.join(BASE_DIR, "BankChurners.csv")

FEATURES = [
    'Customer_Age','Gender','Dependent_count','Education_Level','Marital_Status',
    'Income_Category','Card_Category','Months_on_book','Total_Relationship_Count',
    'Months_Inactive_12_mon','Contacts_Count_12_mon','Credit_Limit',
    'Total_Revolving_Bal','Avg_Open_To_Buy','Total_Amt_Chng_Q4_Q1',
    'Total_Trans_Amt','Total_Trans_Ct','Total_Ct_Chng_Q4_Q1','Avg_Utilization_Ratio'
]

@st.cache_resource
def load_model():
    try:
        with open(MODEL_PATH,"rb") as f:
            obj = pickle.load(f)
        if isinstance(obj, dict):
            return obj["model"], obj.get("encoders", {}), None
        return obj, {}, None
    except Exception as e:
        return None, {}, str(e)

@st.cache_data
def load_data():
    return pd.read_csv(CSV_PATH)

model, encoders, model_err = load_model()
df = load_data()

# ─── PRE-COMPUTE STATS ───────────────────────────────────────────────────────
total     = len(df)
attrited  = (df['Attrition_Flag']=='Attrited Customer').sum()
existing  = total - attrited
churn_pct = round(attrited/total*100,1)
avg_age   = round(df['Customer_Age'].mean(),1)
avg_credit= round(df['Credit_Limit'].mean()/1000,1)

# ─── SIDEBAR ────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="padding:1.5rem 0 1rem;">
        <div style="font-family:'Syne',sans-serif;font-size:1.4rem;font-weight:800;
             background:linear-gradient(90deg,#00d4ff,#818cf8);-webkit-background-clip:text;
             -webkit-text-fill-color:transparent;background-clip:text;margin-bottom:0.2rem;">
            ChurnLens
        </div>
        <div style="font-size:0.72rem;color:rgba(100,150,200,0.5);letter-spacing:0.1em;text-transform:uppercase;">
            v2.0 · Naive Bayes
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("""
    <div style="font-size:0.72rem;color:rgba(0,212,255,0.6);letter-spacing:0.12em;text-transform:uppercase;margin-bottom:0.7rem;">Navigation</div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="font-size:0.85rem;color:rgba(160,200,240,0.7);line-height:2.2;">
        🔮 Predict Churn<br>
        📊 EDA Dashboard<br>
        📈 Feature Analysis<br>
        🗂️ Raw Data<br>
        ℹ️ About
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("""
    <div style="font-size:0.72rem;color:rgba(100,150,200,0.45);text-align:center;line-height:1.8;">
        Dataset · 10,127 customers<br>
        Model · Gaussian Naive Bayes<br>
        Accuracy · ~91% approx
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("""
    <div style="text-align:center;padding:0.8rem 0;">
        <div style="font-size:0.65rem;color:rgba(80,120,160,0.4);letter-spacing:0.1em;text-transform:uppercase;margin-bottom:0.3rem;">Created by</div>
        <div style="font-family:'Syne',sans-serif;font-size:1rem;font-weight:800;
             background:linear-gradient(90deg,#00d4ff,#818cf8);-webkit-background-clip:text;
             -webkit-text-fill-color:transparent;background-clip:text;">
            RAHUL THAKUR
        </div>
    </div>
    """, unsafe_allow_html=True)

# ─── HERO ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-wrap">
    <div class="creator-pill">✦ Built by Rahul Thakur</div>
    <h1 class="hero-title">ChurnLens</h1>
    <p class="hero-sub">Intelligent bank customer churn prediction powered by Naive Bayes · 10,127 customers · 19 features</p>
</div>
""", unsafe_allow_html=True)

# ─── KPI ROW ────────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="kpi-row">
    <div class="kpi-card">
        <div class="kpi-icon">👥</div>
        <div class="kpi-num">{total:,}</div>
        <div class="kpi-lbl">Total Customers</div>
    </div>
    <div class="kpi-card">
        <div class="kpi-icon">⚠️</div>
        <div class="kpi-num">{churn_pct}%</div>
        <div class="kpi-lbl">Churn Rate</div>
    </div>
    <div class="kpi-card">
        <div class="kpi-icon">✅</div>
        <div class="kpi-num">{existing:,}</div>
        <div class="kpi-lbl">Active Customers</div>
    </div>
    <div class="kpi-card">
        <div class="kpi-icon">💳</div>
        <div class="kpi-num">${avg_credit}K</div>
        <div class="kpi-lbl">Avg Credit Limit</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ─── MAIN TABS ───────────────────────────────────────────────────────────────
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🔮  Predict Churn",
    "📊  EDA Dashboard",
    "📈  Feature Analysis",
    "🗂️  Dataset",
    "ℹ️  About"
])

# ══════════════════════════════════════════════════════════════════════════════
# TAB 1 – PREDICT
# ══════════════════════════════════════════════════════════════════════════════
with tab1:
    st.markdown("<br>", unsafe_allow_html=True)
    col_form, col_res = st.columns([1.15, 0.85], gap="large")

    with col_form:
        # ── Personal ──
        st.markdown('<div class="sec-head">👤 Personal Information</div>', unsafe_allow_html=True)
        with st.container():
            r1c1, r1c2, r1c3 = st.columns(3)
            with r1c1:
                age = st.number_input("Customer Age", 18, 100, 42)
            with r1c2:
                gender = st.selectbox("Gender", ["M","F"], format_func=lambda x:"Male" if x=="M" else "Female")
            with r1c3:
                dep = st.number_input("Dependents", 0, 10, 2)

            r2c1, r2c2, r2c3 = st.columns(3)
            with r2c1:
                education = st.selectbox("Education Level",
                    ["High School","Graduate","Uneducated","Unknown","College","Post-Graduate","Doctorate"])
            with r2c2:
                marital = st.selectbox("Marital Status", ["Married","Single","Unknown","Divorced"])
            with r2c3:
                income = st.selectbox("Income Category",
                    ["Less than $40K","$40K - $60K","$60K - $80K","$80K - $120K","$120K +","Unknown"])

        st.markdown("<br>", unsafe_allow_html=True)

        # ── Account ──
        st.markdown('<div class="sec-head">💳 Account Details</div>', unsafe_allow_html=True)
        with st.container():
            r3c1, r3c2, r3c3 = st.columns(3)
            with r3c1:
                card_cat = st.selectbox("Card Category", ["Blue","Silver","Gold","Platinum"])
            with r3c2:
                months_book = st.number_input("Months on Book", 12, 72, 36)
            with r3c3:
                rel_count = st.number_input("Total Relationships", 1, 6, 3)

            r4c1, r4c2, r4c3 = st.columns(3)
            with r4c1:
                inactive = st.number_input("Months Inactive (12mo)", 0, 6, 2)
            with r4c2:
                contacts = st.number_input("Contacts (12mo)", 0, 6, 3)
            with r4c3:
                credit_limit = st.number_input("Credit Limit ($)", 1000, 35000, 8000, step=500)

        st.markdown("<br>", unsafe_allow_html=True)

        # ── Financial ──
        st.markdown('<div class="sec-head">💰 Financial Metrics</div>', unsafe_allow_html=True)
        with st.container():
            r5c1, r5c2, r5c3 = st.columns(3)
            with r5c1:
                revolving_bal = st.number_input("Revolving Balance ($)", 0, 3000, 800, step=50)
            with r5c2:
                open_to_buy = st.number_input("Open To Buy ($)", 0, 35000, 7000, step=500)
            with r5c3:
                util_ratio = st.number_input("Utilization Ratio", 0.0, 1.0, 0.27, step=0.01, format="%.2f")

        st.markdown("<br>", unsafe_allow_html=True)

        # ── Transactions ──
        st.markdown('<div class="sec-head">📈 Transaction Metrics</div>', unsafe_allow_html=True)
        with st.container():
            r6c1, r6c2 = st.columns(2)
            with r6c1:
                trans_amt = st.number_input("Total Trans Amount ($)", 500, 20000, 4500, step=100)
                amt_chng  = st.number_input("Amt Change Q4/Q1", 0.0, 4.0, 0.76, step=0.01, format="%.2f")
            with r6c2:
                trans_ct  = st.number_input("Total Trans Count", 10, 150, 65)
                ct_chng   = st.number_input("Count Change Q4/Q1", 0.0, 4.0, 0.71, step=0.01, format="%.2f")

        st.markdown("<br>", unsafe_allow_html=True)
        predict_btn = st.button("⚡  Predict Churn Risk")

    # ── Result panel ──
    with col_res:
        st.markdown("<br>", unsafe_allow_html=True)

        if predict_btn:
            input_df = pd.DataFrame([{
                'Customer_Age':age,'Gender':gender,'Dependent_count':dep,
                'Education_Level':education,'Marital_Status':marital,
                'Income_Category':income,'Card_Category':card_cat,
                'Months_on_book':months_book,'Total_Relationship_Count':rel_count,
                'Months_Inactive_12_mon':inactive,'Contacts_Count_12_mon':contacts,
                'Credit_Limit':credit_limit,'Total_Revolving_Bal':revolving_bal,
                'Avg_Open_To_Buy':open_to_buy,'Total_Amt_Chng_Q4_Q1':amt_chng,
                'Total_Trans_Amt':trans_amt,'Total_Trans_Ct':trans_ct,
                'Total_Ct_Chng_Q4_Q1':ct_chng,'Avg_Utilization_Ratio':util_ratio,
            }])

            if model is not None:
                try:
                    # Encode categorical columns using saved encoders
                    cat_cols = ["Gender","Education_Level","Marital_Status","Income_Category","Card_Category"]
                    for col in cat_cols:
                        if col in encoders:
                            try:
                                input_df[col] = encoders[col].transform(input_df[col])
                            except ValueError:
                                input_df[col] = 0
                        else:
                            from sklearn.preprocessing import LabelEncoder
                            le = LabelEncoder()
                            input_df[col] = le.fit_transform(input_df[col])
                    pred = model.predict(input_df)[0]
                    is_churn = pred == 'Attrited Customer'

                    try:
                        proba   = model.predict_proba(input_df)[0]
                        classes = list(model.classes_)
                        churn_p = proba[classes.index('Attrited Customer')] if 'Attrited Customer' in classes else proba[1]
                        safe_p  = 1 - churn_p
                        has_p   = True
                    except:
                        has_p   = False
                        churn_p = 0.75 if is_churn else 0.15

                    # Verdict
                    if is_churn:
                        st.markdown("""
                        <div class="res-box res-risk">
                            <div class="res-emoji">⚠️</div>
                            <div class="res-title">Churn Risk!</div>
                            <div class="res-desc">This customer shows strong attrition signals.<br>Immediate retention action recommended.</div>
                        </div>""", unsafe_allow_html=True)
                    else:
                        st.markdown("""
                        <div class="res-box res-safe">
                            <div class="res-emoji">✅</div>
                            <div class="res-title">Retained Customer</div>
                            <div class="res-desc">Low churn risk detected.<br>Customer appears stable and engaged.</div>
                        </div>""", unsafe_allow_html=True)

                    # Probability bars
                    if has_p:
                        cp = round(churn_p*100,1); sp = round(safe_p*100,1)
                        st.markdown(f"""
                        <div class="prob-wrap">
                            <div style="font-family:'Syne',sans-serif;font-size:0.7rem;color:rgba(0,212,255,0.55);letter-spacing:0.13em;text-transform:uppercase;margin-bottom:0.8rem;">Confidence Analysis</div>
                            <div class="pbar-row"><span>Churn Probability</span><span style="color:#ff5060;font-weight:600;">{cp}%</span></div>
                            <div class="pbar-track"><div class="pbar-risk" style="width:{cp}%"></div></div>
                            <div class="pbar-row"><span>Retention Probability</span><span style="color:#00ee80;font-weight:600;">{sp}%</span></div>
                            <div class="pbar-track"><div class="pbar-safe" style="width:{sp}%"></div></div>
                        </div>
                        """, unsafe_allow_html=True)

                    # Risk factors
                    risk_flags = []
                    if inactive >= 3:      risk_flags.append(("Months Inactive ≥ 3","high"))
                    if contacts >= 4:      risk_flags.append(("High Contact Count","high"))
                    if trans_ct < 50:      risk_flags.append(("Low Transaction Count","high"))
                    if trans_amt < 2000:   risk_flags.append(("Low Transaction Volume","med"))
                    if util_ratio < 0.1:   risk_flags.append(("Very Low Utilization","med"))
                    if rel_count <= 2:     risk_flags.append(("Few Product Relationships","med"))
                    if months_book < 24:   risk_flags.append(("Short Tenure","low"))

                    if risk_flags:
                        rows = "".join([f"""
                        <div class="insight-row">
                            <span class="insight-feat">{f}</span>
                            <span class="insight-badge badge-{'high' if r=='high' else 'med' if r=='med' else 'low'}">
                                {'🔴 High' if r=='high' else '🟡 Med' if r=='med' else '🟢 Low'}
                            </span>
                        </div>""" for f,r in risk_flags])
                        st.markdown(f"""
                        <div class="insight-card">
                            <div class="insight-title">⚡ Detected Risk Signals</div>
                            {rows}
                        </div>""", unsafe_allow_html=True)

                    # Action recommendation
                    if is_churn:
                        st.markdown("""
                        <div class="action-card action-risk">
                            <div class="action-icon">🎯</div>
                            <div class="action-text">
                                <strong>Recommended Actions</strong>
                                Offer loyalty rewards · Schedule personal outreach ·
                                Review product fit · Provide exclusive upgrade offer
                            </div>
                        </div>""", unsafe_allow_html=True)
                    else:
                        st.markdown("""
                        <div class="action-card action-safe">
                            <div class="action-icon">💡</div>
                            <div class="action-text">
                                <strong>Engagement Opportunity</strong>
                                Customer is stable. Consider upselling premium card ·
                                Increase credit limit · Promote cross-sell products
                            </div>
                        </div>""", unsafe_allow_html=True)

                except Exception as e:
                    st.error(f"Prediction failed: {e}")
            else:
                st.warning(f"Model load error: {model_err}")
        else:
            st.markdown("""
            <div style="border:1.5px dashed rgba(0,212,255,0.12);border-radius:20px;
                        padding:4rem 2rem;text-align:center;margin-top:0.5rem;">
                <div style="font-size:4rem;margin-bottom:1rem;opacity:0.6;">🔮</div>
                <div style="font-family:'Syne',sans-serif;font-size:1rem;
                     color:rgba(80,130,180,0.45);letter-spacing:0.04em;line-height:1.8;">
                    Complete the form<br>
                    <span style="color:rgba(0,212,255,0.45);">⚡ Hit Predict Churn Risk</span>
                </div>
            </div>
            """, unsafe_allow_html=True)

        # Always-visible model info
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("""
        <div style="background:rgba(8,16,32,0.6);border:1px solid rgba(99,102,241,0.12);
                    border-radius:14px;padding:1rem 1.3rem;">
            <div style="font-family:'Syne',sans-serif;font-size:0.7rem;color:rgba(99,102,241,0.6);
                        letter-spacing:0.13em;text-transform:uppercase;margin-bottom:0.75rem;">Top Churn Indicators</div>
            <div style="font-size:0.8rem;color:rgba(160,200,240,0.6);line-height:2;">
                🔴 Total Trans Count &nbsp;&nbsp;·&nbsp;&nbsp; Months Inactive<br>
                🟠 Contacts Count &nbsp;&nbsp;·&nbsp;&nbsp; Trans Amount<br>
                🟡 Utilization Ratio &nbsp;&nbsp;·&nbsp;&nbsp; Relationship Count<br>
                🟢 Credit Limit &nbsp;&nbsp;·&nbsp;&nbsp; Card Category
            </div>
        </div>
        """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# TAB 2 – EDA DASHBOARD
# ══════════════════════════════════════════════════════════════════════════════
with tab2:
    st.markdown("<br>", unsafe_allow_html=True)

    # Row 1
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown('<div class="sec-head">Attrition Split</div>', unsafe_allow_html=True)
        att = df['Attrition_Flag'].value_counts().rename(index={
            'Existing Customer':'Active','Attrited Customer':'Churned'})
        st.bar_chart(att, color=["#00d4ff"])

    with c2:
        st.markdown('<div class="sec-head">Card Category</div>', unsafe_allow_html=True)
        st.bar_chart(df['Card_Category'].value_counts(), color=["#818cf8"])

    with c3:
        st.markdown('<div class="sec-head">Income Category</div>', unsafe_allow_html=True)
        inc = df['Income_Category'].value_counts()
        st.bar_chart(inc, color=["#34d399"])

    st.markdown("<br>", unsafe_allow_html=True)

    # Row 2
    c4, c5 = st.columns(2)
    with c4:
        st.markdown('<div class="sec-head">Gender Distribution</div>', unsafe_allow_html=True)
        gen = df['Gender'].value_counts().rename(index={'M':'Male','F':'Female'})
        st.bar_chart(gen, color=["#f472b6"])

    with c5:
        st.markdown('<div class="sec-head">Education Level</div>', unsafe_allow_html=True)
        st.bar_chart(df['Education_Level'].value_counts(), color=["#fb923c"])

    st.markdown("<br>", unsafe_allow_html=True)

    # Row 3 – Churn by segment
    st.markdown('<div class="sec-head">Churn Rate by Segment</div>', unsafe_allow_html=True)
    seg_col1, seg_col2, seg_col3 = st.columns(3)

    with seg_col1:
        st.markdown("**By Income Category**")
        income_grp = df.groupby('Income_Category')['Attrition_Flag'].apply(
            lambda x: round((x=='Attrited Customer').sum()/len(x)*100,1)).sort_values(ascending=False)
        st.bar_chart(income_grp, color=["#f87171"])

    with seg_col2:
        st.markdown("**By Card Category**")
        card_grp = df.groupby('Card_Category')['Attrition_Flag'].apply(
            lambda x: round((x=='Attrited Customer').sum()/len(x)*100,1)).sort_values(ascending=False)
        st.bar_chart(card_grp, color=["#a78bfa"])

    with seg_col3:
        st.markdown("**By Marital Status**")
        mar_grp = df.groupby('Marital_Status')['Attrition_Flag'].apply(
            lambda x: round((x=='Attrited Customer').sum()/len(x)*100,1)).sort_values(ascending=False)
        st.bar_chart(mar_grp, color=["#38bdf8"])

    # Row 4 – Age & Trans distributions
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="sec-head">Numerical Distributions</div>', unsafe_allow_html=True)
    dc1, dc2 = st.columns(2)

    with dc1:
        st.markdown("**Customer Age Distribution**")
        age_bins = pd.cut(df['Customer_Age'], bins=range(25,80,5))
        age_dist = age_bins.value_counts().sort_index()
        age_dist.index = age_dist.index.astype(str)
        st.bar_chart(age_dist, color=["#00d4ff"])

    with dc2:
        st.markdown("**Credit Limit Distribution**")
        cl_bins = pd.cut(df['Credit_Limit'], bins=10)
        cl_dist = cl_bins.value_counts().sort_index()
        cl_dist.index = cl_dist.index.astype(str)
        st.bar_chart(cl_dist, color=["#818cf8"])

# ══════════════════════════════════════════════════════════════════════════════
# TAB 3 – FEATURE ANALYSIS
# ══════════════════════════════════════════════════════════════════════════════
with tab3:
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="sec-head">Feature-wise Churn Analysis</div>', unsafe_allow_html=True)

    fa1, fa2 = st.columns(2)

    with fa1:
        # Trans Ct vs Churn
        st.markdown("**Avg Transaction Count · Active vs Churned**")
        tc = df.groupby('Attrition_Flag')['Total_Trans_Ct'].mean().rename(
            index={'Existing Customer':'Active','Attrited Customer':'Churned'})
        st.bar_chart(tc, color=["#00d4ff"])

        # Months inactive vs Churn
        st.markdown("**Avg Months Inactive · Active vs Churned**")
        mi = df.groupby('Attrition_Flag')['Months_Inactive_12_mon'].mean().rename(
            index={'Existing Customer':'Active','Attrited Customer':'Churned'})
        st.bar_chart(mi, color=["#f87171"])

        # Revolving balance
        st.markdown("**Avg Revolving Balance · Active vs Churned**")
        rb = df.groupby('Attrition_Flag')['Total_Revolving_Bal'].mean().rename(
            index={'Existing Customer':'Active','Attrited Customer':'Churned'})
        st.bar_chart(rb, color=["#34d399"])

    with fa2:
        # Trans Amt vs Churn
        st.markdown("**Avg Transaction Amount · Active vs Churned**")
        ta = df.groupby('Attrition_Flag')['Total_Trans_Amt'].mean().rename(
            index={'Existing Customer':'Active','Attrited Customer':'Churned'})
        st.bar_chart(ta, color=["#818cf8"])

        # Contacts vs Churn
        st.markdown("**Avg Contacts Count · Active vs Churned**")
        cc = df.groupby('Attrition_Flag')['Contacts_Count_12_mon'].mean().rename(
            index={'Existing Customer':'Active','Attrited Customer':'Churned'})
        st.bar_chart(cc, color=["#fb923c"])

        # Credit Limit vs Churn
        st.markdown("**Avg Credit Limit · Active vs Churned**")
        cl = df.groupby('Attrition_Flag')['Credit_Limit'].mean().rename(
            index={'Existing Customer':'Active','Attrited Customer':'Churned'})
        st.bar_chart(cl, color=["#f472b6"])

    # Correlation table
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="sec-head">Feature Correlation with Churn</div>', unsafe_allow_html=True)
    num_feats = ['Customer_Age','Dependent_count','Months_on_book','Total_Relationship_Count',
                 'Months_Inactive_12_mon','Contacts_Count_12_mon','Credit_Limit',
                 'Total_Revolving_Bal','Avg_Open_To_Buy','Total_Amt_Chng_Q4_Q1',
                 'Total_Trans_Amt','Total_Trans_Ct','Total_Ct_Chng_Q4_Q1','Avg_Utilization_Ratio']

    df2 = df.copy()
    df2['Churn'] = (df2['Attrition_Flag']=='Attrited Customer').astype(int)
    corr = df2[num_feats + ['Churn']].corr()['Churn'].drop('Churn').sort_values()

    corr_df = pd.DataFrame({
        'Feature': corr.index,
        'Correlation': corr.values.round(3)
    })
    corr_df['Direction'] = corr_df['Correlation'].apply(lambda x: '🔴 Positive' if x>0 else '🟢 Negative')
    corr_df['Abs'] = corr_df['Correlation'].abs()
    corr_df = corr_df.sort_values('Abs',ascending=False).drop('Abs',axis=1).reset_index(drop=True)
    st.dataframe(corr_df, use_container_width=True, height=420)

# ══════════════════════════════════════════════════════════════════════════════
# TAB 4 – RAW DATA
# ══════════════════════════════════════════════════════════════════════════════
with tab4:
    st.markdown("<br>", unsafe_allow_html=True)

    # Filters
    fc1, fc2, fc3, fc4 = st.columns(4)
    with fc1:
        filter_att = st.selectbox("Attrition Filter",["All","Existing Customer","Attrited Customer"])
    with fc2:
        filter_card= st.selectbox("Card Category",["All","Blue","Silver","Gold","Platinum"])
    with fc3:
        filter_gen = st.selectbox("Gender",["All","M","F"])
    with fc4:
        n_rows = st.slider("Show rows", 10, 200, 50)

    filtered = df.copy()
    if filter_att != "All":   filtered = filtered[filtered['Attrition_Flag']==filter_att]
    if filter_card != "All":  filtered = filtered[filtered['Card_Category']==filter_card]
    if filter_gen != "All":   filtered = filtered[filtered['Gender']==filter_gen]

    st.markdown(f"""
    <div style="font-size:0.78rem;color:rgba(100,150,200,0.5);margin:0.5rem 0 0.8rem;letter-spacing:0.05em;">
        Showing {min(n_rows,len(filtered)):,} of {len(filtered):,} filtered records
    </div>""", unsafe_allow_html=True)

    display_cols = ['CLIENTNUM','Customer_Age','Gender','Education_Level','Income_Category',
                    'Card_Category','Attrition_Flag','Credit_Limit','Total_Trans_Amt',
                    'Total_Trans_Ct','Months_Inactive_12_mon','Avg_Utilization_Ratio']

    def color_attrition(val):
        if val == 'Attrited Customer':  return 'color:#ff5060;font-weight:600'
        if val == 'Existing Customer':  return 'color:#00dd80'
        return ''

    try:
        styled = filtered[display_cols].head(n_rows).style.map(color_attrition, subset=['Attrition_Flag'])
    except AttributeError:
        styled = filtered[display_cols].head(n_rows).style.applymap(color_attrition, subset=['Attrition_Flag'])
    st.dataframe(styled, use_container_width=True, height=450)

    # Summary stats
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="sec-head">Statistical Summary</div>', unsafe_allow_html=True)
    num_summary = ['Customer_Age','Credit_Limit','Total_Revolving_Bal','Total_Trans_Amt',
                   'Total_Trans_Ct','Avg_Utilization_Ratio','Months_Inactive_12_mon']
    st.dataframe(filtered[num_summary].describe().round(2), use_container_width=True)

# ══════════════════════════════════════════════════════════════════════════════
# TAB 5 – ABOUT
# ══════════════════════════════════════════════════════════════════════════════
with tab5:
    st.markdown("<br>", unsafe_allow_html=True)

    ab1, ab2 = st.columns([1.1, 0.9], gap="large")

    with ab1:
        st.markdown("""
        <div style="background:linear-gradient(135deg,rgba(10,22,42,0.8),rgba(7,15,30,0.9));
                    border:1px solid rgba(0,212,255,0.1);border-radius:18px;padding:2rem 2.2rem;margin-bottom:1.2rem;">
            <div style="font-family:'Syne',sans-serif;font-size:1.1rem;font-weight:700;
                        color:#00d4ff;letter-spacing:0.05em;margin-bottom:1rem;">About This Project</div>
            <div style="font-size:0.88rem;color:rgba(160,200,240,0.7);line-height:1.9;">
                <b style="color:rgba(220,240,255,0.9);">ChurnLens</b> is a machine learning web application that
                predicts whether a bank customer is likely to churn (close their account) using a
                <b style="color:rgba(220,240,255,0.9);">Naive Bayes classifier</b> trained on the
                BankChurners dataset with <b style="color:rgba(220,240,255,0.9);">10,127 customer records</b>
                and <b style="color:rgba(220,240,255,0.9);">19 features</b>.<br><br>
                The app features real-time churn prediction, confidence scoring, risk signal detection,
                actionable business recommendations, and a full EDA dashboard for data exploration.
            </div>
        </div>

        <div style="background:linear-gradient(135deg,rgba(10,22,42,0.8),rgba(7,15,30,0.9));
                    border:1px solid rgba(99,102,241,0.12);border-radius:18px;padding:2rem 2.2rem;">
            <div style="font-family:'Syne',sans-serif;font-size:1.1rem;font-weight:700;
                        color:#818cf8;letter-spacing:0.05em;margin-bottom:1rem;">Tech Stack</div>
            <div style="display:grid;grid-template-columns:1fr 1fr;gap:0.6rem;">
        """ + "".join([f"""
                <div style="background:rgba(99,102,241,0.07);border:1px solid rgba(99,102,241,0.15);
                            border-radius:10px;padding:0.6rem 1rem;font-size:0.82rem;color:rgba(180,210,250,0.75);">
                    {icon} {name}
                </div>""" for icon, name in [
            ("🐍","Python 3.x"),("🌊","Streamlit"),("🧠","Scikit-learn"),
            ("🐼","Pandas"),("🔢","NumPy"),("📊","Matplotlib"),
            ("💾","Pickle"),("📈","Naive Bayes"),
        ]]) + """
            </div>
        </div>
        """, unsafe_allow_html=True)

    with ab2:
        st.markdown("""
        <div style="background:linear-gradient(135deg,rgba(0,212,255,0.05),rgba(99,102,241,0.08));
                    border:1.5px solid rgba(0,212,255,0.2);border-radius:18px;
                    padding:2.5rem 2rem;text-align:center;margin-bottom:1.2rem;">
            <div style="font-size:3.5rem;margin-bottom:0.8rem;">👨‍💻</div>
            <div style="font-size:0.72rem;color:rgba(0,212,255,0.5);letter-spacing:0.18em;
                        text-transform:uppercase;margin-bottom:0.5rem;">Created by</div>
            <div style="font-family:'Syne',sans-serif;font-size:2rem;font-weight:800;
                        background:linear-gradient(90deg,#00d4ff,#818cf8);
                        -webkit-background-clip:text;-webkit-text-fill-color:transparent;
                        background-clip:text;margin-bottom:0.3rem;">
                RAHUL THAKUR
            </div>
            <div style="font-size:0.82rem;color:rgba(140,180,220,0.55);margin-bottom:1.5rem;">
                Data Science · ML Engineering
            </div>
            <div style="display:flex;justify-content:center;gap:0.6rem;flex-wrap:wrap;">
                <span style="background:rgba(0,212,255,0.1);border:1px solid rgba(0,212,255,0.2);
                             border-radius:50px;padding:0.25rem 0.8rem;font-size:0.72rem;color:#00d4ff;">
                    Machine Learning
                </span>
                <span style="background:rgba(99,102,241,0.1);border:1px solid rgba(99,102,241,0.2);
                             border-radius:50px;padding:0.25rem 0.8rem;font-size:0.72rem;color:#818cf8;">
                    Data Analysis
                </span>
                <span style="background:rgba(52,211,153,0.1);border:1px solid rgba(52,211,153,0.2);
                             border-radius:50px;padding:0.25rem 0.8rem;font-size:0.72rem;color:#34d399;">
                    Streamlit Apps
                </span>
            </div>
        </div>

        <div style="background:linear-gradient(135deg,rgba(10,22,42,0.8),rgba(7,15,30,0.9));
                    border:1px solid rgba(0,212,255,0.08);border-radius:18px;padding:1.8rem 2rem;">
            <div style="font-family:'Syne',sans-serif;font-size:1rem;font-weight:700;
                        color:#00d4ff;margin-bottom:1rem;">Dataset Info</div>
            <div style="font-size:0.83rem;color:rgba(150,190,235,0.65);line-height:2.1;">
                📂 Source: BankChurners Dataset<br>
                🧾 Records: 10,127 customers<br>
                🔢 Features: 19 input features<br>
                🎯 Target: Attrition_Flag (binary)<br>
                ⚖️ Class ratio: 84% Active · 16% Churned<br>
                🧠 Model: Gaussian Naive Bayes
            </div>
        </div>
        """, unsafe_allow_html=True)

# ─── FOOTER ─────────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer">
    Built with ❤️ by <span>RAHUL THAKUR</span>
    <span class="dot">·</span>
    ChurnLens v2.0
    <span class="dot">·</span>
    Naive Bayes Classifier
    <span class="dot">·</span>
    10,127 Customers · 19 Features
</div>
""", unsafe_allow_html=True)