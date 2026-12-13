import models
import story
import storage
import random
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
    Player.create_inventory()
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

    inv_data = storage.inv_load(save)
    player.inventory = inv_data

    player.name = save_data["name"]
    player.health = save_data["health"]
    player.max_health = save_data["max_health"]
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
    print("\n========== THE FALLEN KINGDOM ==========")
    print("               INSTRUCTIONS")
    print("========================================")

    print("\n========== GETTING STARTED ==========")
    print("Begin your journey by selecting New Game.")
    print("Enter your character's name and choose between three classes:")
    print("1. Knight")
    print("2. Archer")
    print("3. Warlock")
    print("Each class has its own starting attributes.")
    print("Your objective is to reclaim the fallen kingdom.")

    print("\n========== NAVIGATION ==========")
    print("Press Enter to progress through the story.")
    print("When presented with options, enter the corresponding number.")
    print("During combat, you may also enter the name of an available option.")

    print("\n========== COMBAT ==========")
    print("Combat is divided into rounds.")
    print("Both you and your enemy have a limited number of turns per round.")
    print("Attacking or using an item generally consumes one turn.")
    print("Once your turns are exhausted, the enemy takes their turns.")
    print("Enemies may choose to attack or restore their health.")
    print("Your turns are restored at the beginning of each round.")
    print("If your health reaches zero, your journey ends.")

    print("\n========== ITEMS ==========")
    print("Select Items during combat to access your inventory.")
    print("Health Potions restore a portion of your health.")
    print("Speed Potions grant additional turns during the current round.")
    print("Strength Potions increase your damage for the current round.")
    print("Tomes of Entrapment prevent the enemy from taking their turns.")
    print("Using a Tome of Entrapment also forfeits your remaining turns.")
    print("Consumable items are removed from your inventory upon use.")
    print("Choose your items carefully, as supplies are limited.")
    print("Select Back or enter 0 to return to the combat menu without using an item.")

    print("\n========== MERCY ==========")
    print("Not every enemy needs to be killed.")
    print("When your potential damage for the remainder of a round is")
    print("equal to or greater than the enemy's remaining health,")
    print("you may be presented with the opportunity to spare them.")
    print("Certain enemies will only accept mercy based on your previous decisions.")
    print("Choose carefully. Your decisions may influence the fate of the kingdom.")

    print("\n========== REWARDS AND UPGRADES ==========")
    print("Defeating or sparing enemies rewards you with loot.")
    print("Loot may contain potions, tomes, and permanent health upgrades.")
    print("Overcoming regional bosses grants an additional turn per round.")
    print("Your health is fully restored after overcoming an enemy.")

    print("\n========== SAVING AND LOADING ==========")
    print("To save your game, type SAVE instead of pressing Enter")
    print("during the story leading up to regional encounters.")
    print("Saving is not available during combat.")
    print("To resume your journey, select Load Game from the main menu.")
    print("Select your desired save file by its name or corresponding number.")
    print("Enter / while selecting a save file to return to the main menu.")
    print("Remember to save regularly to avoid losing progress.")

    print("\n========== YOUR JOURNEY ==========")
    print("Manage your resources wisely.")
    print("Consider the consequences of your actions.")
    print("Your choices will determine the legacy you leave behind.")
    print("The fate of the Fallen Kingdom rests in your hands.")

    input("\nPress Enter To Return To Menu...")
    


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

def map1_prog(location, progress, player):
    paragraphs = story.Story[story.map1_keys[location]]

    print("\n" + paragraphs[progress])
    save = input("\nPress Enter to Continue...")
    if save.upper() == "SAVE":
        storage.save(player, 0, location, progress, story.decision_handler)
        print("Save Successful")


    progress += 1

    if progress >= len(paragraphs):
        if location == 0:
            result = combat_reg(player, models.goblin_peasant)
        elif location == 1: 
            result = combat_reg(player, models.goblin_runt)
        elif location == 2:
            result = combat_reg(player, models.goblin_soldier)
        elif location == 3:
            result = combat_boss(player, models.goblin_king) 

        if result == "killed":
            outcome = "kill"
        elif result == "spared":
            outcome = "spare"
        elif result == "dead":
            outcome = "dead"
        
        if outcome == "kill" or outcome == "spare":
            for line in story.Story[story.map1_keys[location][:-1] + "a_" + outcome]:
                print("\n" + line)
                input("\nPress Enter To Continue...")
            progress = 0
            location += 1
        else:
            print(story.dead)

    return location, progress


def map2_prog(location, progress, player):
    paragraphs = story.Story[story.map2_keys[location]]

    print("\n" + paragraphs[progress])
    save = input("\nPress Enter to Continue...")
    if save.upper() == "SAVE":
        storage.save(player, 1, location, progress, story.decision_handler)
        print("Save Successful")
        

    progress += 1

    if progress >= len(paragraphs):
        if location == 0:
            result = combat_reg(player, models.army_soldier)
        elif location == 1: 
            result = combat_reg(player, models.army_archer)
        elif location == 2:
            result = combat_reg(player, models.army_high_rank)
        elif location == 3:
            result = combat_boss(player, models.army_leader) 

        if result == "killed":
            outcome = "kill"
        elif result == "spared":
            outcome = "spare"
        elif result == "dead":
            outcome = "dead"
        
        if outcome == "kill" or outcome == "spare":
            for line in story.Story[story.map2_keys[location][:-1] + "a_" + outcome]:
                print("\n" + line)
                input("\nPress Enter To Continue...")
            progress = 0
            location += 1
        else:
            print(story.dead)

    return location, progress


def map3_prog(location, progress, player):
    paragraphs = story.Story[story.map3_keys[location]]

    print("\n" + paragraphs[progress])
    save = input("\nPress Enter to Continue...")
    if save.upper() == "SAVE":
        storage.save(player, 2, location, progress, story.decision_handler)
        print("Save Successful")

    progress += 1

    if progress >= len(paragraphs):
        if location == 0:
            result = combat_reg(player, models.undead_soldier)
        elif location == 1: 
            result = combat_reg(player, models.skelatal_troop)
        elif location == 2:
            result = combat_reg(player, models.undead_mage)
        elif location == 3:
            result = combat_boss(player, models.mother_of_the_graves) 

        if result == "killed":
            outcome = "kill"
        elif result == "spared":
            outcome = "spare"
        elif result == "dead":
            outcome = "dead"

        if outcome == "kill" or outcome == "spare":
            for line in story.Story[story.map3_keys[location][:-1] + "a_" + outcome]:
                print("\n" + line)
                input("\nPress Enter To Continue...")
            progress = 0
            location += 1
        else:
            print(story.dead)

        

    return location, progress


def boss_prog(progress):
    boss_end = 0
    if len(story.decision_handler.spared_bosses) == 0:
        paragraphs = story.Story["boss_p"]
        for line in paragraphs:
            print("\n" + paragraphs[progress])
            input("\nPress Enter to Continue...")
            progress += 1
    else:
        paragraphs = story.Story["boss_p_support"]
        for line in paragraphs:
            print("\n" + paragraphs[progress])
            input("\nPress Enter to Continue...")
            progress += 1
        for enemy in story.decision_handler.spared_bosses:
            if enemy == "Ardin The Great":
                enemy = "Ardin"
            for line in story.Story["boss_ally_" + enemy.lower()]:
                print(line)
                input("\nPress Enter To Continue...")
        for line in story.Story["boss_p_support_final"]:
            print(line)
            input("\nPress Enter To Continue...")
    result = combat_final(player, models.King_of_the_corrupted)
    if result == "killed":
        if len(story.decision_handler.spared_bosses) > 0:
            for line in story.Story["boss_a_support"]:
                print("\n" + line)
                input("\nPress Enter To Continue...")
            for boss in story.decision_handler.spared_bosses:
                if boss == "Ardin The Great":
                    boss = "ardin"
                for line in story.Story["boss_ending_"+boss.lower()]:
                    print(line)
                    input("\nPress Enter To Continue...")

        else:
            for line in story.Story["boss_a"]:
                print(line)
                input("\nPress Enter To Continue...")
    elif result == "dead":
        for line in story.Story["boss_a_dead"]:
            print(line)
            input("\nPress Enter To Continue...")
            
    

def combat_items(player):
    items = {

    }
    item_disp = {

    }
    item_count = 1
    for item in player.inventory:
        if item.type == "potion" or item.type == "tome":
            if item.name in items:
                items[item.name] += 1
            else: 
                items[item.name] = 1
                item_disp[str(item_count)] = item.name
                item_count += 1
    
    while True:
        enemy_skip = 0
        count = 1
        selected_item = None
        print("==========Options==========")
        for name, quant in items.items():
            print(f"{count}. {name}: {quant}")
            count += 1
        print("0. Back")
        print("===========================")
        item_select = input("What shall you use? ")
        if item_select.upper() == "0" or item_select.upper() == "BACK":
            return 0
        for number, name in item_disp.items():
            if item_select.upper() == number or item_select.upper() == name.upper():
                for item in player.inventory:
                    if item.name == name:
                        selected_item = item
                        break
        if selected_item == None:
            print(f"{item_select} is not upon you.")
        else:
            break
    enemy_skip = 0
    if selected_item.heal_factor > 0:
        player.HealthGain(selected_item.heal_factor)
        print(f"You used {selected_item.name}! Health increased by {selected_item.heal_factor}, your health is now {player.health}/{player.max_health}.")
    elif selected_item.turn > 0:
        player.turns += selected_item.turn
        print(f"You used {selected_item.name}! +{selected_item.turn} turns this round!")
    elif selected_item.dam_mult > 0:
        player.damage_factor *= selected_item.dam_mult
        print(f"You used {selected_item.name}! Damage for the rest of this round is now multiplied by {selected_item.dam_mult}")
    elif selected_item.turn == 0 and selected_item.heal_factor == 0 and selected_item.dam_mult == 0:
        player.turns = selected_item.turn
        enemy_skip = 1
        print(f"You used {selected_item.name}! Chains shoot up from the ground, wrapping around the enemy's wrists and pulling them to their knees. Their turn is skipped for this round, and the rest of your energy is drained.")
    player.remove_item(selected_item)
    if player.turns > 0:
        player.turns -= 1
    input("\nPress Enter To Continue...")
    return enemy_skip

def combat_reg(player, enemy):
    chest = random.randint(1, 100)
    if enemy.map == 1:
        if chest <56:
            chest = models.worn_supply_chest
        elif 56<= chest <= 90:
            chest = models.goblin_chest
        else: 
            chest = models.chieftains_treasure
    elif enemy.map == 2:
        if chest <56:
            chest = models.soldiers_supply_chest
        elif 56<= chest <= 90:
            chest = models.military_strongbox
        else: 
            chest = models.commanders_cache
    elif enemy.map == 3:
        if chest <56:
            chest = models.forgotten_coffers
        elif 56<= chest <= 90:
            chest = models.crypt_chest
        else: 
            chest = models.necromancers_reliquary
    spared = False
    p_turns = player.turns
    e_turns = enemy.turns
    p_strength = player.damage_factor
    enemy_skip = 0
    weapon = None
    for item in player.inventory:
        if item.type == "sword" or item.type == "bow" or item.type == "staff":
            weapon = item
    while player.health > 0 and enemy.health > 0 and spared == False:
        enemy.turns = e_turns
        player.turns = p_turns
        player.damage_factor = p_strength
        enemy_skip = 0
        while player.turns > 0 and enemy.health > 0 and spared == False:
            player.display_info()
            p_damage = player.damage_factor * weapon.damage_mult
            while True:
                if p_damage * player.turns >= enemy.health:
                    print("You can now spare this enemy!")
                    print("=======Options=======")
                    print("1. Kill")
                    print("2. Spare")
                    print("=====================")
                    choice = input("What will you do? ")
                    if choice == "1" or choice.upper() == "KILL":
                        enemy.health = 0
                        break
                    elif choice == "2" or choice.upper() == "SPARE":
                        spared = True
                        break
                    else:
                        print("It seems you do not have the ability to do that!") 
                else:
                    print("=======Options=======")
                    print("1. Items")
                    print("2. Attack")
                    print("=====================")
                    choice = input("What will you do? ")
                    if choice == "1" or choice.upper() == "ITEMS":
                        enemy_skip = combat_items(player)
                        break
                    elif choice == "2" or choice.upper() == "ATTACK":
                        print(f"You attack the enemy, dealing {p_damage} damage.")
                        enemy.HealthLoss(p_damage)
                        player.turns -= 1
                        input("\nPress Enter to Continue...")
                        break
                    else: 
                        print("It seems you do not have the ability to do that!")
        if enemy.health > 0 and enemy_skip == 0 and spared == False:
            enemy.disp_info()
            while enemy.turns > 0 and player.health > 0: 
                if enemy.health > enemy.max_health * .25 and enemy.health - p_damage > 0:
                    player.HealthLoss(enemy.attack())
                    enemy.turns -=1
                    print(f"{enemy.type} attacks dealing {enemy.damage_factor} damage.")
                    input("\nPress Enter to Continue...")
                else:
                    enemy.HealthGain()
                    enemy.turns -=1
                    print(f"{enemy.type} heals, bringing their health up to {enemy.health}.")
                    input("\nPress Enter to Continue...")
    enemy.turns = e_turns
    player.turns = p_turns
    player.damage_factor = p_strength

    if spared == True:
        print("The act of mercy restores your mind body and spirit! Health restored.")
        input("\nPress Enter to Continue...")
        
        print(f"The enemy is grateful for your mercy. As a token of appreciation they point to a nearby loot box with the words {chest.name} engraved into it.")
        story.decision_handler.spare(enemy)
        input("\nPress Enter to Continue...")
        for item in chest.inventory:
            if item.type == "Upgrade":
                player.h_upgrade(item)
                print(f"You recieved a health upgrade! Max Health: {player.max_health}")
                input("\nPress Enter to Continue...")
            else: 
                player.inventory.append(item)
                print(f"You've recieved {item.name}!")
                input("\nPress Enter to Continue...")
        player.health = player.max_health
        return "spared"
    elif spared == False and enemy.health <= 0:
        print("The sight of your fallen enemy fills you with relief! Health restored.")
        input("\nPress Enter to Continue...")
        
        print(f"The enemy falls, and nearby lies a chest with the words {chest.name} engraved into it! You step over and open it up.")
        input("\nPress Enter to Continue...")
        for item in chest.inventory:
            if item.type == "Upgrade":
                player.h_upgrade(item)
                print(f"You recieved a health upgrade! Max Health: {player.max_health}")
                input("\nPress Enter to Continue...")
            else: 
                player.inventory.append(item)
                print(f"You've recieved {item.name}!")
                input("\nPress Enter to Continue...")
        player.health = player.max_health
        return "killed"
    elif spared == False and player.health <= 0:
        return "dead"

def combat_boss(player, enemy):
    chest = None
    if enemy.map == 1:
        chest = models.damrogs_royal_hoard
    elif enemy.map == 2:
        chest = models.ardins_war_treasury
    elif enemy.map == 3:
        chest = models.isadoras_forbidden_vault
    spared = False
    p_turns = player.turns
    e_turns = enemy.turns
    p_strength = player.damage_factor
    enemy_skip = 0
    weapon = None
    for item in player.inventory:
        if item.type == "sword" or item.type == "bow" or item.type == "staff":
            weapon = item
    while player.health > 0 and enemy.health > 0 and spared == False:
        enemy.turns = e_turns
        player.turns = p_turns
        player.damage_factor = p_strength
        enemy_skip = 0
        while player.turns > 0 and enemy.health > 0 and spared == False:
            player.display_info()
            p_damage = player.damage_factor * weapon.damage_mult
            while True:
                if p_damage * player.turns >= enemy.health:
                    if enemy.map == 1 and story.decision_handler.spared_enemies == 3:
                        print("You can now spare this enemy!")
                        print("=======Options=======")
                        print("1. Kill")
                        print("2. Spare")
                        print("=====================")
                        choice = input("What will you do? ")
                    elif enemy.map == 2 and story.decision_handler.spared_enemies == 6 and len(story.decision_handler.spared_bosses) == 1:
                         print("You can now spare this enemy!")
                         print("=======Options=======")
                         print("1. Kill")
                         print("2. Spare")
                         print("=====================")
                         choice = input("What will you do? ")
                    elif enemy.map == 3 and story.decision_handler.spared_enemies == 9 and len(story.decision_handler.spared_bosses) == 2:
                        print("You can now spare this enemy!")
                        print("=======Options=======")
                        print("1. Kill")
                        print("2. Spare")
                        print("=====================")
                        choice = input("What will you do?")
                    else: 
                        print(f"{enemy.name} senses the death of a fellow kingdom member, they will not accept mercy by your hand.")
                        print("========Options========")
                        print("Mercy is off the table")
                        print("=======================")
                        input("Press Enter To Kill... ")
                        enemy.health = 0
                        break

                    if choice == "1" or choice.upper() == "KILL":
                        enemy.health = 0
                        break
                    elif choice == "2" or choice.upper() == "SPARE":
                        spared = True
                        break
                    else:
                        print("It seems you do not have the ability to do that!") 
                else:
                    print("=======Options=======")
                    print("1. Items")
                    print("2. Attack")
                    print("=====================")
                    choice = input("What will you do? ")
                    if choice == "1" or choice.upper() == "ITEMS":
                        enemy_skip = combat_items(player)
                        break
                    elif choice == "2" or choice.upper() == "ATTACK":
                        print(f"You attack the enemy, dealing {p_damage} damage.")
                        enemy.HealthLoss(p_damage)
                        player.turns -= 1
                        input("\nPress Enter to Continue...")
                        break
                    else: 
                        print("It seems you do not have the ability to do that!")
        if enemy.health > 0 and enemy_skip == 0 and spared == False:
            enemy.disp_info()
            while enemy.turns > 0 and player.health > 0: 
                if enemy.health > enemy.max_health * .25 and enemy.health - p_damage > 0:
                    player.HealthLoss(enemy.attack())
                    enemy.turns -=1
                    print(f"{enemy.type} attacks dealing {enemy.damage_factor} damage.")
                    input("\nPress Enter to Continue...")
                else:
                    enemy.HealthGain()
                    enemy.turns -=1
                    print(f"{enemy.type} heals, bringing their health up to {enemy.health}.")
                    input("\nPress Enter to Continue...")
    enemy.turns = e_turns
    player.turns = p_turns
    player.damage_factor = p_strength

    if spared == True:
        print("The act of mercy restores your mind body and spirit! Health restored.")
        input("\nPress Enter to Continue...")
        player.turns += 1
        print(f"Turn Upgrade Received! You now have {player.turns} turns per round.")
        input("\nPress Enter to Continue")
        
        print(f"{enemy.name} is grateful for your mercy! They take you to their personal stash. Labeled with a sign: {chest.name}")
        story.decision_handler.spare(enemy)
        input("\nPress Enter to Continue...")
        for item in chest.inventory:
            if item.type == "Upgrade":
                player.h_upgrade(item)
                print(f"You recieved a health upgrade! Max Health: {player.max_health}")
                input("\nPress Enter to Continue...")
            else: 
                player.inventory.append(item)
                print(f"You've recieved {item.name}!")
                input("\nPress Enter to Continue...")
        player.health = player.max_health
        return "spared"
    elif spared == False and enemy.health <= 0:
        print("The sight of your fallen enemy fills you with relief! Health restored.")
        input("\nPress Enter to Continue...")
        player.turns += 1
        print(f"Turn Upgrade Received! You now have {player.turns} turns per round.")
        input("\nPress Enter To Continue...")
        
        print(f"{enemy.name} falls, and without hesitation you make your way towards a building. The words {chest.name} hanging above its door frame.")
        input("\nPress Enter to Continue...")
        for item in chest.inventory:
            if item.type == "Upgrade":
                player.h_upgrade(item)
                print(f"You recieved a health upgrade! Max Health: {player.max_health}")
                input("\nPress Enter to Continue...")
            else: 
                player.inventory.append(item)
                print(f"You've recieved {item.name}!")
                input("\nPress Enter to Continue...")
        player.health = player.max_health
        return "killed"
    elif spared == False and player.health <= 0:
        return "dead"

def combat_final(player, enemy):
    notification = 0
    p_turns = player.turns
    e_turns = enemy.turns
    p_strength = player.damage_factor
    enemy_skip = 0
    weapon = None
    for item in player.inventory:
        if item.type == "sword" or item.type == "bow" or item.type == "staff":
            weapon = item
    while player.health > 0 and enemy.health > 0:
        enemy.turns = e_turns
        player.turns = p_turns
        player.damage_factor = p_strength
        enemy_skip = 0
        while player.turns > 0 and enemy.health > 0:
            player.display_info()
            p_damage = player.damage_factor * weapon.damage_mult
            while True:
                print("=======Options=======")
                print("1. Items")
                print("2. Attack")
                print("=====================")
                choice = input("What will you do? ")
                if choice == "1" or choice.upper() == "ITEMS":
                    enemy_skip = combat_items(player)
                    break
                elif choice == "2" or choice.upper() == "ATTACK":
                    print(f"You attack the enemy, dealing {p_damage} damage.")
                    enemy.HealthLoss(p_damage)
                    player.turns -= 1
                    input("\nPress Enter to Continue...")
                    break
                else: 
                    print("It seems you do not have the ability to do that!")
        if len(story.decision_handler.spared_bosses) > 0:
            spared = story.decision_handler.spared_bosses
            for boss in spared:
                if enemy.health > 0:
                    if boss == "Damrog":
                        print(f"Damrog throws rusty throwing stars at Malichondrin, dealing {models.goblin_king.damage_factor} damage.")
                        enemy.HealthLoss(models.goblin_king.damage_factor)
                        input("\nPress Enter to Continue...")
                    elif boss == "Ardin The Great":
                        print(f"Ardin rushes Malichondrin, swinging his sword. The blow connecting, Malichondrin takes {models.army_leader.damage_factor} damage.")
                        enemy.HealthLoss(models.army_leader.damage_factor)
                        input("\nPress Enter to Continue...")
                    elif boss == "Isidora":
                        print(f"Isidora slams her staff on the ground, the room shakes, Malichondrin stumbles. She points her staff at Malichondrin and from the tip, a beam as bright as the sun and blue as the sky bursts. Malichondrin takes {models.mother_of_the_graves.damage_factor} damage.")
                        enemy.HealthLoss(models.mother_of_the_graves.damage_factor)
                        input("\nPress Enter to Continue...")
                else:
                    break
        else:
            if notification == 0:
                print("Nobody is here to help with this battle.")
                notification += 1
        if enemy.health > 0 and enemy_skip == 0:
            enemy.disp_info()
            while enemy.turns > 0 and player.health > 0: 
                if enemy.health > enemy.max_health * .25 and enemy.health - p_damage > 0:
                    player.HealthLoss(enemy.attack())
                    enemy.turns -=1
                    print(f"{enemy.type} attacks dealing {enemy.damage_factor} damage.")
                    input("\nPress Enter to Continue...")
                else:
                    enemy.HealthGain()
                    enemy.turns -=1
                    print(f"{enemy.type} heals, bringing their health up to {enemy.health}.")
                    input("\nPress Enter to Continue...")
    enemy.turns = e_turns
    player.turns = p_turns
    player.damage_factor = p_strength

    if player.health <= 0:
        return "dead"
    elif enemy.health <= 0:
        return "killed"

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
            choice = input("\nPress Enter to Continue...")
            if choice.upper() == "SAVE":
                storage.save(player, map_level, location, progress, story.decision_handler)
                print("Save Successful")
            elif input == "":
                continue

    while map_level < 4 and player.health > 0:

        if map_level == 0:
            location, progress = map1_prog(location, progress, player)

            if location >= len(story.map1_keys):
                map_level += 1
                location = 0
                progress = 0

        elif map_level == 1:
            location, progress = map2_prog(location, progress, player)

            if location >= len(story.map2_keys):
                map_level += 1
                location = 0
                progress = 0

        elif map_level == 2:
            location, progress = map3_prog(location, progress, player)

            if location >= len(story.map3_keys):
                map_level += 1
                location = 0
                progress = 0

        elif map_level == 3:
            boss_prog(progress)
            break
