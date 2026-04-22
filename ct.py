import numpy as np
import matplotlib.pyplot as plt

# -------- Convolution --------
def conv(x, h):
    M = len(x)   # length of x[n]
    N = len(h)   # length of h[n]
    
    y = [0] * (M + N - 1)

    for n in range(M + N - 1):
        for k in range(M):
            if 0 <= n-k < N:
                y[n] += x[k] * h[n-k]
    return np.array(y)


# -------- DFT --------
def dft(x):
    N = len(x)
    X = [0]*N
    
    for k in range(N):
        s = 0
        for n in range(N):
            s += x[n] * np.exp(-2j*np.pi*k*n/N)
        X[k] = s
    return np.array(X)


# -------- IDFT --------
def idft(X):
    N = len(X)
    x = [0]*N
    
    for n in range(N):
        s = 0
        for k in range(N):
            s += X[k] * np.exp(2j*np.pi*k*n/N)
        x[n] = s / N
    return np.array(x)


# -------- Signals --------
x = [1, 2, 3]
h = [1, 1]

# -------- Convolution --------
y1 = conv(x, h)

# -------- Zero Padding --------
L = len(y1)   # total length

x_pad = x + [0]*(L - len(x))
h_pad = h + [0]*(L - len(h))

# -------- DFT Method --------
X = dft(x_pad)
H = dft(h_pad)

Y = X * H

y2 = idft(Y)

# -------- Print --------
print("Convolution:", y1)
print("DFT Method:", np.round(np.real(y2)))

# -------- Plot --------
plt.figure(figsize=(10,8))

plt.subplot(4,1,1)
plt.stem(x)
plt.title("x[n]")

plt.subplot(4,1,2)
plt.stem(h)
plt.title("h[n]")

plt.subplot(4,1,3)
plt.stem(y1)
plt.title("Time Domain Convolution")

plt.subplot(4,1,4)
plt.stem(np.real(y2))
plt.title("DFT → Multiply → IDFT")

plt.tight_layout()
plt.show()