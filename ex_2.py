# Soal 2 — Prediksi harga rumah (Mudah, 15 poin)
#
# Sebuah perusahaan properti ingin memperkirakan harga rumah pelanggan.
# Model memiliki bias Rp75.000.000 dan empat fitur berikut.
#
# Fitur                 Nilai rumah     Bobot (Rp per satuan)
# Luas tanah (m²)               150                2.000.000
# Luas bangunan (m²)            100                3.500.000
# Jumlah kamar tidur              3               25.000.000
# Usia bangunan (tahun)           8               -5.000.000
#
# Tugas
# 1. Representasikan fitur dan bobot sebagai dua vektor.
# 2. Hitung prediksi harga rumah.
# 3. Tampilkan kontribusi setiap fitur dalam rupiah beserta nama fiturnya.
# 4. Jelaskan arti bobot negatif pada usia bangunan dan mengapa model
#    mungkin memberikan bobot tersebut.
#
# Ketentuan
# Gunakan Python dan NumPy tanpa scikit-learn. Data dan parameter simulasi.
# Buat fungsi prediksi dan gunakan nama variabel sesuai konteks.
# Hitung hasil dari data yang diberikan tanpa menulis hasil akhir langsung.
#
# Tulis jawabanmu di bawah ini.

import numpy as np

def predict_house(x,w,b):
    return np.dot(x,w) + b

feature_1 = np.array(
    [150,100,3,8]
)

weight = np.array([2000000,3500000,25000000,-5000000])

bias = 75000000

contributions = feature_1 * weight

prediction = predict_house(feature_1,weight,bias)

for feature, contribution in zip(["Luas Tanah", "Luas Bangunan", "Jumlah Kamar", "Usia Bangunan"], contributions):
    print(f"Feature {feature}: Rp{contribution:,.0f}")
    
print(f"Prediction  :Rp.{prediction:,.0f}")

# Bobot negatif menandakan bahwa setiap kali usia bangunan rumah bertambah, maka terjadi penurunan harga
# Bobot nya negatif karena seiring bertambahnya usia bangunan, kualitas bangunan jadi semakin menurun sehingga berpengaruh pada harga