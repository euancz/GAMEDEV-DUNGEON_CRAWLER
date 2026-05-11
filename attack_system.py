import random   
from player_info import player

def player_attack(monster):
    damage = player["atk"] + player["weapon_bonus"]

    if player["weapon"] != "None":                      
        print(f"[{player['weapon']}] ")        

   
    if player["passive"] == "double_strike" and random.random() < 0.25:
        damage = damage * 2                            
        print("Double Strike! Your spell hits twice as hard!")

    
    monster_armor = monster["armor"]

 
    actual_damage = damage - monster_armor

    if actual_damage < 1:
        actual_damage = 1

    
    monster["hp"] = monster["hp"] - actual_damage

    if monster_armor > 0:
        blocked = damage - actual_damage                
        print(f"You dealt {actual_damage} damage! (armor blocked {blocked})")
    else:
        print(f"You dealt {actual_damage} damage!")     