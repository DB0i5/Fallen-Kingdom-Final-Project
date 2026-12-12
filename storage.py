import models
import story
import json

def save(player, map_location, location, progression, decisions):
    save_data = {
    "name": player.name,
    "class": player.ChClass,
    "health": player.health,
    "max_health": player.max_health,
    "damage_factor": player.damage_factor,
    "turns": player.turns,
    "healing_factor": player.healing_factor,
    "heal_mult": player.heal_mult,
    "map_location": map_location,
    "location": location,
    "progression": progression,
    "spared_enemies": decisions.spared_enemies,
    "spared_bosses": decisions.spared_bosses,
    "inventory": inv_save(player)
}
    filename = player.name + ".json"
    with open (filename, "w") as file:
        json.dump(save_data, file, indent=4)


def list_saves(player):
    try:
        with open("Save_list.json", "r") as file:
            saves = json.load(file)
    except FileNotFoundError:
        saves = []

    if player.name not in saves:
        saves.append(player.name)

    with open("Save_list.json", "w") as file:
        json.dump(saves, file, indent=4)

def display_saves():
    try:
        with open("Save_list.json", "r") as file:
            saves = json.load(file)
            return saves
    except FileNotFoundError:
        print("No Saves")
        return []
def load(name):
    filename = name + ".json"

    with open(filename, "r") as file:
        save_data = json.load(file)

    return save_data 

def inv_save(player):
    items = []
    for item in player.inventory:
        items.append(item.name)
    return(items)

item_lookup = {
    # Swords
    models.starter_sword.name: models.starter_sword,
    models.knights_oath.name: models.knights_oath,

    # Bows
    models.starter_bow.name: models.starter_bow,
    models.woodmasters_bow.name: models.woodmasters_bow,
    models.bow_of_betrayal.name: models.bow_of_betrayal,
    models.bow_of_the_damned.name: models.bow_of_the_damned,

    # Staffs
    models.starter_staff.name: models.starter_staff,
    models.dead_mans_staff.name: models.dead_mans_staff,
    models.defectioners_staff.name: models.defectioners_staff,
    models.staff_of_the_fallen.name: models.staff_of_the_fallen,

    # Health Potions
    models.h_potion_low.name: models.h_potion_low,
    models.h_potion_mid.name: models.h_potion_mid,
    models.h_potion_high.name: models.h_potion_high,

    # Speed Potions
    models.sp_potion_low.name: models.sp_potion_low,
    models.sp_potion_mid.name: models.sp_potion_mid,
    models.sp_potion_high.name: models.sp_potion_high,

    # Strength Potions
    models.st_potion_low.name: models.st_potion_low,
    models.st_potion_mid.name: models.st_potion_mid,
    models.st_potion_high.name: models.st_potion_high,
    models.st_potion_extreme.name: models.st_potion_extreme,

    # Tomes
    models.tome_entrap.name: models.tome_entrap
}

def inv_load(name):
    filename = name + ".json"
    with open(filename, "r") as file:
        save_data = json.load(file)
        saved_items = save_data["inventory"]
        items = []
        for item in saved_items:
            items.append(item_lookup[item])
    return items
                    
