 #Generate a 30 Hz sine wave sampled at 100 Hz. Compute and plot the magnitude spectrum using DFT.
 # Then repeat the process for a 70 Hz sine wave sampled at 100 Hz and compare the frequency spectra.

import numpy as np
import matplotlib.pyplot as plt

fs = 100   # sampling frequency
N = 100    # number of samples

n = np.arange(N)
t = n / fs

# Signals
x1 = np.sin(2 * np.pi * 30 * t)   # 30 Hz
x2 = np.sin(2 * np.pi * 80 * t)   # 70 Hz

# ----------- DFT FUNCTION -----------
def DFT(x):
    N = len(x)
    X = np.zeros(N, dtype=complex)
    
    for k in range(N):
        for n in range(N):
            X[k] += x[n] * np.exp(-1j * 2 * np.pi * k * n / N)
    
    return X

# Compute DFT
X1 = DFT(x1)
X2 = DFT(x2)
N1=len(X1)
N2=len(X2)

# Frequency axis
k1 = np.arange(N1)
k2 = np.arange(N2)



mag1 = np.abs(X1)
mag2 = np.abs(X2)

# ----------- PLOT -----------
plt.figure(figsize=(10,5))

plt.subplot(2,1,1)
plt.stem(k1, mag1)
plt.title("DFT Magnitude Spectrum of 30 Hz Signal")
plt.xlabel("Frequency (Hz)")
plt.ylabel("|X[k]|")
plt.grid()

plt.subplot(2,1,2)
plt.stem(k2, mag2)
plt.title("DFT Magnitude Spectrum of 70 Hz Signal")
plt.xlabel("Frequency (Hz)")
plt.ylabel("|X[k]|")
plt.grid()

plt.tight_layout()
plt.show()