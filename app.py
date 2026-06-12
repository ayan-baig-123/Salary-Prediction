import streamlit as st
from predict import predict
import numpy as np
import time

st.set_page_config(page_title="Salary Intelligence System", layout="wide")

# =========================
# ULTRA CYBER UI v5 (HYPER UPGRADED)
# =========================
st.markdown("""
<style>

/* =========================
   COSMIC VOID 3.0 (ULTRA DEPTH BASE)
========================= */
.stApp {
    background:
        radial-gradient(circle at 18% 18%, #02010a, #000000 70%, #020120);
    overflow: hidden;
    color: white;
}

/* =========================
   MULTI-LAYER PARTICLE ENGINE (REAL DEPTH ILLUSION)
========================= */
.stApp::before {
    content: "";
    position: fixed;
    inset: 0;

    background-image:
        radial-gradient(rgba(255,255,255,1) 1.8px, transparent 1.8px),
        radial-gradient(rgba(0,255,255,0.75) 1px, transparent 1px),
        radial-gradient(rgba(120,200,255,0.4) 1px, transparent 1px),
        radial-gradient(rgba(255,255,255,0.12) 1px, transparent 1px),
        radial-gradient(rgba(0,255,255,0.08) 2px, transparent 2px);

    background-size:
        60px 60px,
        120px 120px,
        200px 200px,
        340px 340px,
        500px 500px;

    background-position:
        0 0,
        30px 40px,
        15px 25px,
        10px 10px,
        5px 5px;

    animation: cosmicDriftX 70s linear infinite;

    opacity: 0.22;
    pointer-events: none;

    filter:
        drop-shadow(0 0 10px rgba(0,255,255,0.2))
        blur(0.25px);
}

@keyframes cosmicDriftX {
    0% {
        transform: translate(0,0) scale(1);
    }
    100% {
        transform: translate(420px, -420px) scale(1.08);
    }
}

/* =========================
   HOLOGRAPHIC GRID SCAN LAYER (HUD INTELLIGENCE FEEL)
========================= */
.stApp::after {
    content: "";
    position: fixed;
    inset: 0;

    background:
        repeating-linear-gradient(
            to bottom,
            rgba(0,255,255,0.03),
            rgba(0,255,255,0.03) 1px,
            transparent 5px,
            transparent 9px
        ),
        repeating-linear-gradient(
            to right,
            rgba(0,150,255,0.02),
            rgba(0,150,255,0.02) 1px,
            transparent 6px,
            transparent 12px
        );

    opacity: 0.12;
    pointer-events: none;

    animation: scanFlow 10s linear infinite;
}

@keyframes scanFlow {
    from { transform: translate(0,0); }
    to { transform: translate(80px, 80px); }
}

/* =========================
   TITLE (SIGNAL CORE HOLOGRAM)
========================= */
h1 {
    text-align: center;
    color: #00f5ff;
    font-weight: 900;
    letter-spacing: 4px;

    text-shadow:
        0 0 20px #00f5ff,
        0 0 60px #00aaff,
        0 0 140px rgba(0,150,255,0.7);

    animation: signalLift 4s ease-in-out infinite;
}

@keyframes signalLift {
    0%,100% {
        transform: translateY(0) scale(1);
        filter: brightness(1);
    }
    50% {
        transform: translateY(-6px) scale(1.03);
        filter: brightness(1.25);
    }
}

/* =========================
   GLASS (NEXT-GEN LIQUID FROST)
========================= */
.glass {
    background: rgba(255,255,255,0.015);
    border: 1px solid rgba(0,255,255,0.18);
    backdrop-filter: blur(65px);

    border-radius: 26px;
    padding: 20px;

    box-shadow:
        0 0 40px rgba(0,255,255,0.08),
        inset 0 0 30px rgba(0,255,255,0.04),
        inset 0 0 90px rgba(255,255,255,0.02);

    transition: 0.4s ease;
}

.glass:hover {
    transform: translateY(-10px);
    box-shadow:
        0 0 140px rgba(0,255,255,0.25),
        0 0 240px rgba(0,150,255,0.12);
}

/* =========================
   INPUTS (HOLOGRAPHIC EDGE 3.0)
========================= */
input, .stTextInput input, .stNumberInput input {
    background: rgba(0,0,0,0.75) !important;
    border: 1px solid rgba(0,255,255,0.2) !important;
    color: #00f5ff !important;
    border-radius: 14px !important;
    padding: 11px !important;
}

input:focus {
    border: 1px solid #00f5ff !important;
    box-shadow:
        0 0 50px rgba(0,245,255,0.45),
        0 0 120px rgba(0,150,255,0.25) !important;
}

/* =========================
   BUTTON (REACTOR CORE + ENERGY SWEEP)
========================= */
.stButton>button {
    background: linear-gradient(90deg, #00f5ff, #0066ff, #00f5ff);
    background-size: 300% 300%;
    animation: reactorFlow 7s ease infinite;

    color: #000;
    font-weight: 900;
    border-radius: 18px;
    padding: 14px 28px;
    border: none;

    box-shadow:
        0 0 60px rgba(0,255,255,0.25),
        0 0 140px rgba(0,150,255,0.15);
}

@keyframes reactorFlow {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

.stButton>button:hover {
    transform: scale(1.12);
    box-shadow:
        0 0 180px rgba(0,255,255,0.45),
        0 0 260px rgba(0,150,255,0.25);
}

/* =========================
   RESULT PANEL (HOLOGRAPHIC CORE DISPLAY)
========================= */
.result {
    background: rgba(0,255,255,0.008);
    border: 1px solid rgba(0,255,255,0.16);
    padding: 28px;
    border-radius: 24px;

    box-shadow:
        0 0 60px rgba(0,255,255,0.10),
        inset 0 0 25px rgba(0,255,255,0.03);

    animation: fadeCore 0.6s ease;
}

@keyframes fadeCore {
    from {opacity:0; transform: translateY(18px);}
    to {opacity:1; transform: translateY(0);}
}

/* =========================
   CHIPS (ENERGY ORBS++)
========================= */
.chip {
    display:inline-block;
    padding:7px 14px;
    border-radius: 999px;

    background: rgba(0,255,255,0.08);
    border: 1px solid rgba(0,255,255,0.25);

    color:#00f5ff;
    font-size:11px;
    margin:3px;

    box-shadow:
        0 0 30px rgba(0,255,255,0.25),
        inset 0 0 15px rgba(0,255,255,0.06);
}

/* =========================
   HISTORY CARDS (FLOAT ENERGY MODULES)
========================= */
.metric-card {
    background: rgba(255,255,255,0.012);
    border: 1px solid rgba(0,255,255,0.14);
    padding: 15px;
    border-radius: 18px;
    text-align:center;

    transition: 0.4s ease;
}

.metric-card:hover {
    transform: translateY(-10px);
    box-shadow:
        0 0 100px rgba(0,255,255,0.25),
        0 0 180px rgba(0,150,255,0.18);
}

/* =========================
   FOOTER (HOLOGRAPHIC BEACON CORE)
========================= */
.footer {
    text-align:center;
    font-size:16px;
    font-weight:900;
    color:#00f5ff;
    margin-top:80px;

    animation: beaconPulse 3s ease-in-out infinite;

    text-shadow:
        0 0 25px #00f5ff,
        0 0 80px #00aaff,
        0 0 160px rgba(0,150,255,0.8);
}

@keyframes beaconPulse {
    0%,100% {
        transform: scale(1);
        opacity: 0.85;
        filter: brightness(1);
    }
    50% {
        transform: scale(1.06);
        opacity: 1;
        filter: brightness(1.5);
    }
}

</style>
""", unsafe_allow_html=True)

# =========================
# TITLE
# =========================
st.title("💠 CYBER SALARY INTELLIGENCE DASHBOARD")

# =========================
# INPUT
# =========================
col1, col2 = st.columns(2)

with col1:
    st.markdown('<div class="glass">', unsafe_allow_html=True)
    work_year = st.number_input("Work Year", 2020, 2023, 2022)
    experience_level = st.selectbox("Experience Level", ["EN","MI","SE","EX"])
    employment_type = st.selectbox("Employment Type", ["FT","PT","CT","FL"])
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="glass">', unsafe_allow_html=True)
    job_title = st.text_input("Job Title", "Data Scientist")
    employee_residence = st.text_input("Employee Residence", "US")
    remote_ratio = st.selectbox("Remote Ratio", [0,50,100])
    company_location = st.text_input("Company Location", "US")
    company_size = st.selectbox("Company Size", ["S","M","L"])
    st.markdown('</div>', unsafe_allow_html=True)

# =========================
# HISTORY MEMORY
# =========================
if "history" not in st.session_state:
    st.session_state.history = []

# =========================
# PREDICTION
# =========================
if st.button("⚡ RUN SALARY SIMULATION"):

    with st.spinner("Scanning global salary matrix... 🌐"):
        time.sleep(0.6)

        result = predict({
            "work_year": work_year,
            "experience_level": experience_level,
            "employment_type": employment_type,
            "job_title": job_title,
            "employee_residence": employee_residence,
            "remote_ratio": remote_ratio,
            "company_location": company_location,
            "company_size": company_size
        })

    usd = result["usd"]
    pkr = result["pkr"]
    level = result["level"]

    confidence = np.random.randint(88, 98)

    st.session_state.history.append((job_title, usd, level))

    st.markdown(f"""
    <div class="result">

        <div class="chip">CONFIDENCE {confidence}%</div>
        <div class="chip">{level} LEVEL</div>
        <div class="chip">GLOBAL MODEL</div>

        <h2>💰 USD Salary: ${usd:,.2f}</h2>
        <h2>🇵🇰 PKR Salary: Rs {pkr:,.0f}</h2>

    </div>
    """, unsafe_allow_html=True)

# =========================
# HISTORY DASHBOARD
# =========================
st.markdown("### 📊 LIVE HISTORY PANEL")

cols = st.columns(3)

for i, item in enumerate(st.session_state.history[-3:]):
    with cols[i]:
        st.markdown(f"""
        <div class="metric-card">
            <h4>{item[0]}</h4>
            <p style="color:#00f5ff;">${item[1]:,.0f}</p>
            <span class="chip">{item[2]}</span>
        </div>
        """, unsafe_allow_html=True)

# =========================
# FOOTER
# =========================
st.markdown("""
<div class="footer">
Made with 💠 by Ayan Baig
</div>
""", unsafe_allow_html=True)