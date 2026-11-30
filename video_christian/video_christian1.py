from video_christian_helpers import draw_board,check_turn
import os

spots= {1:'1',2:'2',3:'3',4:'4',5:'5',6:'6',7:'7',8:'8',9:'9'} 

playing = True
turn=0
prev_turn = -1

while playing:
    # reset the screen
    os.system('cls' if os.name =='nt' else 'clear')
    draw_board(spots)
    print("Player" + str((turn%2)+1) +"'s turn: Pick your spot or pres q to quit")
    #get input from player
    choice=input()
    if choice == 'q':
        playing= False
    # vérifier si le joueur a donné un nombre entre 1 et 9
    elif str.isdigit (choice) and int(choice) in spots:
        #vérifier si le spot est déja pris
        if not spots[int(choice)] in {"X","0"}:
            # valid input, update the board
            turn+=1
            spots[int(choice)]= check_turn(turn)
    