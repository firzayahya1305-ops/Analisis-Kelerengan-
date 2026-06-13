import streamlit as st

st.set_page_config(
    page_title="Analisis Kelerengan",
    page_icon="📈",
    layout="centered"
)

st.title("📈 Analisis Kelerengan")

n = st.number_input("Jumlah Kontur (n)", min_value=1.0)
panjang = st.number_input("Panjang Garis", min_value=0.01)
skala = st.number_input("Skala Peta (1 : ...)", min_value=1.0)
ik = st.number_input("Interval Kontur (IK)", min_value=0.01)

def klasifikasi(persen):
    if persen <= 8:
        return "Dataran"
    elif persen <= 15:
        return "Dataran Berombak"
    elif persen <= 25:
        return "Dataran / Perbukitan Bergelombang"
    elif persen <= 40:
        return "Perbukitan Tersayat Tajam"
    elif persen <= 65:
        return "Pegunungan Tersayat Tajam"
    else:
        return "Pegunungan Terjal"

if st.button("HITUNG"):
    hasil = ((n - 1) * ik / panjang) * (1 / skala) * 100

    st.success(f"Hasil Kelerengan : {hasil:.2f}%")
    st.info(f"Klasifikasi : {klasifikasi(hasil)}")