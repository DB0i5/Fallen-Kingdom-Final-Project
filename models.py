class Player:
    def __init__(self, name, health, ChClass, damage_factor, turns, healing_factor, max_health, heal_mult):
        self.name = name
        self.health = health
        self.ChClass = ChClass
        self.damage_factor = damage_factor
        self.turns = turns
        self.healing_factor = healing_factor
        self.max_health = max_health
        self.heal_mult = heal_mult

    def create_inventory(self):
        self.inventory=[]
        if self.ChClass == "Knight":
            self.inventory.append(starter_sword)
        elif self.ChClass == "Archer":
            self.inventory.append(starter_bow)
        elif self.ChClass == "Warlock":
            self.inventory.append(starter_staff)

    def HealthLoss(self, damage):
        if damage >= self.health:
            self.health = 0
        else:
            self.health -= damage

    def HealthGain(self):
        heal = round(self.heal_mult * self.healing_factor)
        if self.health + heal > self.max_health:
            self.health = self.max_health
        else:
            self.health += heal

    def Attack(self):
        return self.damage_factor
    def h_upgrade(self, item):
        if item == health_upgrade_I or item == health_upgrade_II:
            self.max_health += item.heal_factor
    def display_info(self):
        btm_dec_txt = len(self.ChClass) + 14
        print(f"======={self.ChClass}=======")
        print(f"Name: {self.name}")
        print(f"Class: {self.ChClass}")
        print(f"Health: {self.health}/{self.max_health}")
        print(f"Turns: {self.turns}")
        print("="*btm_dec_txt)
    def remove_item(self, item):
        self.inventory.remove(item)

class Enemy:
    def __init__(self, type, name, health, damage_factor, turns, healing_factor, max_health, level, boss):
        self.type = type
        self.name = name
        self.health = health
        self.damage_factor = damage_factor
        self.turns = turns
        self.healing_factor = healing_factor
        self.max_health = max_health
        self.level = level
        self.boss = boss

    def HealthLoss(self, damage):
        if damage >= self.health:
            self.health = 0
        else:
            self.health -= damage

    def HealthGain(self):
        heal = self.healing_factor
        if self.health + heal > self.max_health:
            self.health = self.max_health
        else:
            self.health += heal

    def attack(self):
        return self.damage_factor
    def disp_info(self):
        prt_btm = len(self.type) + 14
        print(f"======={self.type}=======")
        if self.boss: 
            print(f"Name: {self.name}") 
        print(f"Health: {self.health}/{self.max_health}")
        print(f"Turns: {self.turns}")
        print("="*prt_btm)


class item:
    def __init__(self, name, heal_factor, damage_factor, type, damage_mult, turn, heal_mult):
        self.heal_factor = heal_factor
        self.dam_factor = damage_factor
        self.type = type
        self.dam_mult = damage_mult
        self.turn = turn
        self.heal_mult = heal_mult
        self.name = name


class weapon:
    def __init__(self, damage_mult, heal_mult, type, name):
        self.damage_mult = damage_mult
        self.heal_mult = heal_mult
        self.type = type
        self.name = name



class container:
    def __init__(self, rarity, map_level, name):
        self.rarity = rarity
        self.map_level = map_level
        self.name = name
        self.inventory = []


#----------------------------------------------------------        
#Items=====================================================
tome_entrap = item("Tome of Entrapment", 0, 0, "tome", 0, 0, 0)
h_potion_low = item("Lesser Health Potion", 25, 0, "potion", 0, 0, 0)
h_potion_mid = item("Health Potion", 50, 0, "potion", 0, 0, 0)
h_potion_high = item("Greater Health Potion", 75, 0, "potion", 0, 0, 0)
sp_potion_low = item("Lesser Speed Potion", 0, 0, "potion", 0, 1, 0)
sp_potion_mid = item("Speed Potion", 0, 0, "potion", 0, 2, 0)
sp_potion_high = item("Greater Speed Potion", 0, 0, "potion", 0, 3, 0)
st_potion_low = item("Lesser Strength Potion", 0, 0, "potion", 1.25, 0, 0)
st_potion_mid = item("Strength Potion", 0, 0, "potion", 1.5, 0, 0)
st_potion_high = item("Greater Strength Potion", 0, 0, "potion", 1.75, 0, 0)
st_potion_extreme = item("Strength of the Gods", 0, 0, "potion", 2, 0, 0)
tome_taint = item("Tome of Tainted Healing", 0, 0, "tome", 0, 0, 0.75)
tome_cursed_blood = item("Tome of Cursed Blood", 0, 45, "tome", 1.25, 0, 0.1)
featherweight_I = item("Featherweight I", 0, 0, "charm", 0, 1, 0)
featherweight_II = item("Featherweight II", 0, 0, "charm", 0, 2, 0)
featherweight_III = item("Featherweight III", 0, 0, "charm", 0, 3, 0)
angelic_blessing_I = item("Angelic Blessing I", 0, 0, "charm", 1.15, 0, 0)
angelic_blessing_II = item("Angelic Blessing II", 0, 0, "charm", 1.2, 0, 0)
angelic_blessing_III = item("Angelic Blessing III", 0, 0, "charm", 1.25, 0, 0)
angelic_blessing_IV = item("Angelic Blessing IV", 0, 0, "charm", 1.45, 0, 0)
angelic_blessing_V = item("Angelic Blessing V", 0, 0, "charm", 1.5, 0, 0)
ferocity_I = item("Ferocity I", 0, 10, "charm", 0, 0, 0)
ferocity_II = item("Ferocity II", 0, 15, "charm", 0, 0, 0)
ferocity_III = item("Ferocity III", 0, 20, "charm", 0, 0, 0)
ferocity_IV = item("Ferocity IV", 0, 25, "charm", 0, 0, 0)
ferocity_V = item("Ferocity V", 0, 30, "charm", 0, 0, 0)
health_upgrade_I = item("Health Upgrade I", 10, 0, "Upgrade", 0, 0, 0)
health_upgrade_II = item("Health Upgrade II", 25, 0, "Upgrade", 0, 0, 0)
#(add more as more is developed)
#==========================================================
#----------------------------------------------------------

#----------------------------------------------------------
#Weapons===================================================
starter_sword = weapon(1, 1, "sword", "Trainers Sword")
knights_oath = weapon(1.5, 1, "sword", "Blade of the Oath")
oathbreakers_edge = weapon (3, 1, "sword", "Oathbreakers Edge")
cursed_blade = weapon (5.5, 2.5, "sword", "Cursed Blade")
starter_bow = weapon(1, 1, "bow", "Trainers Bow")
woodmasters_bow = weapon(1.25, 1, "bow", "Woodmasters Bow")
bow_of_betrayal = weapon(3.25, 1, "bow", "Bow of Betrayal")
bow_of_the_damned = weapon(7.25, 1.25, "bow", "Bow of the Damned")
starter_staff = weapon(1, 1.25, "staff", "Trainers Staff")
dead_mans_staff = weapon(1.5, 2, "staff", "Dead Mans Staff")
defectioners_staff = weapon(2, 2.5, "staff", "Defectioners Staff")
staff_of_the_fallen = weapon(7.25, 4, "staff", "Staff of the Fallen")
#==========================================================
#----------------------------------------------------------


#----------------------------------------------------------
#Enemies===================================================
goblin_peasant = Enemy("Goblin Peasant", None, 50, 10, 1, 5, 50, 1, False)
goblin_runt = Enemy("Goblin Runt", None, 75, 20, 1, 15, 75, 2, False)
goblin_soldier = Enemy("Goblin Soldier", None, 100, 20, 2, 18, 100, 3, False)
goblin_king = Enemy("Goblin King", "Damrog", 150, 30, 2, 25, 150, 4, True)
army_soldier = Enemy("Soldier", None, 100, 25, 1, 20, 100, 1, False)
army_archer = Enemy("Archer", None, 125, 30, 2, 25, 125, 2, False)
army_high_rank = Enemy("High rank officer", None, 150, 30, 1, 30, 150, 3, False)
army_leader = Enemy("Leader of the royal army", "Ardin The Great", 200, 40, 1, 35, 200, 4, True)
undead_soldier = Enemy("Undead soldier", None, 150, 25, 1, 20, 150, 1, False)
skelatal_troop = Enemy("Skelital Troop", None, 175, 35, 2, 30, 175, 2, False)
undead_mage = Enemy("Undead Mage", None, 200, 40, 3, 45, 200, 3, False)
mother_of_the_graves = Enemy("Mother of the Graves", "Isidora", 250, 45, 3, 50, 250, 4, True)
King_of_the_corrupted = Enemy("King of the Corrupted", "Malichondrin", 350, 75, 3, 75, 350, 1, True)
#==========================================================
#----------------------------------------------------------


#----------------------------------------------------------
#Player====================================================
knight = Player(None, 125, "Knight", 30, 1, 20, 125, 1)
archer = Player(None, 100, "Archer", 20, 2, 25, 100, 1)
warlock = Player(None, 100, "Warlock", 25, 1, 30, 100, 1)
#==========================================================
#----------------------------------------------------------


#----------------------------------------------------------
#Container=================================================

#----------------------------------------------------------
#Map 1=====================================================
worn_supply_chest = container("good", 1, "Worn supply chest")
worn_supply_chest.inventory=[h_potion_low, st_potion_low, sp_potion_low]
goblin_chest = container("great", 1, "Goblin chest")
goblin_chest.inventory=[h_potion_low, sp_potion_mid, featherweight_I]
chieftains_treasure = container("impeccable", 1, "Chieftain's treasure")
chieftains_treasure.inventory=[h_potion_mid, st_potion_high, ferocity_I]
damrogs_royal_hoard = container("godly", 1, "Damrog's Royal Hoard")
damrogs_royal_hoard.inventory=[h_potion_high, st_potion_extreme, tome_entrap, sp_potion_high]
#==========================================================
#----------------------------------------------------------

#----------------------------------------------------------
#Map 2=====================================================
soldiers_supply_chest = container("good", 2, "Soldiers Supply Chest")
soldiers_supply_chest.inventory =[h_potion_low, h_potion_mid, ferocity_I, sp_potion_mid]
military_strongbox = container("great", 2, "Military Strongbox")
military_strongbox.inventory =[h_potion_high, sp_potion_mid, featherweight_II, ferocity_I]
commanders_cache = container("impeccable", 2, "Commanders cache")
commanders_cache.inventory =[health_upgrade_I, ferocity_II, angelic_blessing_I, h_potion_high, st_potion_high, featherweight_III]
ardins_war_treasury = container("godly", 2, "Ardins war treasury")
ardins_war_treasury.inventory =[health_upgrade_II, angelic_blessing_III, angelic_blessing_II, h_potion_high, st_potion_extreme, tome_cursed_blood]
#==========================================================
#----------------------------------------------------------

#----------------------------------------------------------
#Map 3=====================================================
forgotten_coffers = container("good", 3, "Forgotten Coffers")
forgotten_coffers.inventory =[angelic_blessing_II, h_potion_high]
crypt_chest = container("great", 3, "Crypt Chest")
crypt_chest.inventory =[sp_potion_high, st_potion_extreme, ferocity_IV]
necromancers_reliquary = container("impeccable", 3, "Necromancers reliquary")
necromancers_reliquary.inventory =[health_upgrade_II, tome_taint, tome_entrap, angelic_blessing_IV, sp_potion_high]
isadoras_forbidden_vault = container("godly", 3, "Isadora's forbidden vault")
isadoras_forbidden_vault.inventory =[health_upgrade_II, tome_entrap, angelic_blessing_V, ferocity_V, h_potion_high, st_potion_extreme, sp_potion_high, health_upgrade_I]
#==========================================================
#----------------------------------------------------------

#==========================================================
#----------------------------------------------------------

