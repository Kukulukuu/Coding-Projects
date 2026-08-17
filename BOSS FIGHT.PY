import random

'''
Create a boss that does melee or heal itself
    melee does random dmg
    heal does random health++
Create a player that does the same
'''
player_name = "Swag"
Boss_name = "Death"
Boss_Health = 500
player_health = 250
Boss_alive = ""
health_increase = 50
player_dmg = 35 
Boss_dmg = 35
player_input = 0
player_turn = 1
Boss_Input = 0

print(f"Hello {player_name}, your opponent is {Boss_name}. Good Luck")

def playerInputs():
    global Boss_Health
    global player_dmg
    global player_health
    global health_increase
    global player_turn
    if player_health < 0:
        print("YOU DIED")
        exit

    if Boss_Health < 0:
        print("YOU WON")
        exit


    if player_turn == 1:
        player_input = int(input("What do you want to do: (1) Damage, (2) Heal, (3) Give up  "))
        if player_input == 1 and Boss_Health > 0: 
            player_dmg = random.randint(0, 250)
            Boss_Health -= player_dmg
            print (f"TAKE THIS BOSS HEALTH: {Boss_Health}")
            player_turn = 0
        if player_input == 2:
            player_health += health_increase
            print(f"heh I feel restored PLAYER HEALTH: {player_health}")
            player_turn = 0
        if player_input == 3:
            print("You're a punk!")
            player_turn = 0
            exit()
    player_input = 0

def BossInputs():
    global Boss_Input
    global player_turn
    global Boss_dmg
    global player_health
    global health_increase
    global Boss_Health
    Boss_Input = random.randint(1, 3)

    if player_turn == 0:
        if Boss_Input == 1: 
            player_health -= Boss_dmg
            print (f"DIE PLAYER HEALTH: {player_health}")
            player_turn = 1
        if Boss_Input == 2:
            Boss_Health += health_increase
            print(f"{Boss_name} IS RESTORED. BOSS HEALTH: {Boss_Health}")
            player_turn = 1
    Boss_Input = 0 

        

while Boss_Health > 0 or player_health > 0:
    playerInputs()
    BossInputs()