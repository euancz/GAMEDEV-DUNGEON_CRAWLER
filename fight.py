import random   
from player_info   import player
from monster_info  import boss
from inventory     import show_inventory, pick_up_loot
from attack_system import player_attack
from guard_system  import guard_damage_reduction


def fight(monster, is_boss=False):

    monster_name = monster["name"]          
    print(f"\nA wild {monster_name} appears!")
    if monster["armor"] > 0:
        print(f"({monster_name} has {monster['armor']} armor)")

    # main loop runs till 0 hp
    is_running = True
    while is_running == True:

        if monster["hp"] <= 0 or player["hp"] <= 0:
            is_running = False      
            break                   

       
        player_hp   = player["hp"]          
        player_base = player["base_hp"]     
        monster_hp  = monster["hp"]         

        print(f"\nYour HP : {player_hp} / {player_base}")
        print(f"{monster_name} HP: {monster_hp}")
        print("\n1 - Attack")
        print("2 - Guard")
        print("3 - Inventory")
        print("4 - Run")

        choice   = input("Choose: ")
        guarding = False    #reset every turn when player chooses guard

        if choice == "1":
            player_attack(monster)

        elif choice == "2":
            guarding = True                     
            print("You brace yourself!")

        elif choice == "3":
            inventory = player["inventory"]    
            if len(inventory) > 0:
                show_inventory()                
            else:
                print("Your inventory is empty!")
                continue    

        elif choice == "4":
            if is_boss == True:
                print("You can't run from the boss!")   
            else:
                print("You ran away!")
                return "ran"    

        else:
            print("Invalid choice!")
            continue        

        # Monster attack
        if monster["hp"] > 0:
            monster_atk  = monster["atk"]             
            variance     = random.randint(-2, 2)        # random for more variation of dmg number
            enemy_damage = monster_atk + variance     

           
            if enemy_damage < 0:
                enemy_damage = 0

            passive = player["passive"]    
            if passive == "dodge":
                # Rogue passive: 30% chance to completely avoid the attack this turn.
                roll = random.random()      # float 0.0–1.0; below 0.30 means dodge succeeds
                if roll < 0.30:
                    print("You dodged the attack!")     
                else:

                    if guarding == True:
                       
                        enemy_damage = guard_damage_reduction(enemy_damage)
                    else:
                        enemy_damage = enemy_damage - player["armor"]  
                        if enemy_damage < 1:
                            enemy_damage = 1
                    player["hp"] = player["hp"] - enemy_damage     
                    if guarding == False:
                        print(f"{monster_name} hits you for {enemy_damage}!")  
            else:
                if guarding == True:
                    enemy_damage = guard_damage_reduction(enemy_damage)     
                else:
                    enemy_damage = enemy_damage - player["armor"]
                    if enemy_damage < 1:
                        enemy_damage = 1
                player["hp"] = player["hp"] - enemy_damage
                if guarding == False:
                    print(f"{monster_name} hits you for {enemy_damage}!")
    # The loop stopped because one of them died

    if player["hp"] > 0 and monster["hp"] <= 0:
        print(f"\nYou defeated the {monster_name}!")

        gold_earned = monster["gold"]       
        passive     = player["passive"]

        if passive == "gold_bonus":
            gold_earned = gold_earned + 5
            print("Warrior bonus: +5 extra gold!")

        player["gold"] = player["gold"] + gold_earned   
        print(f"You gained {gold_earned} gold!")

        # Roll loot drops
        if is_boss == False:
            pick_up_loot(monster)  

        return "win"   
    elif player["hp"] <= 0:
        # Player died.
        if is_boss == True:
            print(f"\nThe {monster_name} has crushed you...")
            print("=== GAME OVER - YOU COULD NOT DEFEAT THE BOSS ===")
        else:
            print("\nYou died... Game Over")
        return "dead"   #


def fight_boss():
    boss_monster = {
        "name":  boss["name"],      
        "hp":    boss["hp"],        
        "atk":   boss["atk"],       
        "armor": boss["armor"],     
        "gold":  boss["gold"]       
    }
    result = fight(boss_monster, is_boss=True)  
    return result   