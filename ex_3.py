# Soal 3 — Prediksi response time server (Menengah, 20 poin)
#
# Kamu bekerja di perusahaan SaaS. Tim infrastruktur ingin memperkirakan
# waktu respons API dalam milidetik (ms). Bias model adalah 40 ms.
#
# Metrik                          Kondisi awal    Bobot
# Pengguna bersamaan                       250      0.8
# Penggunaan CPU (%)                        75      1.5
# Penggunaan memori (%)                     60      0.6
# Jumlah query database per request          8     12
# Cache hit rate (%)                        85     -1.2
#
# Gunakan skala 0–100 untuk persentase. Tim menetapkan tiga status.
# Healthy     hingga 200 ms, termasuk 200 ms
# Warning     di atas 200 ms hingga 400 ms, termasuk 400 ms
# Critical    di atas 400 ms
#
# Tugas
# 1. Prediksi waktu respons pada kondisi awal.
# 2. Tentukan status performa server secara otomatis.
# 3. Prediksi ulang jika cache hit rate naik menjadi 95% dan jumlah query
#    turun menjadi 4 per request. Metrik lain tetap sama.
# 4. Hitung persentase penurunan waktu respons dari kondisi awal.
# 5. Identifikasi fitur dengan kontribusi positif terbesar terhadap
#    waktu respons awal.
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

def status_predict(result):
    if result <= 200:
        return "Healthy"
    elif result <= 400:
        return "Warning"
    else:
        return "Critical"

features = np.array(
    [250,75,60,8,85]
)

weight = np.array(
    [0.8,1.5,0.6,12,-1.2]
)

bias = 40

# 1. Kondisi awal
predict_1 = predict(features,weight,bias)
print(f"Prediksi pada kondisi awal : {predict_1}")

# 2. Status performa server
print(f"Status prediksi 1 : {status_predict(predict_1)}\n")

# 3. Prediksi ulang
features_2 = np.array(
    [250,75,60,4,95]
)

predict_2 = predict(features_2,weight,bias)
print(f"Prediksi pada kondisi kedua : {predict_2}")

print(f"Status prediksi 2 : {status_predict(predict_2)}\n")

# 4. Persentase penurunan waktu respons
down_percentage = (predict_1 - predict_2)/predict_1 * 100
print(f"Persentase penurunan : {down_percentage:.2f}%\n")

# 5. Identifikasi fitur dengan kontribusi positif terbesar
feature_names = np.array(["Paralel User", "CPU Usage", "Memory Usage", "Query Request", "Cache Hit Rate"])
contributions = features * weight

idx = np.argmax(contributions)
print(f"Kontribusi positif terbesar: {feature_names[idx]} (index {idx}) = {contributions[idx]} ms")

