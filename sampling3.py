#Generate a 10 Hz sine wave sampled at 100 Hz, for 1 second.
#Compute and plot the DFT.
#Repeat with a duration of 0.95 s (non integer number of cycles).
#Compare the spectra.
#Apply a Hamming window (on 0.95 signal) and compute the DFT.
#Compare the spectra.

import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# Manual DFT function
# -----------------------------
def dft(x):
    N = len(x)
    X = np.zeros(N, dtype=complex)

    for k in range(N):
        for n in range(N):
            X[k] += x[n] * np.exp(-1j * 2 * np.pi * k * n / N)

    return X

# -----------------------------
# Manual Hamming window
# -----------------------------
def hamming_window(N):
    w = np.zeros(N)
    for n in range(N):
        w[n] = 0.54 - 0.46 * np.cos((2 * np.pi * n) / (N - 1))
    return w

# -----------------------------
# Parameters
# -----------------------------
fs = 100
f = 10

# -----------------------------
# Case 1: 1 second signal
# -----------------------------
t1 = np.arange(0, 1, 1/fs)
x1 = np.sin(2 * np.pi * f * t1)

X1 = dft(x1)
N1 = len(X1)
k1 = np.arange(N1)

# -----------------------------
# Case 2: 0.95 second signal
# -----------------------------
t2 = np.arange(0, 0.95, 1/fs)
x2 = np.sin(2 * np.pi * f * t2)

X2 = dft(x2)
N2 = len(X2)
k2 = np.arange(N2)

# -----------------------------
# Apply Hamming window
# -----------------------------
w = hamming_window(N2)
x2_windowed = x2 * w

X2_win = dft(x2_windowed)

# -----------------------------
# Plot
# -----------------------------
plt.figure(figsize=(12, 8))

# Clean spectrum
plt.subplot(3, 1, 1)
plt.stem(k1, np.abs(X1))
plt.title("DFT - 1 sec signal (Clean Spectrum)")
plt.xlabel("DFT Index (k)")
plt.ylabel("Magnitude")

# Leakage spectrum
plt.subplot(3, 1, 2)
plt.stem(k2, np.abs(X2))
plt.title("DFT - 0.95 sec signal (Spectral Leakage)")
plt.xlabel("DFT Index (k)")
plt.ylabel("Magnitude")

# Windowed spectrum
plt.subplot(3, 1, 3)
plt.stem(k2, np.abs(X2_win))
plt.title("DFT after Manual Hamming Window")
plt.xlabel("DFT Index (k)")
plt.ylabel("Magnitude")

plt.tight_layout()
plt.show()