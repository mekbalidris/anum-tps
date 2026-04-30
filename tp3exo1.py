import numpy as np

def analyser_matrice(A):
    print("--- 1. Analyse de la matrice A ---")
    
    norme_1 = np.max(np.sum(np.abs(A), axis=0))
    print(f"Norme 1 (||A||_1) = {norme_1}")
    
    norme_inf = np.max(np.sum(np.abs(A), axis=1))
    print(f"Norme Infini (||A||_inf) = {norme_inf}")
    
    valeurs_propres = np.linalg.eigvals(A)
    rayon_spectral = np.max(np.abs(valeurs_propres))
    print(f"Rayon Spectral rho(A) = {rayon_spectral:.4f}\n")
    
    return norme_1, norme_inf, rayon_spectral

def jacobi(A, b, X0, epsilon, max_iter=100):
    print("--- 2. Algorithme de Jacobi ---")
    
    D = np.diag(np.diag(A))
    E = -np.tril(A, -1)
    F = -np.triu(A, 1)
    
    D_inv = np.linalg.inv(D)
    J = np.dot(D_inv, (E + F))
    c = np.dot(D_inv, b)
    
    print("Matrice d'itération de Jacobi (J) :")
    print(np.round(J, 4))
    
    rho_J = np.max(np.abs(np.linalg.eigvals(J)))
    print(f"\nCondition de convergence : rho(J) = {rho_J:.4f}")
    if rho_J < 1:
        print("-> Condition vérifiée : La méthode converge.")
    else:
        print("-> Condition NON vérifiée : La méthode risque de diverger.")
        
    norme_J = np.linalg.norm(J, np.inf) 
    
    X_old = X0
    print("\nSuite vectorielle des itérations (X^k) :")
    
    for k in range(1, max_iter + 1):
        X_new = np.dot(J, X_old) + c
        
        diff_consecutive = np.linalg.norm(X_new - X_old, np.inf)
        
        if norme_J < 1:
            estimation_erreur = (norme_J / (1 - norme_J)) * diff_consecutive
        else:
            estimation_erreur = float('inf')
            
        print(f"Itération {k} : X = {np.round(X_new.flatten(), 6)}")
        
        if diff_consecutive < epsilon:
            print(f"\nArrêt (Différence consécutive) atteint à l'itération {k}")
            break
            
        X_old = X_new
        
    return X_new

def gauss_seidel(A, b, X0, epsilon, max_iter=100):
    print("\n--- 3. Algorithme de Gauss-Seidel ---")
    
    D = np.diag(np.diag(A))
    E = -np.tril(A, -1)
    F = -np.triu(A, 1)
    
    D_minus_E_inv = np.linalg.inv(D - E)
    GS = np.dot(D_minus_E_inv, F)
    c = np.dot(D_minus_E_inv, b)
    
    print("Matrice d'itération de Gauss-Seidel (GS) :")
    print(np.round(GS, 4))
    
    rho_GS = np.max(np.abs(np.linalg.eigvals(GS)))
    print(f"\nCondition de convergence : rho(GS) = {rho_GS:.4f}")
    if rho_GS < 1:
        print("-> Condition vérifiée : La méthode converge.")
    else:
        print("-> Condition NON vérifiée : La méthode risque de diverger.")
        
    norme_GS = np.linalg.norm(GS, np.inf)
    
    X_old = X0
    print("\nSuite vectorielle des itérations (X^k) :")
    
    for k in range(1, max_iter + 1):
        X_new = np.dot(GS, X_old) + c
        
        diff_consecutive = np.linalg.norm(X_new - X_old, np.inf)
        
        print(f"Itération {k} : X = {np.round(X_new.flatten(), 6)}")
        
        if diff_consecutive < epsilon:
            print(f"\nArrêt atteint à l'itération {k}")
            break
            
        X_old = X_new
        
    return X_new

if __name__ == "__main__":
    A = np.array([[4.0, 1.0, 0.0],
                  [1.0, 4.0, 1.0],
                  [0.0, 1.0, 4.0]])
                  
    b = np.array([[1.0],
                  [2.0],
                  [-1.0]])
                  
    X0 = np.array([[0.0],
                   [0.0],
                   [0.0]])
                   
    epsilon = 1e-5

    analyser_matrice(A)
    jacobi(A, b, X0, epsilon)
    gauss_seidel(A, b, X0, epsilon)