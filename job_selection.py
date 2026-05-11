from player_info import player

jobs = {
    "1": {
        "name":         "Warrior",          
        "hp":           140,               
        "atk":          18,                 
        "gold":         60,                 
        "passive":      "gold_bonus",      
        "description":  "Tough fighter. Earns +5 bonus gold per kill.",
        "weapon":       "Rusted Sword",     
        "weapon_bonus": 6,                 
        "armor":        4,                  
        "armor_name":   "Iron Chestplate"   
    },
   "2": {
        "name":         "Mage",
        "hp":           75,                 
        "atk":          28,                 
        "gold":         40,                 
        "passive":      "double_strike",    
        "description":  "Fragile but powerful. 25% chance to deal double damage.",
        "weapon":       "Apprentice Staff",
        "weapon_bonus": 10,                 
        "armor":        1,                  
        "armor_name":   "Cloth Robe"
    },
    "3": {
        "name":         "Rogue",
        "hp":           100,               
        "atk":          20,                 
        "gold":         50,                
        "passive":      "dodge",            
        "description":  "Swift and cunning. 30% chance to dodge enemy attacks.",
        "weapon":       "Rusty Dagger",
        "weapon_bonus": 8,                 
        "armor":        2,                  
        "armor_name":   "Leather Armor"
    }
}

def select_job():
    print("\n=== CHOOSE YOUR CLASS ===")

    for key in jobs:                        
        job = jobs[key]                    
        print(f"{key} - {job['name']}: {job['description']}")                              
        print(f"    HP: {job['hp']}  ATK: {job['atk']}  Gold: {job['gold']}")               
        print(f"    Starter Weapon : {job['weapon']} (+{job['weapon_bonus']} ATK)")         
        print(f"    Starter Armor  : {job['armor_name']} ({job['armor']} DEF)")             
  
    while True:
        choice = input("\nChoose your class (1/2/3): ")   

        if choice in jobs:                  
            job = jobs[choice]              

            player["job"]          = job["name"]             
            player["hp"]           = job["hp"]              
            player["base_hp"]      = job["hp"]             
            player["atk"]          = job["atk"]             
            player["gold"]         = job["gold"]            
            player["passive"]      = job["passive"]        
            player["weapon"]       = job["weapon"]          
            player["weapon_bonus"] = job["weapon_bonus"]    
            player["armor"]        = job["armor"]           

            print(f"\nYou chose {job['name']}!")
            print(f"  Equipped: {job['weapon']} and {job['armor_name']}")
            print("Your journey begins...")
            break                           
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")