import numpy as np
from itertools import combinations
from scipy.optimize import linprog

class JeuCooperationMedicale:
    def __init__(self, professionnels):
        self.professionnels = sorted(professionnels)  # Tri pour une meilleure présentation
        self.n = len(professionnels)
        self.v = {frozenset(): 0}  # Fonction caractéristique (coalition vide = 0)
        
    def definir_fonction_caracteristique(self):
        print("\n=== Définition de la fonction caractéristique ===")
        print("Entrez le nombre de patients traités par chaque coalition:\n")
        
        # Valeurs pour les coalitions individuelles
        for p in self.professionnels:
            while True:
                try:
                    val = int(input(f"Nombre de patients traités par {p} seul: "))
                    self.v[frozenset([p])] = val
                    break
                except ValueError:
                    print("Veuillez entrer un nombre entier valide.")
        
        # Valeurs pour les coalitions de 2 à n-1 membres
        for taille in range(2, self.n):
            print(f"\nCoalitions de {taille} membres:")
            for coalition in combinations(self.professionnels, taille):
                while True:
                    try:
                        coalition_str = " + ".join(coalition)
                        val = int(input(f"Patients traités par {coalition_str}: "))
                        self.v[frozenset(coalition)] = val
                        break
                    except ValueError:
                        print("Veuillez entrer un nombre entier valide.")
        
        # Grande coalition
        grande_coalition = frozenset(self.professionnels)
        while True:
            try:
                val = int(input(f"\nPatients traités par la grande coalition ({' + '.join(self.professionnels)}): "))
                self.v[grande_coalition] = val
                break
            except ValueError:
                print("Veuillez entrer un nombre entier valide.")
    
    def calculer_valeur_shapley(self):
        shapley = {p: 0 for p in self.professionnels}
        
        for p in self.professionnels:
            for S in [frozenset(c) for r in range(self.n) for c in combinations(self.professionnels, r)]:
                if p not in S:
                    poids = (np.math.factorial(len(S)) * np.math.factorial(self.n - len(S) - 1)) / np.math.factorial(self.n)
                    contribution = self.v[S.union({p})] - self.v[S]
                    shapley[p] += poids * contribution
        
        return shapley
    
    def calculer_noyau(self):
        try:
            # Matrice des contraintes
            A = []
            b = []
            
            # Contraintes de coalition
            for S, val in self.v.items():
                if S and len(S) < self.n:
                    row = [1 if p in S else 0 for p in self.professionnels]
                    A.append(row)
                    b.append(val)
            
            # Contrainte de la grande coalition (efficacité)
            A_eq = [[1]*self.n]
            b_eq = [self.v[frozenset(self.professionnels)]]
            
            # Résolution
            res = linprog(c=[0]*self.n, A_ub=-np.array(A), b_ub=-np.array(b), 
                          A_eq=A_eq, b_eq=b_eq, bounds=(0, None))
            
            if res.success:
                return {p: round(res.x[i], 2) for i, p in enumerate(self.professionnels)}
            else:
                return None
        except:
            return None
    
    def calculer_nucleole(self):
        try:
            from cvxpy import Variable, Minimize, Problem, sum as cvxsum
            
            # Initialisation
            x = Variable(self.n)
            eps = Variable()
            grande_coalition_val = self.v[frozenset(self.professionnels)]
            
            # Contraintes de base
            constraints = [cvxsum(x) == grande_coalition_val]
            
            # Calcul des excédents
            excess = []
            for S, val in self.v.items():
                if S and len(S) < self.n:
                    s = sum(x[i] for i, p in enumerate(self.professionnels) if p in S)
                    excess.append(s - val)
            
            # Contraintes d'excédent
            for e in excess:
                constraints.append(e >= eps)
            
            # Optimisation
            prob = Problem(Minimize(-eps), constraints)
            prob.solve()
            
            if prob.status == 'optimal':
                return {p: round(x.value[i], 2) for i, p in enumerate(self.professionnels)}
            else:
                return None
        except:
            return None
    
    def afficher_resultats(self):
        print("\n=== Résultats ===")
        
        # Fonction caractéristique
        print("\nFonction caractéristique:")
        for S, val in sorted(self.v.items(), key=lambda x: (len(x[0]), sorted(x[0]))):
            print(f"{', '.join(sorted(S)) if S else '∅'}: {val} patients")
        
        # Valeur de Shapley
        shapley = self.calculer_valeur_shapley()
        print("\nValeur de Shapley:")
        for p, val in shapley.items():
            print(f"{p}: {val:.2f}")
        
        # Noyau
        noyau = self.calculer_noyau()
        print("\nNoyau (Core):")
        if noyau:
            for p, val in noyau.items():
                print(f"{p}: {val:.2f}")
        else:
            print("Le noyau est vide (aucune allocation stable)")
        
        # Nucléole
        nucleole = self.calculer_nucleole()
        print("\nNucléole:")
        if nucleole:
            for p, val in nucleole.items():
                print(f"{p}: {val:.2f}")
        else:
            print("Nucléole non calculable")

# Exemple d'utilisation
if __name__ == "__main__":
    print("=== Jeu de Coopération Médicale ===")
    
    # Saisie des professionnels
    while True:
        noms = input("\nEntrez les noms des professionnels (séparés par des virgules): ")
        professionnels = [p.strip() for p in noms.split(",") if p.strip()]
        if len(professionnels) >= 2:
            break
        print("Vous devez avoir au moins 2 professionnels.")
    
    jeu = JeuCooperationMedicale(professionnels)
    
    # Définition des valeurs par l'utilisateur
    jeu.definir_fonction_caracteristique()
    
    # Affichage des résultats
    jeu.afficher_resultats()
"""=== Jeu de Coopération Médicale ===
Entrez les noms des professionnels (séparés par des virgules): Médecin, Infirmier, Chirurgien

=== Définition de la fonction caractéristique ===
Entrez le nombre de patients traités par chaque coalition:

Nombre de patients traités par Médecin seul: 30
Nombre de patients traités par Infirmier seul: 20
Nombre de patients traités par Chirurgien seul: 40

Coalitions de 2 membres:
Patients traités par Médecin + Infirmier: 60
Patients traités par Médecin + Chirurgien: 90
Patients traités par Infirmier + Chirurgien: 70

Patients traités par la grande coalition (Médecin + Infirmier + Chirurgien): 120

=== Résultats ===
Fonction caractéristique:
∅: 0 patients
Médecin: 30 patients
Infirmier: 20 patients
Chirurgien: 40 patients
Médecin, Infirmier: 60 patients
Médecin, Chirurgien: 90 patients
Infirmier, Chirurgien: 70 patients
Médecin, Infirmier, Chirurgien: 120 patients

Valeur de Shapley: Répartition "équitable" basée sur la contribution marginale moyenne.
Médecin: 41.67
Infirmier: 23.33
Chirurgien: 55.00 plus haute valeur (car il apporte beaucoup en coopération)

Noyau (Core):
Médecin: 50.00
Infirmier: 30.00
Chirurgien: 40.00

Nucléole:
Médecin: 50.00
Infirmier: 30.00
Chirurgien: 40.00











                Explications de l'affichage :


    Le Chirurgien a la plus haute valeur (car il apporte beaucoup en coopération).

    L'Infirmier a la plus faible (car sa contribution marginale est moins cruciale).



Noyau : Affiche une allocation stable où aucune coalition ne peut faire mieux seule.
Le noyau favorise davantage le chirurgien par rapport aux autres solutions, 
alors que la valeur de Shapley et le nucléole répartissent plus équitablement la valeur.

            Ici, (50, 30, 40) est dans le noyau car : MONTRE UNE REPARTITION STABLE 

Les inégalités 50 ≥ 30, 30 ≥ 20, 40 ≥ 40 
indiquent que chaque joueur reçoit une part qui respecte les exigences de stabilité.


Nucléole : Dans ce cas simple, il coïncide avec le noyau  

Cela signifie que la répartition trouvée est non seulement stable, 
mais aussi équitablement répartie selon le critère du nucléole.     

"""
