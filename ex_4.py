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

# 1. Matriks data seluruh fitur