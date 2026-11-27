import numpy as np

# Definisi matriks P dan T
P = np.array([[100, 150], [80, 200]])
T = np.array([[-1, 0], [0, 1]])

# Menghitung determinan T
det_T = np.linalg.det(T)

# Perkalian matriks T x P
perkalian_TP = T @ P

# Invers matriks T
invers_T = np.linalg.inv(T)

print("Determinan T:", round(det_T))
print("Hasil perkalian T x P:\n", perkalian_TP)
print("Invers matriks T:\n", invers_T)
