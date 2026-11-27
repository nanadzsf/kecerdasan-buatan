import numpy as np

# Matriks K
K = np.array([[2, 4],
              [1, 2]])

# Mencari invers matriks K
try:
    invers = np.linalg.inv(K)
    print("Invers matriks K:")
    print(invers)

except np.linalg.LinAlgError as e:
    print("Error:", e)
