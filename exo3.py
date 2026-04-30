import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return 2 * x * np.cos(2 * x) - (x + 1)**2


x = np.linspace(-4, 2, 500)
y = f(x)

plt.figure(figsize=(8, 5))
plt.plot(x, y, 'b-', label='f(x)')
plt.axhline(0, color='black', linestyle='--')
plt.title("f(x) = 2x cos(2x) - (x + 1)^2")
plt.grid(True)
plt.legend()
plt.show()


def dichotomie(a, b, tol):
    print(f"\nDichotomie interval [{a}, {b}]:")
    
    iteration = 1
    while abs(b - a) > tol:
        c = (a + b) / 2
        erreur = abs(b - a)
        
        print(f"{iteration}\t[{round(a, 5)}, {round(b, 5)}]\t{round(c, 5)}\t{round(erreur, 5)}")
        
        if np.sign(f(a)) != np.sign(f(c)):
            b = c 
        else:
            a = c 
            
        iteration += 1

# test the two intervals
dichotomie(-3, -2, 1e-5)
dichotomie(-1, 0, 1e-5)
