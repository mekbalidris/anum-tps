import numpy as np
import matplotlib.pyplot as plt


def f1(x):
    return x**3 - 7 * x**2 + 14 * x - 6


def f2(x):
    return np.exp(x) * np.sin(x) - 2


def f3(x):
    return 2 * x + 3 * np.cos(x) - np.exp(x)


def f4(x):
    return x - 2 ** (-x)


def f5(x):
    return x**2 - 4 * x + 4 - np.log(x)


X = np.linspace(0.1, 5, 100)
fig, axss = plt.subplots(2, 3, figsize=(12, 5))


def getRoots(axs, f, x, a, b, lbl, color):
    y = f(x)    
    ax = axs[a, b]
    ax.plot(x, y, color=color, label="f1")
    ax.set_title(lbl)
    ax.axhline()

    roots_f = []
    for i in range(len(x) - 1):
        if np.sign(y[i]) != np.sign(y[i + 1]):

            root_x = (x[i] + x[i + 1]) / 2
            roots_f.append(root_x)
            ax.scatter(root_x, 0, color="black", zorder=5)

    ax.legend()


functions = [f1, f2, f3, f4, f5]
labels = [
    "f1: Polynomial",
    "f2: Exp * Sin",
    "f3: Trig/Exp Mix",
    "f4: Exponential",
    "f5: Log/Poly",
]

functions = [f1, f2, f3, f4, f5]
labels = [
    "f1: Polynomial",
    "f2: Exp * Sin",
    "f3: Trig/Exp Mix",
    "f4: Exponential",
    "f5: Log/Poly",
]
colors = ["blue", "red", "green", "orange", "purple"]

for i, (func, lbl) in enumerate(zip(functions, labels)):
    row = i // 3
    col = i % 3
    getRoots(axss, func, X, row, col, lbl, colors[i])

axss[1, 2].axis("off")


plt.tight_layout()
plt.show()
