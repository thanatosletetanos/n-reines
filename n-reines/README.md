# Résolveur du problème des n reines

Ce programme résout le problème des n reines : placer n reines sur un échiquier de n × n cases sans qu'elles se menacent. Il utilise la logique propositionnelle, une formule CNF et le solveur SAT Glucose3 fourni par PySAT.

## Installation et utilisation

1. Installer Python (le programme a été testé avec Python 3.15).
2. Ouvrir un terminal dans le dossier du projet.
3. Installer la bibliothèque :

   ```powershell
   py -m pip install -r requirements.txt
   ```

4. Lancer le programme :

   ```powershell
   py main.py
   ```

Si la commande `py` n'est pas disponible, utiliser `python` à la place.

Indiquer le nombre de reines dans la fenêtre et cliquer sur **Résoudre**. L'échiquier affiche la solution obtenue, ou un message si aucune solution n'existe.

## Modélisation

La variable propositionnelle $x_{i,j}$ est vraie si une reine est placée à la ligne $i$ et à la colonne $j$. Les indices commencent à 1.

Chaque variable est représentée par un numéro positif :

```
numero = (ligne - 1) * n + colonne
```

Le numéro négatif représente la négation de la variable.

### Contraintes

- **Lignes :** si une case contient une reine, aucune autre case de la même ligne ne peut en contenir une. Pour deux colonnes distinctes $j$ et $k$, cela donne $x_{i,j} \rightarrow \neg x_{i,k}$.
- **Colonnes :** pour deux lignes distinctes $i$ et $k$, la contrainte est $x_{i,j} \rightarrow \neg x_{k,j}$.
- **Diagonales :** pour chaque distance positive $d$, on interdit les paires de cases $(i,j)$ et $(i+d,j+d)$ ainsi que $(i,j)$ et $(i+d,j-d)$ lorsqu'elles sont dans l'échiquier.
- **Existence :** chaque ligne doit contenir au moins une reine : $x_{i,1} \lor x_{i,2} \lor \cdots \lor x_{i,n}$.

Comme chaque ligne possède au moins une reine et au plus une reine, il y a exactement une reine par ligne, donc exactement n reines sur l'échiquier.

### Conversion en CNF

On utilise la règle d'élimination de l'implication :

$$p \rightarrow \neg q \equiv \neg p \lor \neg q$$

Les contraintes de ligne, de colonne et de diagonale se traduisent donc par des clauses composées de deux littéraux négatifs. Par exemple, pour n = 4, les cases (1,1) et (1,2) correspondent aux variables 1 et 2 : la clause `[-1, -2]` interdit de placer une reine sur ces deux cases en même temps.

La contrainte d'existence est déjà une disjonction de littéraux positifs. Pour la première ligne d'un échiquier de taille 4, elle correspond à `[1, 2, 3, 4]`.

La formule finale est la conjonction de toutes ces clauses. Dans PySAT, une clause est une liste d'entiers et la formule CNF est une liste de clauses.

### Résolution SAT

Le solveur Glucose3 reçoit la formule CNF. Si celle-ci est satisfiable, il renvoie un modèle : les variables positives du modèle indiquent les cases où placer les reines. Si la formule est insatisfiable, le programme affiche qu'aucune solution n'est possible.

## Organisation du code

| Fonction | Rôle |
|---|---|
| `numero_variable` | Associer un numéro à chaque case |
| `contraintes_lignes` | Interdire deux reines sur la même ligne |
| `contraintes_colonnes` | Interdire deux reines sur la même colonne |
| `contraintes_diagonales` | Interdire deux reines sur une même diagonale |
| `contraintes_existence` | Imposer au moins une reine par ligne |
| `generer_cnf` | Rassembler toutes les clauses |
| `resoudre` | Utiliser le solveur SAT et reconstruire la solution |
| `afficher_echiquier` | Dessiner l'échiquier et les reines |
| `lancer_interface` | Créer la fenêtre et gérer la saisie |

## Exemples d'exécution

Les configurations ci-dessous ont été obtenues en exécutant le résolveur. R représente une reine et un point représente une case vide. Dans la fenêtre, les reines sont dessinées sur un échiquier.

### n = 4 (80 clauses)

```text
. . R .
R . . .
. . . R
. R . .
```

### n = 8 (736 clauses)

```text
. . R . . . . .
. . . . . R . .
. . . R . . . .
. R . . . . . .
. . . . . . . R
. . . . R . . .
. . . . . . R .
R . . . . . . .
```

### Cas particuliers

| n | Résultat |
|---|---|
| 1 | Solution trouvée |
| 2 | Aucune solution |
| 3 | Aucune solution |
| 4 | Solution trouvée |
| 8 | Solution trouvée |

Le programme cherche une seule solution. Il peut en exister plusieurs.

## Références

- Supports du cours de logique propositionnelle (parties 1 et 2).
- Support du cours sur le problème des n reines.
- Documentation PySAT : https://pysathq.github.io/usage/
