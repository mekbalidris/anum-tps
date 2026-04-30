def interpolation_newton(X, Y):
    n = len(X)
    
    tableau = [[0.0 for j in range(n)] for i in range(n)]
    
    for i in range(n):
        tableau[i][0] = Y[i]
        
    for j in range(1, n):
        for i in range(n - j):
            numerateur = tableau[i+1][j-1] - tableau[i][j-1]
            denominateur = X[i+j] - X[i]
            tableau[i][j] = numerateur / denominateur
            
    print("--- 1. Tableau des Différences Divisées ---")
    entete = "X\tY"
    for k in range(1, n):
        entete += f"\tOrdre {k}"
    print(entete)
    print("-" * 50)
    
    for i in range(n):
        ligne = f"{X[i]}\t"
        for j in range(n - i):
            ligne += f"{tableau[i][j]:.4f}\t"
        print(ligne)

    print("\n--- 2. Le Polynôme d'interpolation final P(x) ---")
    
    coefficients = [tableau[0][j] for j in range(n)]
    
    polynome_final = f"{coefficients[0]:.4f}"
    terme_x = ""
    
    for k in range(1, n):
        terme_x += f"(x - {X[k-1]})"
        
        coef = coefficients[k]
        if coef >= 0:
            polynome_final += f" + {coef:.4f} * {terme_x}"
        else:
            polynome_final += f" - {abs(coef):.4f} * {terme_x}"
            
    print(f"P(x) = {polynome_final}")


if __name__ == "__main__":
    X_points = [0, 1, 2, 3]
    Y_points = [1, 3, 2, 4]
    
    interpolation_newton(X_points, Y_points)