import numpy as np

# Sebuah perusahaan logistik mengembangkan model untuk memprediksi biaya pengiriman berdasarkan jarak tempuh.

# Dari hasil training, model memiliki parameter berikut.
# - Setiap tambahan satu kilometer meningkatkan estimasi biaya sebesar Rp3.500.
# - Model memiliki bias sebesar Rp8.000.
# Seorang pelanggan ingin mengirimkan barang sejauh 17,5 kilometer.

# Tugas:
# 1. Buat fungsi prediksi biaya pengiriman.
# 2. Hitung estimasi biaya pengiriman pelanggan tersebut.
# 3. Hitung estimasi biaya apabila jarak pengiriman berubah menjadi 25 kilometer.
# 4. Tampilkan selisih kedua estimasi biaya.

def predict(x, w = 3500 ,b = 8000):
    return x * w + b

distance_1  = 17.5
distance_2  = 25

cost_1 = predict(distance_1)
cost_2 = predict(distance_2)

result = cost_2 - cost_1

print(f" Estimasi 1 : {cost_1:,.0f}")
print(f" Estimasi 2 : {cost_2:,.0f}")
print(f" Selisih estimasi : {result:,.0f}")


    

