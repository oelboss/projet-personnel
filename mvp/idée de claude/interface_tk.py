# interface_tk.py : l'interface graphique Tkinter
import tkinter as tk
from helpers import check_turn, check_for_win, case_libre


def nouveau_plateau():
    return {1: '1', 2: '2', 3: '3', 4: '4', 5: '5', 6: '6', 7: '7', 8: '8', 9: '9'}


def lancer_tk():
    fenetre = tk.Tk()
    fenetre.title("Super tictactoe")

    spots = nouveau_plateau()
    etat = {"turn": 0, "fini": False}
    boutons = {}

    message = tk.Label(fenetre, text="Tour du joueur 1 (X)", font=("Arial", 14))
    message.grid(row=0, column=0, columnspan=3, pady=5)

    def clic(case):
        # ignorer le clic si la partie est finie ou la case déjà prise
        if etat["fini"] or not case_libre(spots, case):
            return
        etat["turn"] += 1
        symbole = check_turn(etat["turn"])
        spots[case] = symbole
        boutons[case].config(text=symbole)

        if check_for_win(spots):
            joueur = 1 if symbole == 'X' else 2
            message.config(text=f"Le joueur {joueur} a gagné !")
            etat["fini"] = True
        elif etat["turn"] > 8:
            message.config(text="Il n'y a pas de gagnant")
            etat["fini"] = True
        else:
            joueur_suivant = (etat["turn"] % 2) + 1
            message.config(text=f"Tour du joueur {joueur_suivant} ({check_turn(etat['turn'] + 1)})")

    def nouvelle_partie():
        spots.update(nouveau_plateau())
        etat["turn"] = 0
        etat["fini"] = False
        for b in boutons.values():
            b.config(text=" ")
        message.config(text="Tour du joueur 1 (X)")

    for i in range(1, 10):
        b = tk.Button(fenetre, text=" ", width=6, height=3,
                      font=("Arial", 24), command=lambda c=i: clic(c))
        b.grid(row=(i - 1) // 3 + 1, column=(i - 1) % 3)
        boutons[i] = b

    tk.Button(fenetre, text="Nouvelle partie", command=nouvelle_partie).grid(
        row=4, column=0, columnspan=3, pady=5)

    fenetre.mainloop()
