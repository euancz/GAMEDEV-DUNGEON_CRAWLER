import random   
from player_info import player

all_rooms = [
    {"type": "Fight",    "description": "A heavy iron door. You hear growling on the other side."},
    {"type": "Fight",    "description": "Scratches cover the walls leading to this entrance."},
    {"type": "Fight",    "description": "The door is slightly ajar. Something moved in the shadows."},
    {"type": "Fight",    "description": "A foul smell seeps from beneath this door."},
    {"type": "Treasure", "description": "An ornate door with golden engravings. It looks untouched."},
    {"type": "Treasure", "description": "Faint light glows from the crack under this door."},
    {"type": "Treasure", "description": "This door has an unusual lock — already open."},
    {"type": "Trap",     "description": "A plain stone door. Strangely quiet."},
    {"type": "Trap",     "description": "Thin cracks run along the floor leading here."},
    {"type": "Trap",     "description": "The air near this door feels cold and stale."},
]


room_pool = []


treasure_weapons = [
    {"name": "Silver Sword",  "bonus": 14},    
    {"name": "Shadow Blade",  "bonus": 16},     
    {"name": "Crystal Staff", "bonus": 18},     
    {"name": "Venom Dagger",  "bonus": 13}      
]


treasure_armors = [
    {"name": "Mithril Vest",  "armor": 6},      
    {"name": "Shadow Cloak",  "armor": 5},
    {"name": "Dragon Scale",  "armor": 8}       
]


def build_room_pool():
   
    for room in all_rooms:
        room_pool.append(room)  


def pick_doors():

    count = 3                       
    if len(room_pool) < 3:          
        count = len(room_pool)

    chosen_indexes = []             
    choices        = []            

    while len(choices) < count:
        pick = random.randint(0, len(room_pool) - 1)    

        already_used = False
        i = 0
        while i < len(chosen_indexes):
            if chosen_indexes[i] == pick:
                already_used = True     
            i = i + 1

        if already_used == False:
            chosen_indexes.append(pick)         
            choices.append(room_pool[pick])     

    return choices      


def remove_door(chosen_room):
    i = 0
    while i < len(room_pool):
        if room_pool[i] is chosen_room:     
            room_pool.pop(i)           
            break                           
        i = i + 1


def show_doors(choices):
    print("\n=== CHOOSE A DOOR ===")
    i = 0
    while i < len(choices):
        print(f"{i + 1} - {choices[i]['description']}")    
        i = i + 1


def ask_door_choice(choices):
    while True:
        choice = input("Choose a door: ")   

        is_number = True
        for char in choice:
            if char < "0" or char > "9":    
                is_number = False

        if is_number == True:
            idx = int(choice) - 1              
            if idx >= 0 and idx < len(choices): 
                return choices[idx]             

        print(f"Invalid choice. Pick a number from 1 to {len(choices)}.")  

def do_treasure_room():
    print("\n=== TREASURE ROOM ===")
    print("You find a glowing chest!")

    roll = random.randint(1, 2)    

    if roll == 1:
        pick         = random.randint(0, len(treasure_weapons) - 1)    
        weapon       = treasure_weapons[pick]       
        weapon_name  = weapon["name"]
        weapon_bonus = weapon["bonus"]

        print(f"Inside: {weapon_name} (+{weapon_bonus} ATK)!")
        item_name = f"{weapon_name} (+{weapon_bonus} ATK)"
        player["inventory"].append(item_name)      
        print("Added to inventory.")

    elif roll == 2:
        pick        = random.randint(0, len(treasure_armors) - 1)
        armor       = treasure_armors[pick]
        armor_name  = armor["name"]
        armor_value = armor["armor"]

        print(f"Inside: {armor_name} ({armor_value} DEF)!")
        item_name = f"{armor_name} ({armor_value} DEF)"    
        player["inventory"].append(item_name)
        print("Added to inventory.")


def do_rest_room():
    print("\n=== REST ===")
    current_hp = player["hp"]           
    base_hp    = player["base_hp"]      
    new_hp     = current_hp + 40        

    if new_hp > base_hp:               
        new_hp = base_hp

    gained = new_hp - current_hp        
    player["hp"] = new_hp               
    print(f"You rest and recover {gained} HP. ({new_hp} / {base_hp})")


def do_trap_room():
    print("\n=== TRAP ROOM ===")

    trap_roll = random.randint(1, 3)    

    if trap_roll == 1:
        raw_damage    = random.randint(10, 20)        
        actual_damage = raw_damage - player["armor"]   
        if actual_damage < 1:
            actual_damage = 1                           
        player["hp"] = player["hp"] - actual_damage    
        print(f"Spikes shoot from the walls! You take {actual_damage} damage!")

    elif trap_roll == 2:
        damage = random.randint(8, 15)
        player["hp"] = player["hp"] - damage           
        print(f"Poisonous gas fills the room! You lose {damage} HP.")

    else:
        lost = random.randint(10, 25)
        if lost > player["gold"]:
            lost = player["gold"]                       
        player["gold"] = player["gold"] - lost          
        print(f"A curse drains your coin pouch! You lose {lost} gold.")

    print(f"HP: {player['hp']} / {player['base_hp']}  Gold: {player['gold']}")