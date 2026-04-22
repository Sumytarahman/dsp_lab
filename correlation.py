import matplotlib.pyplot as plt

# Signals
x = [1, 2, 3, 4]
h = [1, 0, -1]

M = len(x)
N = len(h)

# Output length = M + N - 1
y = [0] * (M + N - 1)

# Correlation (manual)
for n in range(M + N - 1):
    for k in range(M):
        if 0 <= k + n - (N - 1) < N:
            y[n] += x[k] * h[k + n - (N - 1)]

# Plot
plt.stem(y)
plt.title("Correlation Output")
plt.xlabel("Lag")
plt.ylabel("Amplitude")
plt.grid()
plt.show()

print("Correlation =", y)