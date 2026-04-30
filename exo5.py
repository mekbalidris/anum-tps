import math
import matplotlib.pyplot as plt
import numpy as np

def f(x):
    return math.exp(x) + (x**2)/2 + x - 1

def f_prime(x):
    return math.exp(x) + x + 1

def newton(x_depart, epsilon):
    x0 = x_depart
    erreur = 1.0
    iterations_x = [x0]
    n = 0
    
    print(f"--- Newton partant de x0 = {x_depart} ---")
    print(" n |    x_n    |   f(x_n)  |  Erreur")
    print("-" * 40)
    
    while erreur > epsilon:
        x1 = x0 - (f(x0) / f_prime(x0))
        
        erreur = abs(x1 - x0)
        
        print(f"{n:2d} | {x1:.6f} | {f(x1):.6f} | {erreur:.6f}")
        
        iterations_x.append(x1)
        x0 = x1
        n = n + 1
        
    print(f"Solution finale s = {x0:.6f} trouvée en {n} itérations.\n")
    return iterations_x

pts_newton_moins_1 = newton(-1, 1e-5)

pts_newton_1 = newton(1, 1e-5)

x_val = np.linspace(-1.5, 2.5, 100)
y_val = [f(val) for val in x_val]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

ax1.plot(x_val, y_val, label="f(x)", color="blue")
ax1.axhline(0, color='black', linewidth=1)
ax1.set_title("1ere Fenêtre : Algorithme de Dichotomie")
ax1.scatter([-1, 1, 0, -0.5], [f(-1), f(1), f(0), f(-0.5)], color='red', zorder=5)
ax1.legend()

ax2.plot(x_val, y_val, label="f(x)", color="blue")
ax2.axhline(0, color='black', linewidth=1)
ax2.set_title("2eme Fenêtre : Algorithme de Newton")

y_newton = [f(val) for val in pts_newton_moins_1]
ax2.plot(pts_newton_moins_1, y_newton, 'rx--', label="Itérations Newton (x0=-1)")
ax2.scatter(0, 0, color='green', s=100, label="Solution Optimale (0)")
ax2.legend()

plt.show()