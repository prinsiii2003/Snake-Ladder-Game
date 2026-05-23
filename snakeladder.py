import random
player1=0
player2=0
turn=1
while True:
        
    if turn == 1:
        print("Player 1's Turn")
    else:
        print("Player 2's Turn")
        
    n=input("for roll dice enter yes or no :")
    if n=="yes" or n=="YES" or n=="Yes":
        r=random.randint(1,6)
        print("rolled",r)
        
        if turn==1:
            player1+=r


            if player1==8:
                player1=player1+10
                print("ladder moves to 18:",player1)

            elif player1==98:
                player1=player1-25
                print("snakes moves to 73:",player1)
                    
            elif player1==65:
                player1=player1-25
                print("snakes moves to 40:",player1)
            elif player1==22:
                player1=player1+20
                print("Ladder moves to 44:",player1)
            

            if player1>100:
                player1=100
            print(" player1 position:",player1)

            if player1>=100:
                print("player 1 wins!")
                break

            turn=2

        else:
            player2+=r

            
            # Snakes & Ladders for Player2
            if player2 == 10:
                player2 = 25
                print("Ladder! Move to 25")
            elif player2 == 85:
                player2 = 60
                print("Snake! Move to 60")
            elif player2 == 47:
                player2 = 30
                print("Snake! Move to 30")
            elif player2 == 19:
                player2 = 38
                print("Ladder! Move to 38")

            if player2 > 100:
                player2 = 100

            print("Player 2 position:", player2)

            if player2 >= 100:
                print("Player 2 wins! ")
                break

            turn = 1


    elif n == "no":
        print(f"Player {turn} quit the game ")
        break
    else:
        print("Invalid input! Please type yes or no.")  


        

                
            


            

            