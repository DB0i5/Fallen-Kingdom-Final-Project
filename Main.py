import models
import story
import storage
player = None
map_level = 0
progress = 0
def classPicker(name):
    while True:
        print("=======Options=======")
        print("1. Knight")
        print("2. Archer")
        print("3. Warlock")
        print("=====================")
        player = input(f"Tell me, {name}, to which class of warrior do you belong to?: ").strip().upper()
        if player == "1" or player == "KNIGHT":
            player = models.knight
            player.name = name
            return player
        elif player == "2" or player == "ARCHER":
            player = models.archer
            player.name = name
            return player
        elif player == "3" or player == "WARLOCK":
            player = models.warlock
            player.name = name
            return player
        else:
            print("Invalid input, please try again.")

def DispMenuOptions():
    print("-----Menu-----")
    print("=" * 14)
    print("1. New Game")
    print("2. Load Game")
    print("3. Instructions")
    print("4. Delete Current Save File")


def NewGame():
    print("Starting New Game...")
    print("A kingdom once stood where only ruin remains.")
    print("Its people have scattered. Its rulers have fallen. And those who remain have long since abandoned hope.")
    print("Yet history has a peculiar habit of remembering those who rise when all others have fallen.")
    print("Perhaps yours is a name it will remember.")
    name = input("Tell me, traveler. What is your name?: ").strip().capitalize()
    print(f"{name}... A name not yet written in the histories of this kingdom")
    Player = classPicker(name)
    if Player.ChClass == "archer":
        print(f"Ahhh... an archer named {name}. How splendid!")
    else:
        print(f"Ahh... a {Player.ChClass} named {name}. How splendid!")
    print(f"Well, {name}, I shouldn't keep you long. You have quite the long journey ahead of you.")
    map_level = 0
    progress = 0
    return Player, map_level, progress
    


def LoadGame():
    print("Loading Save File...")
    print("=======Saves=======")
    saves = storage.display_saves()
    index = 1 
    for item in saves:
        print(f"{index}. {item}")
        index += 1
    print("===================")
    while True:
        save = input("Which save would you like to load? (/ to return to menu): ")
        if save.isdigit():
            index = int(save)-1
            if 0<= index < len(saves):
                save = saves[index]
                break
            else:
                print("Save does not exist. Please Choose a different save.")
        elif save == "/":
            return
        elif save in saves:
            break
    save_data = storage.load(save)
    if save_data["class"].lower() == "knight":
        player = models.knight
    elif save_data["class"].lower() == "archer":
        player = models.archer
    elif save_data["class"].lower() == "warlock":
        player = models.warlock
    player.name = save_data["name"]
    player.damage_factor = save_data["damage_factor"]
    player.turns = save_data["turns"]
    player.healing_factor = save_data["healing_factor"]
    player.heal_mult = save_data["heal_mult"]
    map_level = save_data["map_location"]
    progress = save_data["progression"]
    story.decision_handler.spared_enemies = save_data["spared_enemies"]
    story.decision_handler.spared_bosses = save_data["spared_bosses"]
    return player, map_level, progress


def Instructions():
    print("=======Instructions=======")
    # Add instructions here


def DelSavFil():
    validateDel = input(
        "Are you sure you would like to delete your current save file? "
        "This cannot be undone. (Y/N): "
    ).strip().lower()

    if validateDel == "y":
        print("Deleting...")
        # Add deletion code here
    else:
        print("Deletion cancelled.")


def Menu():
    while True:
        DispMenuOptions()
        print("=" * 17)
        MenuChoice = input("Pick an option: ").strip()

        if MenuChoice == "1":
            Player = NewGame()
            return Player

        elif MenuChoice == "2":
            loaded = LoadGame()
            if loaded is not None:
                return loaded

        elif MenuChoice == "3":
            Instructions()

        elif MenuChoice == "4":
            DelSavFil()

        else:
            print("Invalid option, please pick a provided option.")


player, map_level, progress = Menu()
if player is not None:
    storage.save(player, map_level, progress, story.decision_handler)
    storage.list_saves(player)
for ____ in range(0, 5, 1):
    print()
for paragraph in story.Story["prologue"]:
    print(paragraph)
    print()
print(progress)
# Future gameplay code goes here
