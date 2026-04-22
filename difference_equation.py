import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [0] * len(x)

for n in range(len(x)):
    if n == 0:
        y[n] = x[n]
    else:
        y[n] = 0.5 * y[n-1] + x[n]

plt.stem(y)
plt.title("Difference Equation Output")
plt.xlabel("n")
plt.ylabel("y[n]")
plt.grid()
plt.show()