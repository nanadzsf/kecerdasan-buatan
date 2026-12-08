"""
ANN sederhana: prediksi kelulusan mahasiswa.
Input  : jam belajar per hari dan persentase kehadiran
Output : lulus (1) atau tidak lulus (0)
Jaringan: 2 input -> 3 neuron tersembunyi -> 1 output
Kebutuhan: pip install numpy
"""
import numpy as np

np.random.seed(1)

# 1. Data (jam belajar, kehadiran %) dan label
data = np.array([
    [1, 50], [2, 60], [2, 85], [3, 55], [4, 60],   # tidak lulus
    [5, 75], [6, 90], [7, 80], [8, 95], [5, 95],   # lulus
], dtype=float)
y = np.array([[0], [0], [0], [0], [0], [1], [1], [1], [1], [1]], dtype=float)

# Skala ke 0-1 supaya pelatihan stabil
def skala(x):
    return x / np.array([10.0, 100.0])

X = skala(data)

# 2. Bobot awal acak
W1 = np.random.randn(2, 3)
b1 = np.zeros((1, 3))
W2 = np.random.randn(3, 1)
b2 = np.zeros((1, 1))

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

def maju(X):
    a1 = sigmoid(X @ W1 + b1)      # lapisan tersembunyi
    a2 = sigmoid(a1 @ W2 + b2)     # keluaran: peluang lulus
    return a1, a2

# 3. Pelatihan
lr = 1.0
for epoch in range(3001):
    a1, a2 = maju(X)
    loss = np.mean((a2 - y) ** 2)

    if epoch % 500 == 0:
        akurasi = np.mean((a2 > 0.5) == y) * 100
        print(f"Epoch {epoch:>4} | loss {loss:.4f} | akurasi {akurasi:.0f}%")

    # Backpropagation
    d2 = (a2 - y) * a2 * (1 - a2)
    d1 = (d2 @ W2.T) * a1 * (1 - a1)
    W2 -= lr * a1.T @ d2 / len(X)
    b2 -= lr * d2.mean(axis=0, keepdims=True)
    W1 -= lr * X.T @ d1 / len(X)
    b1 -= lr * d1.mean(axis=0, keepdims=True)

# 4. Uji pada mahasiswa baru
print("\nPrediksi mahasiswa baru:")
baru = np.array([[6, 70], [2, 90], [4.5, 80], [1, 40]])
_, p = maju(skala(baru))
for (belajar, hadir), peluang in zip(baru, p[:, 0]):
    hasil = "LULUS" if peluang > 0.5 else "TIDAK LULUS"
    print(f"Belajar {belajar:>3} jam, hadir {hadir:.0f}% -> peluang lulus {peluang:.2f} -> {hasil}")