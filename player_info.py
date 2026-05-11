player = {
    "name":         "",    
    "job":          "",    
    "hp":           100,   
    "base_hp":      100,    
    "atk":          15,    
    "armor":        0,      
    "gold":         50,     
    "passive":      "",    
    "weapon":       "None", 
    "weapon_bonus": 0,      
    "inventory":    []     
}


def show_player_stats():
    name         = player["name"].capitalize()           
    job          = player["job"]           
    hp           = player["hp"]             
    base_hp      = player["base_hp"]        
    atk          = player["atk"]           
    armor        = player["armor"]          
    gold         = player["gold"]           
    weapon       = player["weapon"]         
    weapon_bonus = player["weapon_bonus"]   


    passive = player["passive"].capitalize()             
    passive = passive.replace("_", " ")     
   

    print("\n--- PLAYER STATS ---")
    print(f"Name   : {name}")                                      
    print(f"Class  : {job}")                                       
    print(f"HP     : {hp} / {base_hp}")                             
    print(f"ATK    : {atk} (+{weapon_bonus} from weapon)")          
    print(f"Armor  : {armor}")                                      
    print(f"Gold   : {gold}")                                     
    print(f"Skill  : {passive}")                                    
    print(f"Weapon : {weapon} (+{weapon_bonus} ATK)")       
           
    inventory = player["inventory"]    
    
    if len(inventory) == 0:             
        print("Items  : Empty")
    else:
        item_counts = {}               
        for item_name in inventory:     
            if item_name in item_counts:                                
                item_counts[item_name] = item_counts[item_name] + 1    
            else:
                item_counts[item_name] = 1  
        inv_str = ""                       
        for item_name in item_counts:      
            count = item_counts[item_name]  
            inv_str = inv_str + f"{item_name} x{count}, " 
        inv_str = inv_str[:-2]         
        print(f"Items  : {inv_str}")    