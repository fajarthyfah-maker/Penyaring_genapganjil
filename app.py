import streamlit as st
import re

def analisa_angka(angka_str):
    if not angka_str.isdigit() or len(angka_str) != 4:
        return None
    
    digits = [int(d) for d in angka_str]
    
    # 1. Hitung Ganjil / Genap
    ganjil = sum(1 for d in digits if d % 2 != 0)
    genap = 4 - ganjil
    
    if ganjil == 1 and genap == 3:
        pola_ganjil_genap = "1 Ganjil, 3 Genap"
    elif ganjil == 3 and genap == 1:
        pola_ganjil_genap = "1 Genap, 3 Ganjil"
    elif ganjil == 2 and genap == 2:
        pola_ganjil_genap = "2 Ganjil, 2 Genap (Seimbang)"
    else:
        pola_ganjil_genap = "Lainnya"
        
    # 2. Hitung Pola Kembar
    set_digits = set(angka_str)
    if len(set_digits) == 4:
        pola_kembar = "Tanpa Kembar"
    # Cek kembar selang-seling (Posisi 1 == Posisi 3, ATAU Posisi 2 == Posisi 4)
    elif angka_str[0] == angka_str[2] or angka_str[1] == angka_str[3]:
        pola_kembar = "Kembar Selang-Seling"
    else:
        pola_kembar = "Kembar Biasa"
        
    return {
        "Angka": angka_str,
        "Pola Ganjil Genap": pola_ganjil_genap,
        "Status Kembar": pola_kembar
    }

# --- Tampilan Streamlit ---
st.set_page_config(page_title="Penyaring 4 Digit Angka", layout="wide")

st.title("🔢 Alat Penyaring 4 Digit Angka (Format Bintang)")
st.write("Masukkan angka yang dipisahkan tanda bintang `*` atau spasi. Hasil saringan juga bisa disalin kembali dalam format bintang.")

# Input Data (Default menggunakan pemisah bintang sesuai contoh Anda)
input_teks = st.text_area(
    "Tempelkan nomor-nomor di sini:",
    value="8620*0776*6263*7073*2238*3407*1025*5553",
    height=150
)

if input_teks:
    # Regex ini otomatis menangkap semua 4 digit angka, baik dipisah '*', spasi, atau baris baru
    semua_angka = re.findall(r'\b\d{4}\b', input_teks)
    
    hasil_analisa = []
    for num in semua_angka:
        res = analisa_angka(num)
        if res:
            hasil_analisa.append(res)
            
    if hasil_analisa:
        st.success(f"Berhasil mendeteksi {len(hasil_analisa)} angka valid.")
        
        # Saringan Pilihan Pengguna
        st.subheader("🛠️ Filter Tampilan")
        col_f1, col_f2 = st.columns(2)
        
        with col_f1:
            filter_gg = st.multiselect(
                "Pilih Pola Ganjil/Genap:",
                ["1 Ganjil, 3 Genap", "1 Genap, 3 Ganjil", "2 Ganjil, 2 Genap (Seimbang)", "Lainnya"],
                default=["1 Ganjil, 3 Genap", "1 Genap, 3 Ganjil", "2 Ganjil, 2 Genap (Seimbang)"]
            )
            
        with col_f2:
            filter_kb = st.multiselect(
                "Pilih Status Kembar:",
                ["Tanpa Kembar", "Kembar Biasa", "Kembar Selang-Seling"],
                default=["Tanpa Kembar", "Kembar Biasa", "Kembar Selang-Seling"]
            )
            
        # Saring data berdasarkan pilihan
        data_tersaring = [
            r for r in hasil_analisa 
            if r["Pola Ganjil Genap"] in filter_gg and r["Status Kembar"] in filter_kb
        ]
        
        # Tampilkan Hasil dalam Tabel dan Output Teks
        st.subheader("📊 Hasil Penyaringan")
        if data_tersaring:
            # 1. Tampilkan tabel visual
            st.dataframe(data_tersaring, use_container_width=True)
            
            # 2. Tampilkan Output Gabungan dengan Tanda Bintang (*) agar mudah dicopas kembali
            st.subheader("📋 Salin Hasil Saringan (Format Tanda Bintang)")
            list_angka_tersaring = [r["Angka"] for r in data_tersaring]
            teks_output_bintang = "*".join(list_angka_tersaring)
            
            st.text_area("Klik dalam kotak lalu tekan Ctrl+A dan Ctrl+C untuk menyalin:", value=teks_output_bintang, height=100)
            
            # Statistik Ringkas
            st.subheader("📈 Ringkasan Jumlah")
            c1, c2, c3 = st.columns(3)
            c1.metric("Total Data Tersaring", len(data_tersaring))
            c2.metric("Pola Selang-Seling Ditemukan", sum(1 for r in data_tersaring if r["Status Kembar"] == "Kembar Selang-Seling"))
            c3.metric("Tanpa Kembar Ditemukan", sum(1 for r in data_tersaring if r["Status Kembar"] == "Tanpa Kembar"))
        else:
            st.warning("Tidak ada angka yang cocok dengan kombinasi filter yang Anda pilih.")
            
    else:
        st.error("Tidak ditemukan format 4 digit angka yang valid pada teks yang Anda masukkan.")