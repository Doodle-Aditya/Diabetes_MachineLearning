import streamlit as st
import pickle
import numpy as np

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="DiabetIQ · Prediction Engine",
    page_icon="🩺",
    layout="centered",
)

# ── Global CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:wght@300;400;500&display=swap');

/* ── Reset & base ── */
html, body, [class*="css"] {
    font-family: 'DM Mono', monospace;
    background-color: #080d14;
    color: #c8d6e5;
}

/* ── Page background ── */
.stApp {
    background: radial-gradient(ellipse 80% 50% at 50% -10%,
        rgba(0,200,180,0.12) 0%, transparent 60%),
        #080d14;
    min-height: 100vh;
}

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding-top: 2.5rem; padding-bottom: 3rem; max-width: 720px; }

/* ── Hero header ── */
.hero {
    text-align: center;
    margin-bottom: 2.5rem;
}
.hero .badge {
    display: inline-block;
    font-family: 'DM Mono', monospace;
    font-size: 0.68rem;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: #00c8b4;
    border: 1px solid rgba(0,200,180,0.35);
    padding: 4px 14px;
    border-radius: 999px;
    margin-bottom: 1rem;
    background: rgba(0,200,180,0.06);
}
.hero h1 {
    font-family: 'Syne', sans-serif;
    font-size: 3rem;
    font-weight: 800;
    letter-spacing: -0.03em;
    line-height: 1.1;
    color: #eaf2ff;
    margin: 0 0 0.5rem;
}
.hero h1 span { color: #00c8b4; }
.hero p {
    font-size: 0.82rem;
    letter-spacing: 0.05em;
    color: #5a7a9a;
    margin: 0;
}

/* ── Section label ── */
.section-label {
    font-size: 0.65rem;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: #00c8b4;
    margin-bottom: 0.75rem;
    margin-top: 1.8rem;
    display: flex;
    align-items: center;
    gap: 8px;
}
.section-label::after {
    content: '';
    flex: 1;
    height: 1px;
    background: rgba(0,200,180,0.2);
}

/* ── Input card ── */
.input-card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 16px;
    padding: 1.4rem 1.6rem;
    margin-bottom: 1rem;
    backdrop-filter: blur(8px);
    transition: border-color 0.2s;
}
.input-card:hover { border-color: rgba(0,200,180,0.2); }

/* ── Input labels ── */
.stNumberInput label, .stSlider label {
    font-size: 0.72rem !important;
    letter-spacing: 0.1em !important;
    text-transform: uppercase !important;
    color: #5a7a9a !important;
}

/* ── Number input box ── */
.stNumberInput input {
    background: rgba(255,255,255,0.04) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 10px !important;
    color: #eaf2ff !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 1rem !important;
    padding: 0.55rem 0.9rem !important;
    transition: border-color 0.2s, box-shadow 0.2s !important;
}
.stNumberInput input:focus {
    border-color: #00c8b4 !important;
    box-shadow: 0 0 0 3px rgba(0,200,180,0.15) !important;
    outline: none !important;
}

/* ── Predict button ── */
.stButton > button {
    width: 100% !important;
    background: linear-gradient(135deg, #00c8b4 0%, #0097a7 100%) !important;
    color: #080d14 !important;
    font-family: 'Syne', sans-serif !important;
    font-size: 0.95rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.06em !important;
    text-transform: uppercase !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 0.8rem 2rem !important;
    margin-top: 1.2rem !important;
    cursor: pointer !important;
    transition: opacity 0.2s, transform 0.15s, box-shadow 0.2s !important;
    box-shadow: 0 4px 24px rgba(0,200,180,0.25) !important;
}
.stButton > button:hover {
    opacity: 0.9 !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 8px 32px rgba(0,200,180,0.35) !important;
}
.stButton > button:active { transform: translateY(0) !important; }

/* ── Result cards ── */
.result-positive {
    background: linear-gradient(135deg,
        rgba(255,79,79,0.12) 0%, rgba(200,30,60,0.08) 100%);
    border: 1px solid rgba(255,79,79,0.35);
    border-radius: 16px;
    padding: 1.8rem 2rem;
    text-align: center;
    animation: fadeUp 0.4s ease;
}
.result-negative {
    background: linear-gradient(135deg,
        rgba(0,200,180,0.12) 0%, rgba(0,150,136,0.08) 100%);
    border: 1px solid rgba(0,200,180,0.35);
    border-radius: 16px;
    padding: 1.8rem 2rem;
    text-align: center;
    animation: fadeUp 0.4s ease;
}
.result-icon { font-size: 2.8rem; margin-bottom: 0.5rem; }
.result-title {
    font-family: 'Syne', sans-serif;
    font-size: 1.7rem;
    font-weight: 800;
    letter-spacing: -0.02em;
    margin: 0 0 0.3rem;
}
.result-positive .result-title { color: #ff6b6b; }
.result-negative .result-title { color: #00c8b4; }
.result-sub {
    font-size: 0.75rem;
    letter-spacing: 0.1em;
    color: #5a7a9a;
    text-transform: uppercase;
}

/* ── Divider ── */
.divider {
    height: 1px;
    background: rgba(255,255,255,0.05);
    margin: 2rem 0;
}

/* ── Stat chips (summary row) ── */
.stat-row {
    display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 1.2rem;
}
.stat-chip {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 8px;
    padding: 6px 14px;
    font-size: 0.72rem;
    letter-spacing: 0.06em;
    color: #7a99b8;
    display: flex; align-items: center; gap: 6px;
}
.stat-chip .val { color: #eaf2ff; font-weight: 500; }

/* ── Footer note ── */
.footer-note {
    text-align: center;
    font-size: 0.65rem;
    color: #2a3a4a;
    letter-spacing: 0.08em;
    margin-top: 3rem;
    text-transform: uppercase;
}

@keyframes fadeUp {
    from { opacity: 0; transform: translateY(12px); }
    to   { opacity: 1; transform: translateY(0); }
}
</style>
""", unsafe_allow_html=True)

# ── Load model ────────────────────────────────────────────────────────────────
@st.cache_resource
def load_model():
    return pickle.load(open("model.pkl", "rb"))

model = load_model()

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="badge">🩺 &nbsp; Clinical AI · v2.0</div>
    <h1>Diabet<span>IQ</span></h1>
    <p>// PIMA Diabetes Risk Prediction Engine</p>
</div>
""", unsafe_allow_html=True)

# ── Section: Demographics ─────────────────────────────────────────────────────
st.markdown('<div class="section-label">01 · Demographics</div>', unsafe_allow_html=True)
with st.container():
    st.markdown('<div class="input-card">', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        age = st.number_input("Age (years)", min_value=1, max_value=120, value=30)
    with c2:
        preg = st.number_input("Pregnancies", min_value=0, max_value=20, value=1)
    st.markdown('</div>', unsafe_allow_html=True)

# ── Section: Blood Metrics ────────────────────────────────────────────────────
st.markdown('<div class="section-label">02 · Blood Metrics</div>', unsafe_allow_html=True)
with st.container():
    st.markdown('<div class="input-card">', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        glucose = st.number_input("Glucose (mg/dL)", min_value=0, max_value=300, value=120)
    with c2:
        insulin = st.number_input("Insulin (μU/mL)", min_value=0, max_value=900, value=80)
    st.markdown('</div>', unsafe_allow_html=True)

# ── Section: Physical Measurements ───────────────────────────────────────────
st.markdown('<div class="section-label">03 · Physical Measurements</div>', unsafe_allow_html=True)
with st.container():
    st.markdown('<div class="input-card">', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        bp = st.number_input("Blood Pressure (mmHg)", min_value=0, max_value=200, value=70)
    with c2:
        skin = st.number_input("Skin Thickness (mm)", min_value=0, max_value=100, value=20)
    with c3:
        bmi = st.number_input("BMI", min_value=0.0, max_value=70.0, value=25.0, step=0.1)
    st.markdown('</div>', unsafe_allow_html=True)

# ── Section: Genetic Factor ───────────────────────────────────────────────────
st.markdown('<div class="section-label">04 · Genetic Factor</div>', unsafe_allow_html=True)
with st.container():
    st.markdown('<div class="input-card">', unsafe_allow_html=True)
    dpf = st.number_input(
        "Diabetes Pedigree Function",
        min_value=0.0, max_value=3.0, value=0.47, step=0.01,
        help="Scores the likelihood of diabetes based on family history."
    )
    st.markdown('</div>', unsafe_allow_html=True)

# ── Summary chips ─────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="stat-row">
  <div class="stat-chip">Age <span class="val">{age} yr</span></div>
  <div class="stat-chip">BMI <span class="val">{bmi:.1f}</span></div>
  <div class="stat-chip">Glucose <span class="val">{glucose} mg/dL</span></div>
  <div class="stat-chip">BP <span class="val">{bp} mmHg</span></div>
  <div class="stat-chip">Insulin <span class="val">{insulin} μU/mL</span></div>
</div>
""", unsafe_allow_html=True)

# ── Predict ───────────────────────────────────────────────────────────────────
if st.button("⚡  Run Prediction"):
    data = np.array([[preg, glucose, bp, skin, insulin, bmi, dpf, age]])
    prediction = model.predict(data)

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    if prediction[0] == 1:
        st.markdown("""
        <div class="result-positive">
            <div class="result-icon">⚠️</div>
            <div class="result-title">High Risk Detected</div>
            <div class="result-sub">Model indicates diabetic profile — consult a physician</div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="result-negative">
            <div class="result-icon">✅</div>
            <div class="result-title">Low Risk</div>
            <div class="result-sub">No diabetic indicators found — maintain healthy habits</div>
        </div>
        """, unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer-note">
    For informational purposes only · Not a substitute for medical advice
</div>
""", unsafe_allow_html=True) 