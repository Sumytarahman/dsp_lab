import numpy as np
import matplotlib.pyplot as plt

# -------- Given Parameters --------
fs = 8000
fc = 1000
N = 21

fc_norm = fc / fs

# -------- Ideal Impulse Response --------
n = np.arange(N)
M = (N - 1) // 2

h_ideal = np.zeros(N)

for i in range(N):
    if i == M:
        h_ideal[i] = 2 * fc_norm
    else:
        h_ideal[i] = np.sin(2 * np.pi * fc_norm * (i - M)) / (np.pi * (i - M))

# -------- Hamming Window --------
w = 0.54 - 0.46 * np.cos(2 * np.pi * n / (N - 1))

# -------- Apply Window --------
h = h_ideal * w


# -------- DFT Function --------
def dft(x):
    N = len(x)
    X = [0]*N
    
    for k in range(N):
        s = 0
        for n in range(N):
            s += x[n] * np.exp(-2j * np.pi * k * n / N)
        X[k] = s
        
    return np.array(X)


# -------- Zero Padding (better resolution) --------
L = 512
h_padded = np.zeros(L)
h_padded[:N] = h

# -------- Apply DFT --------
H = dft(h_padded)

# -------- Shift --------
H_shifted = np.roll(H, L//2)

freq = np.linspace(-fs/2, fs/2, L)


# -------- Plots --------
plt.figure(figsize=(12,8))

# Impulse Response
plt.subplot(3,1,1)
plt.stem(h)
plt.title("Impulse Response")

# Magnitude Response
plt.subplot(3,1,2)
plt.plot(freq, np.abs(H_shifted))
plt.title("Magnitude Response (DFT)")
plt.xlabel("Frequency (Hz)")

# Phase Response
plt.subplot(3,1,3)
plt.plot(freq, np.angle(H_shifted))
plt.title("Phase Response (DFT)")
plt.xlabel("Frequency (Hz)")

plt.tight_layout()
plt.show()