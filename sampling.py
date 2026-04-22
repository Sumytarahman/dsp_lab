import numpy as np
import matplotlib.pyplot as plt

# Continuous signal
t = np.linspace(0, 1, 1000)
x = np.sin(2 * np.pi * 5 * t)

# Sampling (continuous → discrete)
T = 0.05
ts = np.arange(0, 1, T)
xs = np.sin(2 * np.pi * 5 * ts)

# Plot
plt.plot(t, x, label="Continuous Signal")
plt.stem(ts, xs, linefmt='r-', markerfmt='ro', basefmt=' ')
plt.title("Continuous to Discrete (Sampling)")
plt.xlabel("Time")
plt.ylabel("Amplitude")
plt.legend()
plt.grid()
plt.show()