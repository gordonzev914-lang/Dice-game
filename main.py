import utils
import game

def play_game(player1=0,player2=0,score=0,count=0,target=100):
    while player1< target or player2 <target:#יש בעיה קטנה עם ההעברה של המספרים בלי ניצחון אני עובד על זה 
        player_input=input("enter a command")
        if player_input=="r":
            tmep_num1=utils.roll_two_d6()
            tmep_num2=utils.roll_two_d6()
            if count%2==0:
                # playre1+=tmep_num1
                # player1+=tmep_num2
                count+=1

        
            

        elif player_input=="p":
            print("h")
        else:
            print(input("enter a command"))
play_game()