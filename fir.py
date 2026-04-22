import matplotlib.pyplot as plt

# Input signal
x = [1, 2, 3, 4, 5]

# FIR filter coefficients (Impulse response)
h = [0.2, 0.2, 0.2, 0.2, 0.2]   # moving average filter

M = len(x)
N = len(h)

# Output signal
y = [0] * (M + N - 1)

# Convolution (FIR filtering)
for n in range(M + N - 1):
    for k in range(M):
        if 0 <= n - k < N:
            y[n] += x[k] * h[n - k]

# Plot output
plt.stem(y)
plt.title("FIR Filter Output")
plt.xlabel("n")
plt.ylabel("y[n]")
plt.grid()
plt.show()

print("FIR Output:", y)