from player_info import player

def heal():
    current_hp = player["hp"]      
    base_hp    = player["base_hp"]  
    new_hp     = current_hp + 40    
  
    if new_hp > base_hp:
        new_hp = base_hp           

    player["hp"] = new_hp        