import random
import pandas as pd 


num_players = 4 
board_size = int(input("lets start the game !! Enter the size of game:"))
players = ["player1" , "player2", "player3","player4"]

positions =[0,0,0,0]

df = pd.DataFrame({"player":players,"position":positions})

dice_rolls = [[],[],[],[]]


positions_history = [[0],[0],[0],[0]]


winner = None

while winner is None:
    for i in range(4):
        roll = random.randint(1,6)
        dice_rolls[i].append(roll)
        current_pos = df.loc[i ,"position"]

        if current_pos +roll <= board_size:
            new_pos = current_pos +roll
        else:
            new_pos = current_pos

        df.loc[i , "position"] = new_pos
        positions_history[i].append(new_pos)
        if df.loc[i, "position"] ==board_size:
            winner = df.loc[i,"player"]
            print(f"{winner} wins th game!")

            break
    print(df,"\n") 


df["Dice rolls"] = [rolls for rolls in dice_rolls]               

df["positions_history"] = [history for history in positions_history]

print("Final positions:")

print(df)
