import numpy as np
import matplotlib.pyplot as plt

def interpolation_lagrange(X, Y):
    n = len(X)
    print("--- 1. Les Polynômes de base de Lagrange L_i(x) ---")
    
    polynome_final = ""
    
    for i in range(n):
        generateur_num = ""
        denominateur = 1.0
        
        for j in range(n):
            if i != j:
                generateur_num += f"(x - {X[j]})"
                denominateur = denominateur * (X[i] - X[j])
                
        L_i = f"{generateur_num} / {denominateur:.4f}"
        print(f"L_{i}(x) = {L_i}")
        
        terme = f"{Y[i]} * [{L_i}]"
        if i == 0:
            polynome_final += terme
        else:
            if Y[i] >= 0:
                polynome_final += f" + {terme}"
            else:
                polynome_final += f" - {abs(Y[i])} * [{L_i}]"
                
    print("\n--- 2. Le Polynôme d'interpolation final P(x) ---")
    print(f"P(x) = {polynome_final}")

if __name__ == "__main__":
    X_points = [0, 1, 2, 3]
    Y_points = [1, 3, 2, 4]
    
    print("Points donnés :")
    for i in range(len(X_points)):
        print(f"Point {i}: ({X_points[i]}, {Y_points[i]})")
    print("\n")
    
    interpolation_lagrange(X_points, Y_points)