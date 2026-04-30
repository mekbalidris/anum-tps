
import numpy as np
import matplotlib.pyplot as plt

# Define the functions for each equation
def eq1_f(x): return x**2 - 1
def eq1_g(x): return np.log(x)

def eq2_f(x): return 2 * np.exp(-x)
def eq2_g(x): return 1/(x+2) + 1/(x+1)

def eq3_f(x): return np.cos(x)
def eq3_g(x): return x**2 + x

def eq4_f(x): return np.exp(x) - 2
def eq4_g(x): return np.cos(np.exp(x) - 2)

def eq5_f(x): return x
def eq5_g(x): return np.sqrt(6*x - 4) / 5 

# List of equations: (f(x), g(x), domain, title)
equations = [
    (eq1_f, eq1_g, np.linspace(0.1, 3, 500), "x^2 - 1 = ln(x)"),
    (eq2_f, eq2_g, np.linspace(-0.5, 3, 500), "2e^{-x} = 1/(x+2) + 1/(x+1)"),
    (eq3_f, eq3_g, np.linspace(-3, 2, 500), "cos(x) = x^2 + x"),
    (eq4_f, eq4_g, np.linspace(-2, 2, 500), "e^x - 2 = cos(e^x - 2)"),
    (eq5_f, eq5_g, np.linspace(0.67, 3, 500), "x = sqrt(6x - 4) / 5") 
]


fig, axs = plt.subplots(5, 2, figsize=(14, 20))

for i, (f, g, x, title) in enumerate(equations):
    
    y1 = f(x)
    y2 = g(x)
    y_diff = y1 - y2

    # Left column: Intersection of curves
    ax1 = axs[i, 0]
    ax1.plot(x, y1, 'b-', label='Gauche')
    ax1.plot(x, y2, 'g-', label='Droite')
    ax1.set_title(f"Intersection: {title}")
    ax1.grid(True)
    ax1.legend()

    # Right column: f(x) - g(x) = 0
    ax2 = axs[i, 1]
    ax2.plot(x, y_diff, 'purple', label='f(x) - g(x)')
    ax2.axhline(0, color='black', linestyle='--')
    ax2.set_title("Racines: f(x) - g(x) = 0")
    ax2.grid(True)
    ax2.legend()

    # Root finding and labeling
    for j in range(len(x) - 1):
        if np.sign(y_diff[j]) != np.sign(y_diff[j + 1]):
            root_x = (x[j] + x[j + 1]) / 2
            root_y = f(root_x)
            
            ax1.scatter(root_x, root_y, color='red', s=60, zorder=5)
            ax2.scatter(root_x, 0, color='red', s=60, zorder=5)

plt.tight_layout()
plt.show()