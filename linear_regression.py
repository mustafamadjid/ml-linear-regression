import numpy as np

# def predict(w,x,b):
#     return w * x + b

def predict(w,x,b):
    return np.dot(w,x) + b


# # Input features
# x = np.array([120, 40, 10])

# # Model parameters
# w = np.array([35000, 25000, 50000])
# b = 200000

# # Inference
# prediction = predict(x, w, b)

# print(f"Prediksi omzet: Rp{prediction:,.0f}")

X = np.array([
    [120, 40, 10],
    [150, 30, 12],
    [90, 50, 8]
])

w = np.array([35000, 25000, 50000])
b = 200000

predictions = predict(X, w, b)

print(predictions)

for outlet, prediction in zip(["A", "B", "C"], predictions):
    print(f"Outlet {outlet}: Rp{prediction:,.0f}")