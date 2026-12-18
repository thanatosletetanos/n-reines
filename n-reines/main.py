import tkinter as tk
from pysat.solvers import Glucose3


def numero_variable(ligne, colonne, n):
    return (ligne - 1) * n + colonne


def contraintes_lignes(n):
    clauses = []
    for ligne in range(1, n + 1):
        for c1 in range(1, n + 1):
            for c2 in range(c1 + 1, n + 1):
                clauses.append([-numero_variable(ligne, c1, n),
                                -numero_variable(ligne, c2, n)])
    return clauses


def contraintes_colonnes(n):
    clauses = []
    for colonne in range(1, n + 1):
        for l1 in range(1, n + 1):
            for l2 in range(l1 + 1, n + 1):
                clauses.append([-numero_variable(l1, colonne, n),
                                -numero_variable(l2, colonne, n)])
    return clauses


def contraintes_diagonales(n):
    clauses = []
    for ligne in range(1, n + 1):
        for colonne in range(1, n + 1):
            for distance in range(1, n - ligne + 1):
                if colonne + distance <= n:
                    clauses.append([-numero_variable(ligne, colonne, n),
                                    -numero_variable(ligne + distance, colonne + distance, n)])
                if colonne - distance >= 1:
                    clauses.append([-numero_variable(ligne, colonne, n),
                                    -numero_variable(ligne + distance, colonne - distance, n)])
    return clauses


def contraintes_existence(n):
    clauses = []
    for ligne in range(1, n + 1):
        clause = []
        for colonne in range(1, n + 1):
            clause.append(numero_variable(ligne, colonne, n))
        clauses.append(clause)
    return clauses


def generer_cnf(n):
    return (contraintes_lignes(n) + contraintes_colonnes(n)
            + contraintes_diagonales(n) + contraintes_existence(n))


def resoudre(n):
    clauses = generer_cnf(n)

    with Glucose3(bootstrap_with=clauses) as solveur:
        if not solveur.solve():
            return None

        modele = solveur.get_model()
        reines = []

        for ligne in range(1, n + 1):
            for colonne in range(1, n + 1):
                if numero_variable(ligne, colonne, n) in modele:
                    reines.append((ligne, colonne))

        return reines


def afficher_echiquier(canvas, n, reines):
    canvas.delete("all")
    taille_case = 480 / n

    for ligne in range(1, n + 1):
        for colonne in range(1, n + 1):
            x = (colonne - 1) * taille_case
            y = (ligne - 1) * taille_case

            if (ligne + colonne) % 2 == 0:
                couleur = "#F0D9B5"
            else:
                couleur = "#B58863"

            canvas.create_rectangle(x, y, x + taille_case, y + taille_case,
                                    fill=couleur, outline="")

            if (ligne, colonne) in reines:
                canvas.create_text(x + taille_case / 2, y + taille_case / 2,
                                   text="♛", fill="#202020",
                                   font=("Segoe UI Symbol", max(1, int(taille_case * 0.6))))


def lancer_interface():
    fenetre = tk.Tk()
    fenetre.title("Problème des n reines")
    fenetre.resizable(False, False)

    barre = tk.Frame(fenetre)
    barre.pack(pady=12)

    tk.Label(barre, text="Nombre de reines :").pack(side="left", padx=5)
    entree = tk.Entry(barre, width=8)
    entree.insert(0, "4")
    entree.pack(side="left", padx=5)

    canvas = tk.Canvas(fenetre, width=480, height=480, highlightthickness=0)
    message = tk.Label(fenetre, text="", pady=10)

    def lancer_resolution():
        try:
            n = int(entree.get())
            if n < 1:
                raise ValueError
        except ValueError:
            canvas.delete("all")
            message.config(text="Entrez un nombre entier positif.")
            return

        reines = resoudre(n)
        if reines is None:
            afficher_echiquier(canvas, n, [])
            message.config(text="Aucune solution possible.")
        else:
            afficher_echiquier(canvas, n, reines)
            message.config(text=f"Solution trouvée : {n} reines placées.")

    tk.Button(barre, text="Résoudre", command=lancer_resolution).pack(side="left", padx=5)
    canvas.pack(padx=15)
    message.pack()
    lancer_resolution()
    fenetre.mainloop()


if __name__ == "__main__":
    lancer_interface()
