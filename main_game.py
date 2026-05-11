#GROUP MEMBERS
#CRUZ, Alden Euan Raine B.
#NAVARRO, Kenjie Mariel
#ALONZO, Joab P.
#FERNANDEZ, Gideon P.
#PATIO, Kimber John F.
#ABACIAL, John Arcie

import random   # used for the randomization of monster
# player      — the normal player stats
# show_player_stats — will print all player stats when called
from player_info   import player, show_player_stats
# monsters — list of enemy dicts from monster_info.py; used to pick a random monster for Fight rooms
from monster_info  import monsters
# show_inventory — shows inventory when called
from inventory     import show_inventory
# select_job — shows stats and jobs that will be placed into player
from job_selection import select_job
# will import all the function of the rooms
from rooms         import build_room_pool, pick_doors, show_doors, ask_door_choice, remove_door, do_treasure_room, do_rest_room, do_trap_room
# fight      — the main loop when fighting
# fight_boss — the function when fighting a boss
from fight         import fight, fight_boss

print("=== DUNGEON CRAWLER ===")
player["name"] = input("Enter your name: ")    
select_job()        
build_room_pool()   

turn      = 0       # counts how many encounters or turns there has been
game_over = False   # main condition to stop or continue the game


while game_over == False:

    print("\n=== MENU ===")
    print(f"Turn: {turn} / 4  (Turn 5 is the Boss)")   # tell the player how close they are to the boss
    print("1 - Enter Next Room")
    print("2 - Rest (recover 40 HP)")
    print("3 - Stats")
    print("4 - Inventory")
    print("5 - Quit")

    choice = input("Choose: ")

    if choice == "1":
        turn = turn + 1     # increment turn counter each time the player enters a room

        if turn >= 5:
            # will always be the boss
            print("\n=== BOSS ROOM ===")
            print("The air grows cold. A massive Skeleton Dragon blocks the exit!")

            result = fight_boss()   

            if result == "win":
                player_name = player["name"]   
                player_job  = player["job"]     
                player_gold = player["gold"]    
                player_hp   = player["hp"]      

                print("\nYOU HAVE BEATEN THE GAME!")
                print(f"Well done, {player_name} the {player_job}!")
                print(f"You ended with {player_gold} gold and {player_hp} HP remaining.")

            game_over = True

        else:
            # let player pick 3 random doors
            doors  = pick_doors()           
            show_doors(doors)               
            chosen = ask_door_choice(doors)

            remove_door(chosen)    #remove room so wont be picked again

            room_type = chosen["type"]      #type of room wether it is treasure trap or fight

            if room_type == "Fight":
                monster = random.choice(monsters)
                result  = fight(monster)                
                if result == "dead":
                    game_over = True       

            elif room_type == "Treasure":
                do_treasure_room()          # gives a weapon, armor

            elif room_type == "Trap":
                do_trap_room()              
                if player["hp"] <= 0:      
                    print("The trap was fatal... Game Over.")
                    game_over = True

    elif choice == "2":
        do_rest_room()   
        if turn >= 4:
            print("\n=== BOSS ROOM ===")
            print("The air grows cold. A massive Skeleton Dragon blocks the exit!")

            result = fight_boss()   

            if result == "win":
                player_name = player["name"]   
                player_job  = player["job"]     
                player_gold = player["gold"]    
                player_hp   = player["hp"]      

                print("\nYOU HAVE BEATEN THE GAME!")
                print(f"Well done, {player_name} the {player_job}!")
                print(f"You ended with {player_gold} gold and {player_hp} HP remaining.")

            game_over = True
        else:
                    turn = turn + 1
    elif choice == "3":
        show_player_stats()     

    elif choice == "4":
        show_inventory()    
    elif choice == "5":
        print("Goodbye!")
        game_over = True    
    else:
        print("Invalid choice!")   