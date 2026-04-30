import numpy as np


def phi(x):
    return np.sqrt(np.log(1 + x))


def point_fix(g, k, x0, eps, max_iter):
    print("Iter\tx_n\t\tErreur")
    
    x_n = x0
    for iteration in range(1, max_iter + 1):
        x_next = g(x_n)
        
        error = (k / (1 - k)) * abs(x_next - x_n)
        
        print(f"{iteration}\t{round(x_next, 6)}\t{round(error, 6)}")
            
        if error < eps:
            print(f"\n>> racine approchee finale : {round(x_next, 6)}")
            return
            
        x_n = x_next


# x0 = 0.5, k = 0.52, precision = 10^-5
point_fix(phi, 0.52, 0.5, 1e-5, 50)