import streamlit as st

# Judul Utama Web
st.title("Aplikasi Serbaguna 🛠️")
st.write("Dibuat untuk latihan Streamlit!")

# Membuat 2 Tab
tab1, tab2 = st.tabs(["🧮 Kalkulator BMI", "🚗 Pencari Plat Nomor"])

# --- ISI TAB 1: KALKULATOR BMI ---
with tab1:
    st.header("Kalkulator BMI")
    berat = st.number_input("Masukkan berat badan kamu (kg):", min_value=1.0, value=60.0, step=1.0)
    tinggi = st.number_input("Masukkan tinggi badan kamu (cm):", min_value=1.0, value=170.0, step=1.0)

    if st.button("Hitung BMI"):
        tinggi_m = tinggi / 100
        bmi = berat / (tinggi_m ** 2)
        st.write(f"### BMI Kamu adalah: **{bmi:.2f}**")
        
        if bmi < 18.5:
            st.warning("Kategori: Kekurangan berat badan (Underweight)")
        elif 18.5 <= bmi <= 24.9:
            st.success("Kategori: Berat badan normal")
        elif 25.0 <= bmi <= 29.9:
            st.warning("Kategori: Kelebihan berat badan (Overweight)")
        else:
            st.error("Kategori: Obesitas")

# --- ISI TAB 2: PENCARI PLAT NOMOR ---
with tab2:
    st.header("Pencari Daerah Plat Nomor")
    st.write("Ketik huruf depan plat nomor untuk mengetahui daerah asalnya.")
    
    # Membuat 'kamus' data plat nomor (bisa kamu tambah sendiri nanti!)
    data_plat = {
       # --- SUMATERA ---
        "BL": "Nanggroe Aceh Darussalam",
        "BB": "Sumatera Utara Bagian Barat (Tapanuli, Nias, dll)",
        "BK": "Sumatera Utara Bagian Timur (Medan, Deli Serdang, dll)",
        "BA": "Sumatera Barat",
        "BM": "Riau",
        "BP": "Kepulauan Riau (Batam, Tanjung Pinang, dll)",
        "BG": "Sumatera Selatan",
        "BN": "Bangka Belitung",
        "BE": "Lampung",
        "BD": "Bengkulu",
        "BH": "Jambi",

        # --- JAWA & BANTEN ---
        "A": "Banten (Serang, Pandeglang, Cilegon, Lebak)",
        "B": "DKI Jakarta, Tangerang, Bekasi, Depok",
        "D": "Bandung, Cimahi",
        "E": "Cirebon, Indramayu, Majalengka, Kuningan",
        "F": "Bogor, Cianjur, Sukabumi",
        "T": "Purwakarta, Karawang, Subang",
        "Z": "Garut, Tasikmalaya, Sumedang, Ciamis, Banjar",
        "G": "Pekalongan, Tegal, Brebes, Batang, Pemalang",
        "H": "Semarang, Salatiga, Kendal, Demak",
        "K": "Pati, Kudus, Jepara, Rembang, Blora, Grobogan",
        "R": "Banyumas, Cilacap, Purbalingga, Banjarnegara",
        "AA": "Magelang, Purworejo, Kebumen, Temanggung, Wonosobo",
        "AB": "DI Yogyakarta",
        "AD": "Surakarta, Sukoharjo, Boyolali, Klaten, Karanganyar, Wonogiri, Sragen",
        "L": "Surabaya",
        "M": "Madura (Bangkalan, Sampang, Pamekasan, Sumenep)",
        "N": "Malang, Probolinggo, Pasuruan, Lumajang",
        "P": "Besuki, Situbondo, Bondowoso, Jember, Banyuwangi",
        "S": "Bojonegoro, Mojokerto, Tuban, Lamongan, Jombang",
        "W": "Sidoarjo, Gresik",
        "AE": "Madiun, Ngawi, Magetan, Ponorogo, Pacitan",
        "AG": "Kediri, Blitar, Tulungagung, Nganjuk, Trenggalek",

        # --- BALI & NUSA TENGGARA ---
        "DK": "Bali",
        "DR": "Lombok (NTB)",
        "EA": "Sumbawa (NTB)",
        "DH": "Pulau Timor (NTT)",
        "EB": "Pulau Flores (NTT)",
        "ED": "Pulau Sumba (NTT)",

        # --- KALIMANTAN ---
        "KB": "Kalimantan Barat",
        "DA": "Kalimantan Selatan",
        "KH": "Kalimantan Tengah",
        "KT": "Kalimantan Timur",
        "KU": "Kalimantan Utara",

        # --- SULAWESI ---
        "DB": "Sulawesi Utara Daratan (Manado, Tomohon, Minahasa)",
        "DL": "Sulawesi Utara Kepulauan (Sangihe, Talaud, Sitaro)",
        "DM": "Gorontalo",
        "DN": "Sulawesi Tengah",
        "DT": "Sulawesi Tenggara",
        "DD": "Sulawesi Selatan Bagian Selatan (Makassar, Gowa, dll)",
        "DP": "Sulawesi Selatan Bagian Utara (Parepare, Palopo, dll)",
        "DW": "Sulawesi Selatan Bagian Tengah (Bone, Soppeng, dll)",
        "DC": "Sulawesi Barat",

        # --- MALUKU & PAPUA ---
        "DE": "Maluku (Ambon, dll)",
        "DG": "Maluku Utara",
        "PA": "Papua",
        "PB": "Papua Barat"
    }
    
    # Input dari user
    input_plat = st.text_input("Masukkan Kode Plat (Contoh: H, B, AB):").upper() # .upper() otomatis membuat input jadi huruf besar
    
    # Tombol Cari
    if st.button("Cari Daerah"):
        if input_plat == "":
            st.warning("Silakan masukkan huruf plat nomornya dulu ya!")
        elif input_plat in data_plat:
            st.success(f"🚗 Plat **{input_plat}** berasal dari daerah: **{data_plat[input_plat]}**")
        else:
            st.error("Waduh, kode plat tidak ditemukan. Mungkin belum dimasukkan ke database.")