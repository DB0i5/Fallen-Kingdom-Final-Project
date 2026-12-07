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
    "spared_bosses": decisions.spared_bosses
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
