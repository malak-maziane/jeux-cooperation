# Jeu de Coopération Médicale (Medical Cooperative Game)

Ce projet est une application pratique de la **Théorie des Jeux Coopératifs** dans le domaine médical. Il permet de modéliser et de résoudre des problèmes de répartition de charge de travail, de bénéfices ou de patients entre différents professionnels de la santé travaillant en coalition (par exemple : Médecins, Infirmiers, Chirurgiens).

## 🎯 Objectif et Démarche du Projet

L'objectif principal est de déterminer une répartition juste, équitable et stable de la charge de travail (ou des gains) lorsque plusieurs acteurs de la santé coopèrent pour traiter un groupe de patients. 

Le programme modélise ces interactions à l'aide d'une **fonction caractéristique**, qui associe à chaque coalition (sous-groupe de professionnels) une valeur représentant ce qu'elle peut accomplir seule (par exemple, le nombre de patients qu'elle peut traiter).

À partir de ces données, le programme calcule plusieurs concepts de solution fondamentaux en théorie des jeux coopératifs :
1. **La Valeur de Shapley** : Propose une répartition "équitable" basée sur la contribution marginale moyenne de chaque professionnel à toutes les coalitions possibles.
2. **Le Noyau (Core)** : Cherche une allocation stable où aucune sous-coalition n'a intérêt à se séparer du groupe principal pour travailler seule.
3. **Le Nucléole** : Trouve l'allocation qui minimise le plus grand "mécontentement" (excédent) parmi toutes les coalitions possibles, garantissant souvent une solution unique et stable, particulièrement utile si le noyau est vide ou très grand.

## ⚙️ Fonctionnalités Détaillées

- **Définition dynamique des acteurs** : L'utilisateur peut saisir autant de professionnels de la santé qu'il le souhaite (minimum 2).
- **Saisie interactive de la fonction caractéristique** : Le script guide l'utilisateur pour saisir les performances de chaque acteur seul, de chaque sous-groupe possible, jusqu'à la grande coalition (tous les acteurs réunis).
- **Calcul mathématique avancé** :
  - **Shapley** : Utilise la combinatoire et les factorielles pour déterminer les poids marginaux exacts.
  - **Noyau** : Formule le problème sous la forme d'un programme linéaire et le résout via la méthode du simplexe (grâce à `scipy.optimize.linprog`).
  - **Nucléole** : Formule le problème d'optimisation lexicographique des excédents et le résout grâce à la bibliothèque d'optimisation convexe `cvxpy`.
- **Affichage clair et pédagogique** : Synthèse de la fonction caractéristique, suivie de la comparaison directe des résultats pour chaque concept de solution, permettant une interprétation rapide.

## 🛠️ Technologies Utilisées

- **Python 3** : Langage principal du script.
- **NumPy** : Pour les calculs mathématiques et la gestion de la fonction de factorielle.
- **SciPy (`scipy.optimize.linprog`)** : Utilisé pour résoudre le système d'inéquations linéaires permettant de trouver si le Noyau est non vide, et proposer une allocation du Noyau.
- **CVXPY** : Bibliothèque robuste d'optimisation convexe pour configurer et minimiser l'excédent (eps) nécessaire au calcul du Nucléole.
- **Itertools** : Génération des combinaisons pour former toutes les sous-coalitions possibles.

## 🚀 Installation et Utilisation

### Prérequis
Assurez-vous d'avoir Python 3 installé. Vous aurez également besoin des bibliothèques mathématiques suivantes :

```bash
pip install numpy scipy cvxpy
```

### Lancement
Exécutez simplement le script principal :

```bash
python jeuxcoopmedok.py
```

### Exemple de déroulement
1. Le programme vous demande d'entrer les acteurs (ex: `Médecin, Infirmier, Chirurgien`).
2. Vous entrez le nombre de patients traités pour chaque individu seul (ex: 30, 20, 40).
3. Vous entrez le nombre de patients pour toutes les paires (ex: 60, 90, 70).
4. Vous entrez le nombre total pour la grande coalition (ex: 120).
5. Le programme calcule instatanément la Valeur de Shapley, un point dans le Noyau (s'il existe), et le Nucléole.

## 📂 Structure du Projet

```text
.
├── jeuxcoopmedok.py  # Script principal contenant la logique mathématique (Shapley, Noyau, Nucléole)
├── README.md         # Documentation détaillée du projet
└── LICENSE           # Licence MIT du projet
```

## 📝 Licence

Ce projet est sous licence MIT. Veuillez consulter le fichier [LICENSE](LICENSE) pour plus de détails.
