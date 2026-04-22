# Generates different signals:
#a. a 10 Hz sine wave
#b. a 10 Hz square wave
#c. a 20 Hz sine wave
#Compute and plot
#auto of (a
#cross-correlation (between a and b)
#cross-correlation (between a and c)
#Explain the findings.

import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# Manual correlation function
# -----------------------------
def correlation(x, y):
    N = len(x)
    result = []

    # lags from -(N-1) to (N-1)
    for lag in range(-N + 1, N):
        sum_val = 0

        for n in range(N):
            if 0 <= n - lag < N:
                sum_val += x[n] * y[n - lag]

        result.append(sum_val)

    return np.array(result)

# -----------------------------
# Parameters
# -----------------------------
fs = 1000
t = np.arange(0, 1, 1/fs)

# -----------------------------
# Signals
# -----------------------------
a = np.sin(2 * np.pi * 10 * t)           # 10 Hz sine
b = np.sign(np.sin(2 * np.pi * 10 * t))  # 10 Hz square
c = np.sin(2 * np.pi * 20 * t)           # 20 Hz sine

# -----------------------------
# Correlations (manual)
# -----------------------------
auto_a = correlation(a, a)
cross_ab = correlation(a, b)
cross_ac = correlation(a, c)

# Lag axis
lags = np.arange(-len(a)+1, len(a))

# -----------------------------
# Plot
# -----------------------------
plt.figure(figsize=(12, 8))

# Autocorrelation
plt.subplot(3,1,1)
plt.plot(lags, auto_a)
plt.title("Autocorrelation of 10 Hz Sine (a)")
plt.xlabel("Lag")
plt.ylabel("Correlation")
plt.grid()

# Cross (a vs b)
plt.subplot(3,1,2)
plt.plot(lags, cross_ab)
plt.title("Cross-correlation: 10 Hz Sine vs 10 Hz Square")
plt.xlabel("Lag")
plt.ylabel("Correlation")
plt.grid()

# Cross (a vs c)
plt.subplot(3,1,3)
plt.plot(lags, cross_ac)
plt.title("Cross-correlation: 10 Hz Sine vs 20 Hz Sine")
plt.xlabel("Lag")
plt.ylabel("Correlation")
plt.grid()

plt.tight_layout()
plt.show()