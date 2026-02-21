import streamlit as st
import joblib
import numpy as np
import pandas as pd

# =============================
# KONFIGURASI HALAMAN
# =============================
st.set_page_config(
    page_title="SmartHouse AI",
    page_icon="🏠",
    layout="centered"
)

# =============================
# CUSTOM CSS (BIAR KAYAK STARTUP)
# =============================
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    .title {
        font-size: 42px;
        font-weight: 700;
        text-align: center;
        color: white;
    }
    .subtitle {
        text-align: center;
        color: #9ca3af;
        margin-bottom: 30px;
    }
    .card {
        background: linear-gradient(135deg, #1f2937, #111827);
        padding: 25px;
        border-radius: 20px;
        box-shadow: 0px 10px 30px rgba(0,0,0,0.5);
    }
    </style>
""", unsafe_allow_html=True)

# =============================
# LOAD MODEL
# =============================
model = joblib.load("model_harga_rumah.pkl")

# =============================
# HEADER
# =============================
st.markdown('<div class="title">🏠 SmartHouse AI</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Prediksi harga rumah berbasis Machine Learning</div>', unsafe_allow_html=True)
st.markdown('<div style="text-align:center; color:#6b7280; font-size:14px;">By Ndang Tmj 🚀</div>', unsafe_allow_html=True)
st.markdown('<div class="card">', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    luas = st.slider("📐 Luas Rumah (m²)", 20, 300, 80)
    kamar = st.slider("🛏️ Jumlah Kamar", 1, 10, 3)

with col2:
    km = st.slider("🚿 Jumlah Kamar Mandi", 1, 5, 2)
    umur = st.slider("📅 Umur Rumah (tahun)", 0, 30, 5)

st.markdown('</div>', unsafe_allow_html=True)

st.write("")

# =============================
# PREDIKSI
# =============================
if st.button("🚀 Hitung Prediksi", use_container_width=True):

    data = np.array([[luas, kamar, km, umur]])
    hasil = model.predict(data)[0]

    st.markdown("## 💰 Estimasi Harga Properti")
    st.metric(label="Harga Prediksi", value=f"Rp {hasil*1_000_000:,.0f}")

    # =============================
    # VISUALISASI FITUR
    # =============================
    st.markdown("### 📊 Komposisi Fitur Input")

    df_input = pd.DataFrame({
        "Fitur": ["Luas", "Kamar", "Kamar Mandi", "Umur"],
        "Nilai": [luas, kamar, km, umur]
    })

    st.bar_chart(df_input.set_index("Fitur"))

st.caption("© 2026 SmartHouse AI • Built by Ndang Tmj 🚀")