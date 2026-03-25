import streamlit as st

# Memberikan judul pada aplikasi
st.title("Kalkulator BMI Sederhana 🧮")
st.write("Aplikasi ini dibuat untuk latihan deploy Streamlit!")

# Meminta input dari user
berat = st.number_input("Masukkan berat badan kamu (kg):", min_value=1.0, value=60.0, step=1.0)
tinggi = st.number_input("Masukkan tinggi badan kamu (cm):", min_value=1.0, value=170.0, step=1.0)

# Tombol untuk menghitung
if st.button("Hitung BMI"):
    # Konversi tinggi dari cm ke meter
    tinggi_m = tinggi / 100
    
    # Rumus BMI: berat (kg) / tinggi (m)^2
    bmi = berat / (tinggi_m ** 2)
    
    # Menampilkan hasil
    st.write(f"### BMI Kamu adalah: **{bmi:.2f}**")
    
    # Menentukan kategori BMI
    if bmi < 18.5:
        st.warning("Kategori: Kekurangan berat badan (Underweight)")
    elif 18.5 <= bmi <= 24.9:
        st.success("Kategori: Berat badan normal")
    elif 25.0 <= bmi <= 29.9:
        st.warning("Kategori: Kelebihan berat badan (Overweight)")
    else:
        st.error("Kategori: Obesitas")