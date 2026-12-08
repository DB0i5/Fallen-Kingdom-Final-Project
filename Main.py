import models
import story
import storage
player = None
map_level = 0
location = 0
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
    location = 0
    progress = 0
    return Player, map_level, location, progress
    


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
    location = save_data.get("location", 0)
    story.decision_handler.spared_enemies = save_data["spared_enemies"]
    story.decision_handler.spared_bosses = save_data["spared_bosses"]
    return player, map_level, location, progress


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

def map1_prog(location, progress):
    paragraphs = story.Story[story.map1_keys[location]]

    print("\n" + paragraphs[progress])
    input("\nPress Enter to Continue...")

    progress += 1

    if progress >= len(paragraphs):
        progress = 0
        location += 1

    return location, progress


def map2_prog(location, progress):
    paragraphs = story.Story[story.map2_keys[location]]

    print("\n" + paragraphs[progress])
    input("\nPress Enter to Continue...")

    progress += 1

    if progress >= len(paragraphs):
        progress = 0
        location += 1

    return location, progress


def map3_prog(location, progress):
    paragraphs = story.Story[story.map3_keys[location]]

    print("\n" + paragraphs[progress])
    input("\nPress Enter to Continue...")

    progress += 1

    if progress >= len(paragraphs):
        progress = 0
        location += 1

    return location, progress


def boss_prog(progress):
    paragraphs = story.Story["boss_p"]

    print("\n" + paragraphs[progress])
    input("\nPress Enter to Continue...")

    progress += 1

    return progress

def combat_reg(player, enemy):
    p_turns = player.turns
    e_turns = enemy.turns
    weapon = None
    for item in player.inventory:
        if item.type == "sword" or item.type == "bow" or item.type == "staff":
            weapon = item
    p_damage = player.damage_factor * weapon.damage_mult
    while player.health > 0 and enemy.health > 0:
        enemy.turns = e_turns
        player.turns = p_turns
        while player.turns > 0 and enemy.health > 0: 
            print("=======Options=======")
            print("1. Items")
            print("2. Attack")
            print("=====================")
            choice = input("What will you do? ")
            if choice == "2" or choice.upper() == "ATTACK":
                enemy.HealthLoss(p_damage)
                player.turns -= 1
        if enemy.health > 0:
            while enemy.turns > 0 and player.health > 0: 
                if enemy.health > enemy.max_health * .25 and enemy.health - p_damage > 0:
                    player.HealthLoss(enemy.attack())
                    enemy.turns -=1
                else:
                    enemy.HealthGain()
                    enemy.turns -=1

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


player, map_level, location, progress = Menu()
storage.save(player, map_level, location, progress, story.decision_handler)
storage.list_saves(player)

if player is not None:
    storage.list_saves(player)

    if map_level == 0 and location == 0 and progress == 0:
        for paragraph in story.Story["prologue"]:
            print("\n" + paragraph)
            input("\nPress Enter to Continue...")

    while map_level < 4:

        if map_level == 0:
            location, progress = map1_prog(location, progress)

            if location >= len(story.map1_keys):
                map_level += 1
                location = 0
                progress = 0

        elif map_level == 1:
            location, progress = map2_prog(location, progress)

            if location >= len(story.map2_keys):
                map_level += 1
                location = 0
                progress = 0

        elif map_level == 2:
            location, progress = map3_prog(location, progress)

            if location >= len(story.map3_keys):
                map_level += 1
                location = 0
                progress = 0

        elif map_level == 3:
            if progress < len(story.Story["boss_p"]):
                progress = boss_prog(progress)
            else:
                print("\nFinal boss encounter not implemented.")
                break
