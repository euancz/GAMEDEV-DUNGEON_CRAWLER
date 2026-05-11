from player_info import player

def guard_damage_reduction(incoming_damage):
    reduced = incoming_damage // 2

    reduced = reduced - player["armor"]

    if reduced < 1:
        reduced = 1
    print(f"You guarded! Damage reduced to {reduced}!")

    return reduced 