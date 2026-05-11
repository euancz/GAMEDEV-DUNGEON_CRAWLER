import random  
from player_info import player

items_catalog = {
    "Small Health Potion": "Restores 30 HP",
    "Large Health Potion": "Restores 70 HP",
}


valid_items = {"Small Health Potion", "Large Health Potion"}


def use_item_effect(item_name):


    if item_name == "Small Health Potion":
        current_hp = player["hp"]           
        base_hp    = player["base_hp"]      
        new_hp     = current_hp + 30        
        if new_hp > base_hp:                
            new_hp = base_hp
        gained = new_hp - current_hp        
        player["hp"] = new_hp               
        print(f"You recovered {gained} HP! ({new_hp} / {base_hp})")

    elif item_name == "Large Health Potion":
        current_hp = player["hp"]
        base_hp    = player["base_hp"]
        new_hp     = current_hp + 70        
        if new_hp > base_hp:
            new_hp = base_hp
        gained = new_hp - current_hp
        player["hp"] = new_hp
        print(f"You recovered {gained} HP! ({new_hp} / {base_hp})")


def show_inventory():
    print("\n--- INVENTORY ---")

    inventory  = player["inventory"]    
    current_hp = player["hp"]
    base_hp    = player["base_hp"]

    print(f"HP: {current_hp} / {base_hp}")  

    if len(inventory) == 0:            
        print("Your inventory is empty.")
        return

    
    item_counts = {}                    
    for item_name in inventory:        
        if item_name in item_counts:
            item_counts[item_name] = item_counts[item_name] + 1    
        else:
            item_counts[item_name] = 1                              

    
    item_list = []
    for name in item_counts:            
        item_list.append(name)

    
    i = 0
    while i < len(item_list):
        name  = item_list[i]
        count = item_counts[name]
        desc  = items_catalog[name] if name in items_catalog else ""    
        print(f"{i + 1} - {name} x{count}  ({desc})")
        i = i + 1

    print("0 - Close")

    choice = input("Use which item? (0 to cancel): ")   

    if choice == "0":   # 
        return
    is_number = True
    for char in choice:
        if char < "0" or char > "9":    
            is_number = False

    if is_number == True:
        idx = int(choice) - 1          

        if idx >= 0 and idx < len(item_list):  
            item_name = item_list[idx]           

            if item_name in valid_items:
                
                inventory.remove(item_name)      
                print(f"You used {item_name}!")
                use_item_effect(item_name)       

            elif "ATK" in item_name:
                
                parts        = item_name.split(" (+")      
                weapon_name  = parts[0]                    
                bonus_str    = parts[1].split(" ATK)")[0]  
                weapon_bonus = int(bonus_str)              

                current_weapon = player["weapon"]         
                current_bonus  = player["weapon_bonus"]     

                
                print(f"Equip {weapon_name} (+{weapon_bonus} ATK)?")
                print(f"Your current weapon: {current_weapon} (+{current_bonus} ATK)")
                take = input("(y/n): ")

                if take == "y":
                    player["weapon"]       = weapon_name    
                    player["weapon_bonus"] = weapon_bonus   
                    inventory.remove(item_name)             
                    print(f"Equipped {weapon_name}!")

            elif "DEF" in item_name:
               
              
                parts       = item_name.split(" (")      
                armor_name  = parts[0]                   
                value_str   = parts[1].split(" DEF)")[0]   
                armor_value = int(value_str)               

                current_armor = player["armor"]            

                print(f"Equip {armor_name} ({armor_value} DEF)?")
                print(f"Your current armor: {current_armor} DEF")
                take = input("(y/n): ")

                if take == "y":
                    player["armor"] = armor_value           
                    inventory.remove(item_name)
                    print(f"Equipped {armor_name}! DEF is now {armor_value}")

            else:
                print("You can't use that here.")   
        else:
            print("Invalid choice!")    
    else:
        print("Invalid choice!")        


def pick_up_loot(monster):
  

    dropped_anything = False   

    
    weapon_roll = random.random()       
    if weapon_roll < 0.10:
        dropped_anything = True
        weapon_data  = monster["weapon_drop"]   
        weapon_name  = weapon_data["name"]      
        weapon_bonus = weapon_data["bonus"]     

        print("\n--- WEAPON DROPPED ---")
        print(f"  {weapon_name} (+{weapon_bonus} ATK)")
        take = input("  Pick up? (y/n): ")
        if take == "y":
           
            item_name = f"{weapon_name} (+{weapon_bonus} ATK)"
            player["inventory"].append(item_name)   
            print("  Added to inventory.")

    
    armor_roll = random.random()
    if armor_roll < 0.10:
        dropped_anything = True
        armor_data  = monster["armor_drop"]    
        armor_name  = armor_data["name"]
        armor_value = armor_data["armor"]

        print("\n--- ARMOR DROPPED ---")
        print(f"  {armor_name} ({armor_value} DEF)")
        take = input("  Pick up? (y/n): ")
        if take == "y":
            item_name = f"{armor_name} ({armor_value} DEF)"    
            player["inventory"].append(item_name)
            print("  Added to inventory.")

  
    small_roll = random.random()
    if small_roll < 0.10:
        dropped_anything = True
        print("\n--- ITEM DROPPED ---")
        print("  Small Health Potion!")
        take = input("  Pick up? (y/n): ")
        if take == "y":
            player["inventory"].append("Small Health Potion")   
            print("  Added to inventory.")

    
    large_roll = random.random()
    if large_roll < 0.10:
        dropped_anything = True
        print("\n--- ITEM DROPPED ---")
        print("  Large Health Potion!")
        take = input("  Pick up? (y/n): ")
        if take == "y":
            player["inventory"].append("Large Health Potion")   
            print("  Added to inventory.")

    if dropped_anything == False:
        print("No loot dropped.")   