# Soal 4 — Prediksi omzet outlet WHOPS (Menengah, 25 poin)
#
# Manajemen WAHAHA ingin memprediksi omzet harian lima outlet di WHOPS.
# Target setiap outlet adalah Rp10.000.000 per hari. Bias model Rp350.000.
#
# Fitur                         Bobot (Rp per satuan)
# Jumlah pelanggan dine-in                    45.000
# Jumlah pesanan online                       32.000
# Durasi operasional (jam)                    75.000
# Jumlah transaksi bervoucher                -10.000
#
# Outlet    Dine-in    Online    Jam    Voucher
# A             150        45     12         20
# B             200        30     10         35
# C             120        80     12         15
# D             175        60     11         40
# E              90       100     12         25
#
# Tugas
# 1. Representasikan data fitur seluruh outlet dalam satu matriks.
# 2. Prediksi omzet semua outlet tanpa loop dalam perhitungan prediksi.
# 3. Hitung total prediksi omzet seluruh outlet.
# 4. Hitung rata-rata prediksi omzet per outlet.
# 5. Tentukan outlet dengan prediksi omzet tertinggi dan terendah.
# 6. Tampilkan daftar outlet yang diprediksi mencapai atau melampaui target.
# 7. Urutkan outlet dari prediksi omzet tertinggi hingga terendah.
#
# Ketentuan
# Gunakan Python dan NumPy tanpa scikit-learn. Data dan parameter simulasi.
# Buat fungsi prediksi dan gunakan nama variabel sesuai konteks.
# Hitung hasil dari data yang diberikan tanpa menulis hasil akhir langsung.
#
# Tulis jawabanmu di bawah ini.

import numpy as np

def predict(x,w,b):
    return x @ w + b

# 1. Matriks data seluruh fitur
features_outlet = np.array([
    [150,45,12,20],
    [200,30,10,35],
    [120,80,12,15],
    [175,60,11,40],
    [90,100,12,25]
]
)

weights = np.array([45000,32000,75000,-10000])
bias = 350000

# 2. Prediksi omzet semua outlet tanpa loop dalam perhitungan prediksi.
outlets = np.array(["Outlet A", "Outlet B", "Outlet C", "Outlet D", "Outlet E"])
result = predict(features_outlet,weights,bias)

for i,outlet in enumerate(outlets):
    print(f"{outlet} : Rp{result[i]:,.0f}")
    

# 3. Hitung total prediksi omzet seluruh outlet.
result_all = np.sum(result)
print(f"Prediksi omzet seluruh outlet : Rp{result_all:,.0f}")

# 4. Hitung rata-rata prediksi omzet per outlet.
average = np.average(result)
print(f"Prediksi rata-rata omzet per outlet : Rp{average:,.0f}")

# 5. Tentukan outlet dengan prediksi omzet tertinggi dan terendah.
idx_max_outlet = np.argmax(result)
idx_min_outlet = np.argmin(result)

print(f"Omzet terbesar -> {outlets[idx_max_outlet]} : Rp{result[idx_max_outlet]:,.0f} ")
print(f"Omzet terkecil -> {outlets[idx_min_outlet]} : Rp{result[idx_min_outlet]:,.0f} \n")

# 6. Tampilkan daftar outlet yang diprediksi mencapai atau melampaui target.
target = 10000000
print("Outlet dengan omzet >= target")
for i,outlet in enumerate(outlets):
    if result[i] >= target:
        print(f"{outlet} : Rp{result[i]:,.0f}")
print()

# 7. Urutkan outlet dari prediksi omzet tertinggi hingga terendah.
print("Sorted Omzet")
sorted_desc = np.argsort(result)[::-1]
for item in sorted_desc:
    print(f"{outlets[item]} : Rp{result[item]:,.0f}")
