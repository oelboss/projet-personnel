# crée la fonction
# on ajoute un input dans la fonction
def draw_board(spots):
# on remplace la board par une f string
    print ("bienvenue dans le super tictactoe!")
    board = (f"|{spots[1]}|{spots[2]}|{spots[3]}|\n"
             f"|{spots[4]}|{spots[5]}|{spots[6]}|\n"
             f"|{spots[7]}|{spots[8]}|{spots[9]}|")
             
    print(board)
    
# voir à quel tour on est
def check_turn(turn):
    if turn %2 == 0: return 'O'
    else : return 'X'
    
def check_for_win(spots):
    #vérifier les horizontales
    if (spots[1] == spots[2] == spots[3]) \
        or(spots[4] == spots[5] == spots[6]) \
        or(spots[7] == spots[8] == spots[9]) :
           return True
    #vérifiez les verticales
    elif (spots[1] == spots[4] == spots[7]) \
        or(spots[2] == spots[5] == spots[8]) \
        or(spots[3] == spots[6] == spots[9]) :
           return True
    #vérifier les diagonales
    elif (spots[1] == spots[5] == spots[9]) \
        or(spots[3] == spots[5] == spots[7]) :
           return True
    else : return False
# vérifie si une case est encore libre
def case_libre(spots, case):
    return spots[case] not in ('X', 'O')