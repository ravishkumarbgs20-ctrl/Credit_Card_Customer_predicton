import streamlit as st
import joblib
import numpy as np
import warnings
warnings.filterwarnings("ignore")

# ─── Page Config ────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ChurnRadar · Credit Card Intelligence",
    page_icon="🔮",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─── Load Model ─────────────────────────────────────────────────────────────
@st.cache_resource
def load_model():
    return joblib.load("naive.pkl")

model = load_model()

# ─── Global CSS ─────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Space+Grotesk:wght@400;600;700&display=swap');

/* ── Base ── */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    background: #090c14;
    color: #e8eaf0;
}
.stApp { background: #090c14; }
.block-container { padding: 0 !important; max-width: 100% !important; }

/* ── Hero Banner ── */
.hero {
    background: linear-gradient(135deg, #0d1321 0%, #0f1f3d 50%, #091428 100%);
    border-bottom: 1px solid rgba(99,179,237,0.15);
    padding: 3.5rem 4rem 2.8rem;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: '';
    position: absolute; inset: 0;
    background: radial-gradient(ellipse 60% 80% at 80% 50%, rgba(56,189,248,0.07) 0%, transparent 70%);
    pointer-events: none;
}
.hero-eyebrow {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 0.72rem; font-weight: 600; letter-spacing: 0.18em;
    text-transform: uppercase; color: #38bdf8;
    margin-bottom: 0.65rem;
}
.hero-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(2rem, 3.5vw, 3.2rem);
    font-weight: 700; line-height: 1.1;
    background: linear-gradient(100deg, #e2e8f0 30%, #38bdf8 90%);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    background-clip: text; margin-bottom: 0.9rem;
}
.hero-sub {
    font-size: 1rem; color: #94a3b8; font-weight: 400; max-width: 520px;
}
.hero-stats {
    display: flex; gap: 2.5rem; margin-top: 2rem;
}
.stat { display: flex; flex-direction: column; gap: 2px; }
.stat-val {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.5rem; font-weight: 700; color: #f1f5f9;
}
.stat-lbl { font-size: 0.72rem; color: #64748b; letter-spacing: 0.05em; text-transform: uppercase; }
.stat-div { width: 1px; background: rgba(148,163,184,0.15); }

/* ── Main Layout ── */
.main-grid {
    display: grid;
    grid-template-columns: 1fr 400px;
    gap: 0;
    min-height: calc(100vh - 200px);
}
.form-panel {
    padding: 2.5rem 4rem;
    border-right: 1px solid rgba(99,179,237,0.08);
}
.result-panel {
    padding: 2.5rem 2rem;
    background: rgba(15,31,61,0.4);
    position: sticky; top: 0; height: fit-content;
}

/* ── Section Header ── */
.section-header {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 0.65rem; font-weight: 600; letter-spacing: 0.2em;
    text-transform: uppercase; color: #38bdf8;
    padding-bottom: 0.5rem;
    border-bottom: 1px solid rgba(56,189,248,0.2);
    margin-bottom: 1.2rem; margin-top: 2rem;
}
.section-header:first-child { margin-top: 0; }

/* ── Field Groups ── */
.field-row { display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; }
.field-row-3 { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 1rem; }

/* ── Streamlit widget overrides ── */
div[data-testid="stNumberInput"] label,
div[data-testid="stSelectbox"] label,
div[data-testid="stSlider"] label,
div[data-testid="stRadio"] label {
    font-size: 0.76rem !important;
    font-weight: 500 !important;
    color: #94a3b8 !important;
    letter-spacing: 0.03em !important;
    text-transform: uppercase !important;
}
div[data-testid="stNumberInput"] input {
    background: rgba(30,41,59,0.8) !important;
    border: 1px solid rgba(99,179,237,0.15) !important;
    border-radius: 8px !important;
    color: #f1f5f9 !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-size: 0.95rem !important;
}
div[data-testid="stNumberInput"] input:focus {
    border-color: rgba(56,189,248,0.5) !important;
    box-shadow: 0 0 0 2px rgba(56,189,248,0.1) !important;
}
div[data-testid="stSelectbox"] > div > div {
    background: rgba(30,41,59,0.8) !important;
    border: 1px solid rgba(99,179,237,0.15) !important;
    border-radius: 8px !important;
    color: #f1f5f9 !important;
}
div[data-testid="stSlider"] .stSlider > div {
    color: #38bdf8 !important;
}
div[data-testid="stRadio"] > div { gap: 0.5rem !important; }
div[data-testid="stRadio"] label {
    text-transform: none !important;
    letter-spacing: 0 !important;
    font-size: 0.85rem !important;
    color: #cbd5e1 !important;
}

/* ── Button ── */
div[data-testid="stButton"] button {
    background: linear-gradient(135deg, #0ea5e9 0%, #2563eb 100%) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.75rem 2.5rem !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    letter-spacing: 0.04em !important;
    width: 100% !important;
    margin-top: 1rem !important;
    transition: all 0.2s ease !important;
    box-shadow: 0 4px 20px rgba(14,165,233,0.25) !important;
}
div[data-testid="stButton"] button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 28px rgba(14,165,233,0.4) !important;
}

/* ── Result Cards ── */
.result-card {
    border-radius: 16px;
    padding: 1.8rem;
    margin-bottom: 1rem;
    position: relative;
    overflow: hidden;
}
.result-card.stay {
    background: linear-gradient(135deg, rgba(16,185,129,0.12) 0%, rgba(5,150,105,0.06) 100%);
    border: 1px solid rgba(16,185,129,0.25);
}
.result-card.churn {
    background: linear-gradient(135deg, rgba(239,68,68,0.12) 0%, rgba(185,28,28,0.06) 100%);
    border: 1px solid rgba(239,68,68,0.25);
}
.result-label {
    font-size: 0.65rem; font-weight: 600; letter-spacing: 0.18em;
    text-transform: uppercase; margin-bottom: 0.4rem;
}
.result-label.stay { color: #10b981; }
.result-label.churn { color: #ef4444; }
.result-verdict {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.7rem; font-weight: 700; line-height: 1.2;
    margin-bottom: 0.5rem;
}
.result-sub { font-size: 0.85rem; color: #94a3b8; line-height: 1.5; }

/* ── Probability Bar ── */
.prob-bar-container { margin-top: 1.5rem; }
.prob-row { display: flex; justify-content: space-between; margin-bottom: 0.4rem; }
.prob-label { font-size: 0.75rem; color: #64748b; }
.prob-val { font-size: 0.75rem; font-weight: 600; font-family: 'Space Grotesk', sans-serif; }
.bar-track {
    height: 6px; background: rgba(255,255,255,0.06);
    border-radius: 99px; overflow: hidden; margin-bottom: 0.8rem;
}
.bar-fill-stay { height: 100%; background: #10b981; border-radius: 99px; }
.bar-fill-churn { height: 100%; background: #ef4444; border-radius: 99px; }

/* ── Risk Gauge Label ── */
.gauge-label {
    font-size: 0.65rem; letter-spacing: 0.15em; text-transform: uppercase;
    color: #64748b; margin-bottom: 0.3rem;
}

/* ── Feature card ── */
.feature-pill {
    display: inline-block;
    background: rgba(56,189,248,0.08);
    border: 1px solid rgba(56,189,248,0.15);
    border-radius: 6px;
    padding: 0.2rem 0.6rem;
    font-size: 0.72rem;
    color: #7dd3fc;
    margin: 0.15rem;
    font-family: 'Space Grotesk', sans-serif;
}

/* ── Model info card ── */
.model-info {
    background: rgba(30,41,59,0.5);
    border: 1px solid rgba(99,179,237,0.1);
    border-radius: 12px;
    padding: 1.2rem 1.5rem;
    margin-top: 1.5rem;
}
.model-info-row {
    display: flex; justify-content: space-between; align-items: center;
    padding: 0.35rem 0;
    border-bottom: 1px solid rgba(99,179,237,0.06);
    font-size: 0.8rem;
}
.model-info-row:last-child { border-bottom: none; padding-bottom: 0; }
.model-info-key { color: #64748b; }
.model-info-val {
    font-family: 'Space Grotesk', sans-serif;
    color: #cbd5e1; font-weight: 500;
}

.empty-state {
    text-align: center; padding: 3rem 1rem;
    color: #334155;
}
.empty-icon { font-size: 3rem; margin-bottom: 1rem; opacity: 0.4; }
.empty-text { font-size: 0.85rem; line-height: 1.6; }

/* ── Divider ── */
hr.cinematic { border: none; border-top: 1px solid rgba(99,179,237,0.08); margin: 0; }
</style>
""", unsafe_allow_html=True)


# ─── Hero ───────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <div class="hero-eyebrow">Gaussian Naive Bayes · Binary Classification</div>
  <div class="hero-title">ChurnRadar<br>Credit Card Intelligence</div>
  <div class="hero-sub">Predict customer attrition risk from behavioral and demographic signals. Fill in the customer profile and run the model.</div>
  <div class="hero-stats">
    <div class="stat">
      <span class="stat-val">8,101</span>
      <span class="stat-lbl">Training Samples</span>
    </div>
    <div class="stat-div"></div>
    <div class="stat">
      <span class="stat-val">35</span>
      <span class="stat-lbl">Features</span>
    </div>
    <div class="stat-div"></div>
    <div class="stat">
      <span class="stat-val">16.0%</span>
      <span class="stat-lbl">Churn Base Rate</span>
    </div>
    <div class="stat-div"></div>
    <div class="stat">
      <span class="stat-val">2</span>
      <span class="stat-lbl">Classes</span>
    </div>
  </div>
</div>
<hr class="cinematic">
""", unsafe_allow_html=True)


# ─── Layout Columns ──────────────────────────────────────────────────────────
form_col, result_col = st.columns([3, 1.4], gap="large")

with form_col:
    st.markdown('<div style="padding: 2.5rem 2rem 2.5rem 2rem;">', unsafe_allow_html=True)

    # ── Section: Identity ────────────────────────────────────────────────────
    st.markdown('<div class="section-header">Customer Identity</div>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        client_num = st.number_input("Client Number", value=768805383, step=1, format="%d")
    with c2:
        gender = st.selectbox("Gender", ["Male", "Female"])
    with c3:
        age = st.number_input("Customer Age", min_value=18, max_value=100, value=45)

    c1, c2, c3 = st.columns(3)
    with c1:
        dep_count = st.number_input("Dependent Count", min_value=0, max_value=10, value=3)
    with c2:
        education = st.selectbox("Education Level", [
            "Graduate", "High School", "Unknown", "Uneducated",
            "College", "Post-Graduate", "Doctorate"
        ])
    with c3:
        marital = st.selectbox("Marital Status", ["Married", "Single", "Unknown"])

    c1, c2 = st.columns(2)
    with c1:
        income = st.selectbox("Income Category", [
            "Less than $40K", "$40K - $60K", "$60K - $80K",
            "$80K - $120K", "$120K +", "Unknown"
        ])
    with c2:
        card = st.selectbox("Card Category", ["Blue", "Silver", "Gold", "Platinum"])

    # ── Section: Account History ─────────────────────────────────────────────
    st.markdown('<div class="section-header">Account History</div>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        months_book = st.number_input("Months on Book", min_value=0, max_value=60, value=36)
    with c2:
        rel_count = st.number_input("Total Relationships", min_value=1, max_value=10, value=4)
    with c3:
        months_inactive = st.number_input("Months Inactive (12 mon)", min_value=0, max_value=12, value=2)

    c1, c2 = st.columns(2)
    with c1:
        contacts = st.number_input("Contacts Count (12 mon)", min_value=0, max_value=10, value=3)
    with c2:
        credit_limit = st.number_input("Credit Limit ($)", min_value=0.0, value=12691.0, format="%.2f")

    # ── Section: Transaction Behavior ────────────────────────────────────────
    st.markdown('<div class="section-header">Transaction Behavior</div>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        revolving_bal = st.number_input("Total Revolving Balance ($)", min_value=0, value=777)
    with c2:
        avg_open_buy = st.number_input("Avg Open to Buy ($)", min_value=0.0, value=11914.0)
    with c3:
        total_trans_amt = st.number_input("Total Transaction Amount ($)", min_value=0, value=4776)

    c1, c2, c3 = st.columns(3)
    with c1:
        total_trans_ct = st.number_input("Total Transaction Count", min_value=0, value=55)
    with c2:
        total_amt_chng = st.number_input("Total Amt Change Q4→Q1", min_value=0.0, value=1.376, format="%.4f")
    with c3:
        total_ct_chng = st.number_input("Total Ct Change Q4→Q1", min_value=0.0, value=0.714, format="%.4f")

    c1, c2 = st.columns(2)
    with c1:
        avg_util = st.number_input("Avg Utilization Ratio", min_value=0.0, max_value=1.0, value=0.061, format="%.4f")
    with c2:
        st.markdown("<br>", unsafe_allow_html=True)

    # ── Section: Naive Bayes Classifier Scores ───────────────────────────────
    st.markdown('<div class="section-header">Naive Bayes Classifier Scores (Pre-computed)</div>', unsafe_allow_html=True)
    st.caption("These are output probabilities from a preliminary NB classifier used as engineered features.")
    c1, c2 = st.columns(2)
    with c1:
        nb1 = st.number_input("NB Score (Class 1)", min_value=0.0, max_value=1.0, value=0.000093, format="%.6f")
    with c2:
        nb2 = st.number_input("NB Score (Class 2)", min_value=0.0, max_value=1.0, value=0.999054, format="%.6f")

    st.markdown("</div>", unsafe_allow_html=True)

    # ── Predict Button ───────────────────────────────────────────────────────
    _, btn_col, _ = st.columns([1, 2, 1])
    with btn_col:
        predict_clicked = st.button("⚡  Run Churn Prediction", use_container_width=True)


# ─── Result Panel ────────────────────────────────────────────────────────────
with result_col:
    st.markdown('<div style="padding: 2.5rem 1.5rem 2.5rem 0.5rem;">', unsafe_allow_html=True)
    st.markdown('<div class="section-header" style="margin-top:0">Prediction Output</div>', unsafe_allow_html=True)

    if predict_clicked:
        # ── Build feature vector ─────────────────────────────────────────────
        gender_m = 1 if gender == "Male" else 0

        edu_doctorate = 1 if education == "Doctorate" else 0
        edu_graduate  = 1 if education == "Graduate"  else 0
        edu_highschool= 1 if education == "High School" else 0
        edu_postgrad  = 1 if education == "Post-Graduate" else 0
        edu_uneducated= 1 if education == "Uneducated" else 0
        edu_unknown   = 1 if education == "Unknown"    else 0

        mar_married = 1 if marital == "Married" else 0
        mar_single  = 1 if marital == "Single"  else 0
        mar_unknown = 1 if marital == "Unknown" else 0

        inc_40_60  = 1 if income == "$40K - $60K"   else 0
        inc_60_80  = 1 if income == "$60K - $80K"   else 0
        inc_80_120 = 1 if income == "$80K - $120K"  else 0
        inc_lt40   = 1 if income == "Less than $40K" else 0
        inc_unk    = 1 if income == "Unknown"        else 0

        card_gold     = 1 if card == "Gold"     else 0
        card_platinum = 1 if card == "Platinum" else 0
        card_silver   = 1 if card == "Silver"   else 0

        features = np.array([[
            client_num, age, dep_count, months_book, rel_count,
            months_inactive, contacts, credit_limit, revolving_bal,
            avg_open_buy, total_amt_chng, total_trans_amt, total_trans_ct,
            total_ct_chng, avg_util,
            nb1, nb2,
            gender_m,
            edu_doctorate, edu_graduate, edu_highschool, edu_postgrad,
            edu_uneducated, edu_unknown,
            mar_married, mar_single, mar_unknown,
            inc_40_60, inc_60_80, inc_80_120, inc_lt40, inc_unk,
            card_gold, card_platinum, card_silver
        ]])

        pred = model.predict(features)[0]
        proba = model.predict_proba(features)[0]
        stay_prob  = proba[0]
        churn_prob = proba[1]

        if pred == 0:
            st.markdown(f"""
            <div class="result-card stay">
              <div class="result-label stay">Prediction</div>
              <div class="result-verdict" style="color:#10b981;">✓ Retained</div>
              <div class="result-sub">This customer is likely to remain active based on their behavioral profile.</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="result-card churn">
              <div class="result-label churn">Prediction</div>
              <div class="result-verdict" style="color:#ef4444;">⚠ At Risk</div>
              <div class="result-sub">This customer shows attrition signals. Proactive intervention is recommended.</div>
            </div>
            """, unsafe_allow_html=True)

        # Probability bars
        st.markdown(f"""
        <div class="prob-bar-container">
          <div class="prob-row">
            <span class="prob-label">RETAINED</span>
            <span class="prob-val" style="color:#10b981">{stay_prob*100:.1f}%</span>
          </div>
          <div class="bar-track">
            <div class="bar-fill-stay" style="width:{stay_prob*100:.1f}%"></div>
          </div>
          <div class="prob-row">
            <span class="prob-label">CHURNED</span>
            <span class="prob-val" style="color:#ef4444">{churn_prob*100:.1f}%</span>
          </div>
          <div class="bar-track">
            <div class="bar-fill-churn" style="width:{churn_prob*100:.1f}%"></div>
          </div>
        </div>
        """, unsafe_allow_html=True)

        # Risk level
        risk_level = "Low" if churn_prob < 0.3 else ("Medium" if churn_prob < 0.6 else "High")
        risk_color = "#10b981" if churn_prob < 0.3 else ("#f59e0b" if churn_prob < 0.6 else "#ef4444")
        st.markdown(f"""
        <div style="margin-top:1.2rem; padding:1rem 1.2rem; background:rgba(30,41,59,0.5);
                    border:1px solid rgba(99,179,237,0.1); border-radius:10px;">
          <div class="gauge-label">Attrition Risk Level</div>
          <div style="font-family:'Space Grotesk',sans-serif; font-size:1.4rem;
                      font-weight:700; color:{risk_color};">{risk_level}</div>
        </div>
        """, unsafe_allow_html=True)

    else:
        st.markdown("""
        <div class="empty-state">
          <div class="empty-icon">🔮</div>
          <div class="empty-text">Fill in the customer profile on the left and click <strong>Run Churn Prediction</strong> to see the model output here.</div>
        </div>
        """, unsafe_allow_html=True)

    # ── Model Info Card ──────────────────────────────────────────────────────
    st.markdown("""
    <div class="model-info">
      <div style="font-size:0.65rem;letter-spacing:0.15em;text-transform:uppercase;color:#38bdf8;margin-bottom:0.8rem;font-weight:600;">Model Details</div>
      <div class="model-info-row">
        <span class="model-info-key">Algorithm</span>
        <span class="model-info-val">Gaussian Naive Bayes</span>
      </div>
      <div class="model-info-row">
        <span class="model-info-key">Training samples</span>
        <span class="model-info-val">8,101</span>
      </div>
      <div class="model-info-row">
        <span class="model-info-key">Churn rate</span>
        <span class="model-info-val">16.0%</span>
      </div>
      <div class="model-info-row">
        <span class="model-info-key">Features used</span>
        <span class="model-info-val">35</span>
      </div>
      <div class="model-info-row">
        <span class="model-info-key">Var smoothing</span>
        <span class="model-info-val">1e-9</span>
      </div>
      <div class="model-info-row">
        <span class="model-info-key">Classes</span>
        <span class="model-info-val">0 = Stay · 1 = Churn</span>
      </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)