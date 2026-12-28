# Soal 5 — Evaluasi dua model prediksi penjualan (Sulit, 30 poin)
#
# Sebelum memilih model untuk produksi, tim ingin membandingkan prediksi
# jumlah produk terjual per hari dari dua model pada data uji yang sama.
# Satu unit iklan mewakili pengeluaran Rp100.000. Diskon memakai skala 0–100.
#
# Parameter             Model A    Model B
# Bobot pengunjung          0.5        0.6
# Bobot iklan               2          1.5
# Bobot diskon              1.2        0.8
# Bias                     10          5
#
# Hari      Pengunjung    Iklan    Diskon (%)    Penjualan aktual (unit)
# Senin            100        5            10                        85
# Selasa           150        8            15                       120
# Rabu             120        6             5                        90
# Kamis            200       10            20                       160
# Jumat            250       12            15                       185
# Sabtu            300       15            25                       230
# Minggu           350       20            30                       275
#
# Mean Absolute Error (MAE) adalah rata-rata nilai absolut selisih antara
# penjualan aktual dan prediksi. Semakin kecil MAE, semakin kecil rata-rata
# kesalahan absolut model. Jangan membulatkan prediksi sebelum menghitung MAE.
#
# Tugas
# 1. Buat satu fungsi prediksi yang dapat digunakan oleh kedua model.
# 2. Prediksi penjualan selama tujuh hari untuk setiap model.
# 3. Buat fungsi untuk menghitung MAE.
# 4. Hitung MAE kedua model.
# 5. Pilih model berdasarkan MAE pada data uji dan jelaskan alasanmu.
# 6. Identifikasi hari dengan kesalahan absolut terbesar untuk setiap model.
# 7. Apakah MAE yang lebih rendah pada data uji menjamin performa yang lebih
#    baik di produksi? Jelaskan.
#
# Ketentuan
# Gunakan Python dan NumPy tanpa scikit-learn. Data dan parameter simulasi.
# Buat fungsi prediksi dan gunakan nama variabel sesuai konteks.
# Hitung hasil dari data yang diberikan tanpa menulis hasil akhir langsung.
#
# Tulis jawabanmu di bawah ini.

