import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# Manual DFT
# -----------------------------
def dft(x):
    N = len(x)
    X = np.zeros(N, dtype=complex)
    
    for k in range(N):
        for n in range(N):
            X[k] += x[n] * np.exp(-1j * 2 * np.pi * k * n / N)
    
    return X

# -----------------------------
# Impulse response h[n]
# -----------------------------
N = 32
h = np.zeros(N)

h[0] = 1
h[3] = 1   # delay of 3

# -----------------------------
# Frequency response
# -----------------------------
H = dft(h)
mag = np.abs(H)

k = np.arange(N)

if mag[0] == max(mag):
    print("Likely LOW-PASS filter")
else:
    print("Not a low-pass filter")

# -----------------------------
# Plot
# -----------------------------
plt.figure(figsize=(8,5))
plt.stem(k, mag)
plt.title("Magnitude Response of y[n] = x[n] + x[n-3]")
plt.xlabel("Frequency index k")
plt.ylabel("|H[k]|")
plt.grid()
plt.show()