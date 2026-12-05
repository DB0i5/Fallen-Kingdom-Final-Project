print("THIS IS THE UPDATED TEST FILE")
choosing = True
player = None
import story
import models
decisions = story.decisions()
#Character Creation
name = input("What will your Character name be?: ")
while choosing == True:
    print("Character Menu")
    print("==============")
    print("1. Knight")
    print("2. Archer")
    print("3. Warlock")
    choice = input("Choose your Character: ").strip().upper()
    if choice == "1" or choice == "KNIGHT":
        player = models.knight
        player.name = name
        choosing = False
    elif choice == "2" or choice == "ARCHER":
        player = models.archer
        player.name = name
        choosing = False
    elif choice == "3" or choice == "WARLOCK":
        player = models.warlock
        player.name = name
        choosing = False
    else:
        print("Invalid Option, please choose from one of the presented character options.")
player.create_inventory()
player.display_info()


print("This is a test for a combat system")
player.display_info()
models.mother_of_the_graves.disp_info()
models.goblin_peasant.disp_info() 

for item in player.inventory:
    print(item.name)
player.inventory.append(models.h_potion_high)

for item in player.inventory:
    print(item.name)
player.health = 15

player.display_info()
use_item = input("You have a health potion would you like to use it?: ").strip()
if use_item == "y":
    player.health += models.h_potion_high.heal_factor 
    player.remove_item(models.h_potion_high)
player.display_info()
for item in player.inventory:
    print(item.name)

def print_options():
    print("=======Options=======")
    print("1. Attack")
    print("2. Heal")
    print("3. Secret third option only for Helen from HR")
    option = int(input("What would you like to do?: "))
    print("=====================")
    return option

while models.mother_of_the_graves.health > 0 and player.health > 0:
    if player.damage_factor < models.mother_of_the_graves.health:
        option = print_options()
        if option == 1:
            models.mother_of_the_graves.health -= player.damage_factor
            models.mother_of_the_graves.disp_info()
        elif option == 2:
            player.health += models.h_potion_high.heal_factor
            player.display_info()
        elif option == 3 and player.name == "Helen From HR":
            print("Youre a loser")
        elif option == 3 and player.name != "Helen From HR":
            print("Name Requirement Not Met.")
        else:
            print("Invalid Option")
    elif player.damage_factor >= models.mother_of_the_graves.health:
        decision = decisions.choose(models.mother_of_the_graves)
        break
