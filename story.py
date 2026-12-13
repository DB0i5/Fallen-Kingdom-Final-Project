import models
map1 = {
    "name": "Battle worn homelands",

    "locations": [
        "Ruins of Valendore",
        "Raina's Keep",
        "The Hoardlands",
        "Damrog's Domain"
    ],

    "containers": [
        models.worn_supply_chest,
        models.goblin_chest,
        models.chieftains_treasure,
        models.damrogs_royal_hoard
    ],

    "enemies": [
        models.goblin_peasant,
        models.goblin_runt,
        models.goblin_soldier,
        models.goblin_king
    ]
}

map2 = {
    "name": "Royal battlegrounds",

    "locations": [
        "The Bloodstained Fields",
        "The Fallen Vanguard",
        "The Royal Siegegrounds",
        "Ardin's Last Stand"
    ],

    "containers": [
        models.soldiers_supply_chest,
        models.military_strongbox,
        models.commanders_cache,
        models.ardins_war_treasury
    ],

    "enemies": [
        models.army_soldier,
        models.army_archer,
        models.army_high_rank,
        models.army_leader
    ]
}

map3 = {
    "name": "Royal Graveyards",

    "locations": [
        "The Forsaken Burial Grounds",
        "The Crypts of the Fallen",
        "The Necromancers Hollow",
        "Isadora's Eternal Tomb"
    ],

    "containers": [
        models.forgotten_coffers,
        models.crypt_chest,
        models.necromancers_reliquary,
        models.isadoras_forbidden_vault
    ],

    "enemies": [
        models.undead_soldier,
        models.skelatal_troop,
        models.undead_mage,
        models.mother_of_the_graves
    ]
}

boss_map = {
    "name": "Malichondrin's Cursed Dominion",
    "location": "Throne of the Undeserving",
    "enemy": models.King_of_the_corrupted
}

map1_keys = [
    "M_1_Valendore_p",
    "M_1_Rainas_Keep_p",
    "M_1_Hoardlands_p",
    "M_1_Damrogs_Domain_p"
]

map2_keys = [
    "M_2_Bloodstained_Fields_p",
    "M_2_Fallen_Encampment_p",
    "M_2_Royal_Siegegrounds_p",
    "M_2_Ardins_Last_Stand_p"
]

map3_keys = [
    "M_3_Forsaken_Burialgrounds_p",
    "M_3_Crypts_of_the_Fallen_p",
    "M_3_Tomb_of_the_Necromancer_p",
    "M_3_Isadoras_Sanctuary_p"
]

Story = {
    "prologue": [ "You awaken in your tent along the borders of your former kingdom. "
        "The morning air is cold, and the faint glow of sunrise begins "
        "to illuminate the distant mountains.",

        "Years have passed since your kingdom was stolen by a king "
        "undeserving of his throne. Once a land of prosperity, "
        "your homeland has fallen into despair under his rule.",

        "Forced into exile, you spent years training in distant lands, "
        "preparing for the day you would return and reclaim what was "
        "rightfully yours.",

        "That day has finally come. You gather your belongings, "
        "step outside your tent, and gaze toward the kingdom "
        "you once called home.",

        "Your journey to reclaim the Fallen Kingdom begins."],

        # MAP 1 - VALENDORE

    "M_1_Valendore_p": [
        "After years of exile, you finally return to Valendore, the town "
        "you once called home. Its familiar streets are now overgrown with "
        "weeds, and the buildings that once stood proudly have begun to "
        "crumble beneath years of neglect.",

        "You make your way through the deserted streets, remembering the "
        "days when merchants filled the marketplace and children played "
        "outside their homes. Now, only the sound of the wind accompanies "
        "you through the abandoned town.",

        "Eventually, you arrive at your childhood home. The windows are "
        "shattered, the door hangs loosely from its hinges, and the garden "
        "you once tended has been swallowed by wild vegetation.",

        "As you approach the entrance, a goblin peasant emerges from "
        "behind the ruined house. Its eyes immediately fall upon your "
        "belongings. Gripping a crude weapon, the creature demands that "
        "you surrender everything you carry."
    ],

    "M_1_Valendore_a_kill": [
        "The goblin peasant collapses to the ground, defeated. You search "
        "through its belongings before turning your attention back to "
        "the ruins of your childhood home.",

        "There is little left worth recovering. With a final glance at "
        "the place where your life began, you leave the house behind "
        "and continue toward Rainas Keep."
    ],

    "M_1_Valendore_a_spare": [
        "The wounded goblin peasant lowers its weapon, trembling as it "
        "realizes you have chosen to spare its life. After surrendering "
        "its belongings, the creature quickly retreats into the ruins.",

        "You return your attention to your childhood home. Although "
        "little remains of the life you once knew, the memories endure. "
        "You turn away and begin your journey toward Rainas Keep."
    ],


    # MAP 1 - RAINAS KEEP

    "M_1_Rainas_Keep_p": [
        "Not far from Valendore stands Rainas Keep, an old tavern that "
        "once welcomed travelers, miners, and townsfolk alike. Despite "
        "its name, the building was never a fortress, but rather a "
        "place where weary workers could find a warm meal and a drink.",

        "You remember the countless evenings spent here after long "
        "shifts working in the nearby mines. The tavern was always "
        "filled with laughter, conversation, and the familiar sound "
        "of mugs striking wooden tables.",

        "Now, its doors are broken, its furniture overturned, and "
        "the once lively establishment sits in silence. You step "
        "inside, hoping to find something that has survived the years.",

        "A sudden crash echoes from behind the counter. A goblin runt "
        "scrambles into view, clutching a collection of stolen goods. "
        "Upon noticing you, the creature drops its possessions and "
        "raises its weapon, preparing to attack."
    ],

    "M_1_Rainas_Keep_a_kill": [
        "The goblin runt falls among the broken furniture of the tavern. "
        "You inspect the belongings it had gathered before making your "
        "way toward the exit.",

        "Outside, you notice a trail of scattered crates and stolen "
        "supplies leading away from Valendore. You recognize the "
        "direction immediately. The trail leads toward the old "
        "fairgrounds, a place now known as the Hoardlands."
    ],

    "M_1_Rainas_Keep_a_spare": [
        "The goblin runt stumbles backward, expecting another strike. "
        "Instead, you lower your weapon. The creature hastily offers "
        "up its stolen belongings before fleeing through a broken window.",

        "As you leave Rainas Keep, you discover a trail of scattered "
        "crates and supplies leading toward the old fairgrounds. "
        "You follow the trail toward what is now called the Hoardlands."
    ],

    # MAP 1 - THE HOARDLANDS

    "M_1_Hoardlands_p": [
        "The Hoardlands were once the fairgrounds of Valendore, a "
        "sprawling open field where traveling merchants established "
        "temporary markets and festivals brought people together "
        "from across the kingdom.",

        "You remember the colorful tents, crowded market stalls, "
        "and merchants calling out to passing customers. People "
        "traveled for miles to trade goods, share stories, and "
        "celebrate the changing seasons.",

        "Those days are long gone. The fairgrounds have been transformed "
        "into a massive goblin storage camp. Stolen furniture, barrels, "
        "weapons, and supplies are piled carelessly throughout the area. "
        "What was once a place of celebration has become a monument "
        "to everything the goblins have taken.",

        "As you move between the towering piles of stolen goods, "
        "a heavily armed goblin soldier steps into your path. "
        "Unlike the creatures you encountered earlier, this goblin "
        "wears proper armor and carries a well-maintained weapon.",

        "The soldier orders you to leave the Hoardlands immediately. "
        "Before you can respond, it draws its weapon and advances."
    ],

    "M_1_Hoardlands_a_kill": [
        "The goblin soldier falls, leaving the path through the "
        "Hoardlands unguarded. You examine the supplies surrounding "
        "you, recognizing possessions that once belonged to the "
        "people of Valendore.",

        "Beyond the storage camp, a crude wooden fortress rises "
        "above the surrounding fields. Smoke drifts from its towers, "
        "and goblin banners hang from the walls.",

        "You recognize the land beneath the fortress. It was once "
        "a peaceful stretch of farmland outside Valendore. "
        "Now, it belongs to Damrog, the self-proclaimed Goblin King."
    ],

    "M_1_Hoardlands_a_spare": [
        "The goblin soldier drops its weapon and kneels before you, "
        "accepting defeat. Surprised by your mercy, it offers you "
        "supplies from the Hoardlands before retreating from the path.",

        "With the soldier no longer standing in your way, you "
        "continue through the stolen goods toward a crude fortress "
        "visible in the distance.",

        "The fortress stands upon land that was once peaceful "
        "farmland outside Valendore. Its fields have been destroyed, "
        "its fences torn apart, and its buildings replaced by "
        "wooden walls and watchtowers.",

        "This is Damrog's Domain, the territory of the Goblin King."
    ],


    # MAP 1 - DAMROG'S DOMAIN

    "M_1_Damrogs_Domain_p": [
        "You arrive at Damrog's Domain, a crude fortress constructed "
        "upon the remains of an old farming settlement. What was "
        "once fertile land has been reduced to trampled earth, "
        "burned fields, and makeshift defensive structures.",

        "Damrog, the Goblin King, has claimed this territory as "
        "his personal kingdom. His followers have transformed "
        "the abandoned farmland into a fortified encampment, "
        "complete with watchtowers, wooden barricades, and a "
        "large central hall serving as his throne room.",

        "You approach the fortress gates, where the remains of "
        "stolen wagons and farming equipment have been used "
        "to reinforce the walls.",

        "Inside the central hall, Damrog sits upon a throne "
        "assembled from scavenged wood and stolen decorations. "
        "He watches you enter, his expression shifting from "
        "amusement to irritation.",

        "The Goblin King rises from his throne and draws his "
        "weapon. He has no intention of surrendering his domain "
        "without a fight."
    ],

    "M_1_Damrogs_Domain_a_kill": [
        "Damrog falls before his stolen throne. With their king "
        "defeated, the goblins of Valendore have lost the leader "
        "who commanded their occupation of the surrounding lands.",

        "You stand within the ruined hall, surrounded by the "
        "treasures Damrog accumulated during his reign. "
        "The Goblin King's rule has come to an end.",

        "For the first time in years, Valendore has a chance "
        "to recover. But reclaiming your hometown is only "
        "the beginning. The king who stole your kingdom "
        "still sits upon the throne."
    ],

    "M_1_Damrogs_Domain_a_spare": [
        "Damrog falls to his knees, defeated. He looks up at "
        "you, expecting the final blow. Instead, you offer "
        "him the same mercy you have shown his followers.",

        "The Goblin King is stunned. Having ruled through "
        "fear and violence, he struggles to understand why "
        "someone capable of defeating him would allow "
        "him to live.",

        "Damrog lowers his head and acknowledges his defeat. "
        "He agrees to withdraw his forces from Valendore "
        "and offers his support in your campaign to reclaim "
        "the kingdom.",

        "With Valendore freed and an unlikely ally gained, "
        "you prepare to continue your journey. The king "
        "who stole your kingdom remains in power, "
        "and your greatest battles are still ahead."
    ],

    # MAP 2 - THE BLOODSTAINED FIELDS

    "M_2_Bloodstained_Fields_p": [
        "Leaving the borders of Valendore behind, you enter the vast "
        "farmlands that once served as the heart of the kingdom's "
        "food production. Fields of golden wheat once stretched "
        "across the countryside, supplying towns and villages "
        "throughout the land.",

        "Now, the fields lie barren and desolate. The earth is "
        "scarred by years of warfare, and the remains of abandoned "
        "wagons, shattered weapons, and fallen soldiers litter "
        "the landscape. The soil itself bears the stains of "
        "countless battles fought upon it.",

        "When Malichondrin seized the throne, not all soldiers "
        "accepted his claim to power. Those who remained loyal "
        "to the kingdom stood against him, refusing to surrender "
        "their homeland to a ruler they believed unworthy.",

        "But Malichondrin's supporters were greater in number "
        "and merciless in battle. His armies overwhelmed the "
        "resistance, leaving thousands of fallen soldiers "
        "scattered across the fields. What was once the source "
        "of the kingdom's prosperity became a graveyard for "
        "those who dared oppose its new king.",

        "As you make your way through the ruined farmland, "
        "a soldier wearing Malichondrin's royal insignia "
        "spots you approaching. He steps into your path "
        "and orders you to turn back immediately.",

        "You refuse to retreat. The soldier draws his weapon, "
        "declaring that no unauthorized traveler shall pass "
        "through territory controlled by the king."
    ],

    "M_2_Bloodstained_Fields_a_kill": [
        "The royal soldier falls upon the same bloodstained "
        "earth where so many of his enemies met their end. "
        "With the path cleared, you continue deeper into "
        "the abandoned farmland.",

        "In the distance, you notice the remains of an old "
        "military encampment. Weathered tents and damaged "
        "barricades stand among the fields, marking what "
        "was once a desperate attempt to halt Malichondrin's "
        "advancing forces.",

        "You approach the encampment, hoping to discover "
        "what remains of the soldiers who once defended "
        "the kingdom."
    ],

    "M_2_Bloodstained_Fields_a_spare": [
        "The royal soldier drops his weapon, realizing "
        "that he can no longer defeat you. Rather than "
        "deliver the final blow, you allow him to live.",

        "Confused by your mercy, the soldier reluctantly "
        "steps aside and allows you to continue. You "
        "leave him behind and advance deeper into "
        "the abandoned farmland.",

        "Ahead, the remains of a military encampment "
        "come into view. Its weathered tents and broken "
        "defenses stand as a reminder of the resistance "
        "that once fought to protect Valendore."
    ],


    # MAP 2 - FALLEN ENCAMPMENT

    "M_2_Fallen_Encampment_p": [
        "You arrive at the remains of a military encampment "
        "established during the early days of Malichondrin's "
        "rise to power. Originally intended as a temporary "
        "defensive position, the camp was constructed by "
        "soldiers determined to prevent the royal army "
        "from advancing toward Valendore.",

        "As the conflict continued, the encampment became "
        "a permanent military position. Soldiers used it "
        "to gather supplies, treat the wounded, and prepare "
        "their next advances against Malichondrin's forces.",

        "For a time, the resistance managed to push forward, "
        "forcing the royal army to surrender portions of "
        "the surrounding countryside. But their victories "
        "were short-lived.",

        "Malichondrin's forces eventually launched a "
        "devastating counterattack. The resistance was "
        "driven back into the fields, overwhelmed by "
        "the king's superior numbers and weaponry. "
        "The encampment fell, and its surviving defenders "
        "were either captured or forced to retreat.",

        "Now, the camp serves as a military checkpoint "
        "for the very army it was built to resist. "
        "As you pass between the damaged tents, "
        "a royal archer stationed upon a wooden "
        "watchtower notices your presence.",

        "The archer calls for you to stop immediately "
        "and surrender your weapon. He declares that "
        "you are trespassing upon royal military "
        "territory and will be taken prisoner.",

        "You refuse his demands. The archer draws "
        "an arrow from his quiver, takes aim, "
        "and prepares to fire."
    ],

    "M_2_Fallen_Encampment_a_kill": [
        "The royal archer collapses, his weapon falling "
        "beside him. With the checkpoint no longer "
        "guarded, you search the abandoned encampment "
        "before preparing to continue.",

        "Beyond the camp, the distant sounds of "
        "clashing steel and military commands "
        "echo across the countryside.",

        "You follow the sounds toward a heavily "
        "fortified training ground where "
        "Malichondrin's soldiers prepare "
        "for war."
    ],

    "M_2_Fallen_Encampment_a_spare": [
        "The archer struggles to remain standing, "
        "his weapon no longer steady in his hands. "
        "You offer him the chance to surrender, "
        "and he reluctantly accepts.",

        "He lowers his bow and allows you to pass. "
        "As you leave the encampment, you hear "
        "the distant sounds of soldiers training "
        "and officers shouting commands.",

        "Following the noise, you make your way "
        "toward the Royal Siegegrounds, where "
        "Malichondrin's army prepares its "
        "soldiers and weapons for battle."
    ],


    # MAP 2 - ROYAL SIEGEGROUNDS

    "M_2_Royal_Siegegrounds_p": [
        "You arrive at the Royal Siegegrounds, a sprawling "
        "military installation dedicated to training "
        "Malichondrin's soldiers and preparing his "
        "armies for large-scale warfare.",

        "Rows of armored soldiers practice formations "
        "across the training fields, while others "
        "spar beneath the watchful eyes of their "
        "commanding officers. The air is filled "
        "with shouted orders and the relentless "
        "clashing of weapons.",

        "Beyond the training grounds stand enormous "
        "siege machines. Catapults, battering rams, "
        "and towering wooden structures are assembled "
        "and maintained by teams of royal engineers. "
        "These weapons were built to crush the defenses "
        "of any settlement that dared resist "
        "Malichondrin's authority.",

        "As you move through the installation, "
        "a high-ranking royal officer notices "
        "your presence. His attention immediately "
        "falls upon your unfamiliar appearance "
        "and the weapon you carry.",

        "Recognizing you as an intruder, the officer "
        "draws his weapon without hesitation. "
        "He orders the nearby soldiers to stand "
        "back, declaring that he will personally "
        "deal with the trespasser."
    ],

    "M_2_Royal_Siegegrounds_a_kill": [
        "The royal officer falls, defeated in the "
        "very grounds where he trained soldiers "
        "to serve Malichondrin.",

        "You leave the training fields behind "
        "and follow the main military road "
        "toward the castle. The surrounding "
        "defenses grow increasingly imposing "
        "as you approach the final outpost.",

        "Ahead stands a heavily fortified "
        "military position known throughout "
        "the kingdom as Ardin's Last Stand, "
        "the final line of defense before "
        "the royal castle grounds."
    ],

    "M_2_Royal_Siegegrounds_a_spare": [
        "The royal officer drops to one knee, "
        "unable to continue fighting. "
        "Despite his earlier confidence, "
        "he now finds himself completely "
        "at your mercy.",

        "You allow him to live. The officer "
        "reluctantly acknowledges his defeat "
        "and withdraws, leaving the road "
        "toward the castle open.",

        "You continue along the military road "
        "until a heavily fortified outpost "
        "comes into view. Known as Ardin's "
        "Last Stand, it serves as the final "
        "defensive position before the "
        "entrance to the royal castle grounds."
    ],


    # MAP 2 - ARDIN'S LAST STAND

    "M_2_Ardins_Last_Stand_p": [
        "You approach Ardin's Last Stand, the final "
        "military outpost separating the kingdom's "
        "outer territories from the royal castle "
        "grounds. Its towering barricades and "
        "reinforced defenses have been constructed "
        "to prevent enemy forces from reaching "
        "the castle gates.",

        "The outpost is commanded by Ardin the Great, "
        "one of Malichondrin's most trusted military "
        "leaders. Known for his strength and "
        "confidence in battle, Ardin has earned "
        "a fearsome reputation among those "
        "who oppose the king.",

        "As you enter the outpost, Ardin emerges "
        "from the central command building. "
        "He studies you for a moment before "
        "bursting into laughter.",

        "He mocks your appearance and questions "
        "how a lone traveler could possibly "
        "believe themselves capable of defeating "
        "the royal army, let alone challenging "
        "the king himself.",

        "Ardin declares that he almost pities you "
        "for having come so far, only to meet "
        "your end at his hands. He boasts that "
        "countless warriors have challenged "
        "his strength, and none have succeeded.",

        "With a final laugh, Ardin draws his "
        "weapon and advances, eager to prove "
        "that your journey ends here."
    ],

    "M_2_Ardins_Last_Stand_a_kill": [
        "Ardin the Great falls to the ground, "
        "his arrogance silenced by defeat. "
        "The commander who believed himself "
        "unbeatable has met his end.",

        "With Ardin defeated, the final military "
        "outpost stands without its commander. "
        "You pass through its defenses and "
        "approach the enormous gates leading "
        "into the royal castle grounds.",

        "Nearby, you discover the mechanisms "
        "responsible for controlling the gates. "
        "You operate the machinery, and the "
        "massive entrance slowly begins to rise.",

        "Beyond the gates lies the heart of "
        "Malichondrin's kingdom. You step "
        "through the entrance, knowing "
        "that the final stage of your "
        "journey has begun."
    ],

    "M_2_Ardins_Last_Stand_a_spare": [
        "Ardin falls to his knees, his weapon "
        "slipping from his grasp. For the "
        "first time, the great commander "
        "finds himself defeated by an "
        "opponent he had dismissed "
        "as insignificant.",

        "He braces himself for the final "
        "strike, but you refuse to deliver "
        "it. Your decision leaves Ardin "
        "speechless. He had expected "
        "humiliation or death, not mercy.",

        "Ardin acknowledges your strength "
        "and agrees to withdraw his forces "
        "from the outpost. Having witnessed "
        "your determination firsthand, "
        "he offers his support in your "
        "campaign against Malichondrin.",

        "With Ardin no longer standing "
        "in your way, you approach the "
        "castle's enormous outer gates. "
        "You locate the nearby control "
        "mechanisms and activate them, "
        "slowly raising the massive entrance.",

        "You step through the gates "
        "and enter the royal castle "
        "grounds. Malichondrin's throne "
        "is now closer than ever."
    ],


    # MAP 3 - THE FORSAKEN BURIALGROUNDS

    "M_3_Forsaken_Burialgrounds_p": [
        "Beyond the towering castle gates, you enter what was once "
        "one of the kingdom's most magnificent royal gardens. "
        "Its winding pathways, colorful flowers, and carefully "
        "maintained fountains once welcomed visitors from "
        "throughout the kingdom.",

        "Families gathered beneath the shade of ancient trees, "
        "travelers admired the garden's beauty, and townsfolk "
        "walked freely among its countless flowers. "
        "For generations, the gardens stood as a symbol "
        "of the kingdom's peace and prosperity.",

        "But the gardens you remember no longer exist. "
        "The flowers have withered, the fountains have run dry, "
        "and the once beautiful pathways are now lined with "
        "weathered gravestones and freshly disturbed earth.",

        "Where visitors once wandered, the reanimated corpses "
        "of fallen soldiers now roam without purpose. "
        "Those who perished opposing Malichondrin have been "
        "denied even the peace of death, their remains "
        "forced to serve the very king responsible "
        "for their destruction.",

        "As you advance deeper into the Forsaken Burialgrounds, "
        "the soil beside a nearby grave begins to shift. "
        "A decaying hand suddenly bursts through the earth, "
        "its fingers clawing desperately at the ground.",

        "Slowly, the reanimated corpse of a royal soldier "
        "pulls itself from its grave. Its rusted armor "
        "still bears Malichondrin's royal insignia, "
        "and its lifeless eyes fix upon you.",

        "Even in death, the soldier remains bound to "
        "its duty. It retrieves its decaying weapon "
        "and advances, determined to defend its king "
        "one final time."
    ],

    "M_3_Forsaken_Burialgrounds_a_kill": [
        "The reanimated soldier collapses, its decaying "
        "body finally falling still. Whatever unnatural "
        "force compelled it to rise has been broken.",

        "You continue along the ruined garden pathways, "
        "passing rows of graves belonging to soldiers "
        "who fought and died during Malichondrin's conquest.",

        "Ahead, the gravestones become older and more elaborate. "
        "A weathered stone archway marks the entrance "
        "to a section of the burialgrounds known "
        "as the Crypts of the Fallen."
    ],

    "M_3_Forsaken_Burialgrounds_a_spare": [
        "The reanimated soldier staggers beneath your attacks, "
        "its damaged body barely capable of remaining upright. "
        "Rather than destroy it, you lower your weapon.",

        "For a brief moment, the creature stands motionless. "
        "Then, as though released from some unseen command, "
        "it turns away and slowly wanders among the graves.",

        "You continue through the burialgrounds, eventually "
        "reaching an old stone archway. Beyond it lie "
        "the Crypts of the Fallen, where countless "
        "soldiers were laid to rest."
    ],


    # MAP 3 - CRYPTS OF THE FALLEN

    "M_3_Crypts_of_the_Fallen_p": [
        "You enter the Crypts of the Fallen, an ancient "
        "burial site dedicated to the warriors who "
        "once defended the kingdom. Stone monuments "
        "and elaborate tombs line the narrow pathways, "
        "each honoring soldiers whose sacrifices "
        "were never meant to be forgotten.",

        "Many of the graves bear the insignia of "
        "the kingdom's former military. These were "
        "the soldiers who refused to recognize "
        "Malichondrin as their rightful king, "
        "choosing instead to defend the throne "
        "from his armies.",

        "Now, their resting place has been desecrated. "
        "Broken gravestones litter the ground, "
        "and the remains of fallen warriors lie "
        "scattered among the ruined monuments.",

        "As you pass a collapsed burial chamber, "
        "you notice a skeleton resting against "
        "a weathered stone wall. Its armor is "
        "damaged but unmistakable, bearing the "
        "crest of the army that once opposed "
        "Malichondrin's forces.",

        "Suddenly, the skeleton begins to move. "
        "Its bones scrape against the stone as "
        "it slowly rises, retrieving a rusted "
        "weapon from the ground beside it.",

        "There is something deeply unnatural "
        "about its movements. This soldier "
        "once gave its life fighting against "
        "Malichondrin, yet some dark power "
        "now forces its remains to defend him.",

        "The skeletal warrior raises its weapon "
        "and advances toward you, compelled "
        "to fight against everything it "
        "once stood for."
    ],

    "M_3_Crypts_of_the_Fallen_a_kill": [
        "The skeletal warrior collapses into a "
        "scattered pile of bones. Its rusted "
        "armor strikes the stone floor, "
        "and the unnatural movements cease.",

        "You look down upon the remains of "
        "a soldier who once fought for "
        "the kingdom's freedom. At last, "
        "the warrior has been released "
        "from its unwilling service.",

        "Continuing through the crypts, "
        "you notice an unusually large "
        "tomb standing apart from the "
        "surrounding graves.",

        "Its elaborate construction and "
        "towering stone walls suggest "
        "that whoever rests within "
        "was once a figure of "
        "considerable importance."
    ],

    "M_3_Crypts_of_the_Fallen_a_spare": [
        "The skeletal warrior struggles "
        "to maintain its unnatural form. "
        "You lower your weapon, unwilling "
        "to destroy the remains of "
        "someone who once defended "
        "your kingdom.",

        "The creature pauses, its empty "
        "gaze fixed upon you. For a "
        "moment, the force controlling "
        "it seems to weaken.",

        "The skeleton slowly lowers "
        "its weapon and retreats "
        "toward the ruined burial "
        "chamber, leaving your "
        "path unobstructed.",

        "You continue through the "
        "crypts until an enormous "
        "stone tomb comes into view. "
        "Its elaborate design sets "
        "it apart from the surrounding "
        "graves."
    ],


    # MAP 3 - TOMB OF THE NECROMANCER

    "M_3_Tomb_of_the_Necromancer_p": [
        "Deep within the burialgrounds, "
        "you approach an enormous tomb "
        "constructed from dark stone. "
        "Its walls rise high above "
        "the surrounding graves, "
        "and its length stretches "
        "far beyond that of an "
        "ordinary burial chamber.",

        "The tomb is decorated with "
        "ancient carvings, many of "
        "which have been worn away "
        "by years of neglect. "
        "A large stone plate "
        "rests upon its entrance, "
        "concealed beneath a "
        "thick layer of dirt.",

        "Curious, you approach the "
        "stone plate and run your "
        "hand across its surface, "
        "brushing away the dirt "
        "that has accumulated "
        "over the years.",

        "Before you can examine "
        "the inscription beneath, "
        "a deep rumbling echoes "
        "from within the tomb.",

        "The enormous stone lid "
        "begins to slide open, "
        "grinding against the "
        "walls of the burial "
        "chamber. A cold, "
        "unnatural mist spills "
        "from the darkness inside.",

        "From within emerges an "
        "undead necromancer, "
        "its ancient robes "
        "hanging loosely from "
        "its decaying body.",

        "In its hands rests "
        "a terrifying scythe "
        "fashioned from twisted "
        "wood, its curved blade "
        "glowing with an "
        "unnatural light.",

        "The necromancer raises "
        "its weapon, and the "
        "air around you grows "
        "cold. Without a word, "
        "the creature prepares "
        "to defend its tomb."
    ],

    "M_3_Tomb_of_the_Necromancer_a_kill": [
        "The necromancer collapses "
        "beside its ancient tomb. "
        "The unnatural glow of "
        "its scythe begins "
        "to fade, and the "
        "surrounding air "
        "slowly warms.",

        "With the creature "
        "defeated, you leave "
        "the enormous burial "
        "chamber behind and "
        "continue along the "
        "graveyard path.",

        "As you advance, "
        "you notice a small, "
        "isolated stone building "
        "standing near the "
        "far edge of the "
        "burialgrounds.",

        "An unsettling silence "
        "hangs over the area "
        "as you approach."
    ],

    "M_3_Tomb_of_the_Necromancer_a_spare": [
        "The necromancer staggers "
        "back toward its tomb, "
        "its weapon trembling "
        "in its decaying hands.",

        "You refuse to deliver "
        "the final strike. "
        "The creature watches "
        "you silently before "
        "slowly lowering "
        "its glowing scythe.",

        "It retreats into "
        "the darkness of "
        "its burial chamber, "
        "allowing you to "
        "continue unharmed.",

        "You leave the tomb "
        "behind and follow "
        "the graveyard path "
        "toward a small stone "
        "building standing "
        "alone near the "
        "edge of the grounds."
    ],


    # MAP 3 - ISADORA'S SANCTUARY

    "M_3_Isadoras_Sanctuary_p": [
        "As you approach the small "
        "stone building, an "
        "unnatural silence "
        "settles across the "
        "burialgrounds. "
        "Even the wandering "
        "dead seem to have "
        "disappeared from "
        "the surrounding paths.",

        "Without warning, "
        "the building's heavy "
        "doors fly open, "
        "slamming against "
        "the outer walls.",

        "Beyond the entrance, "
        "a narrow stone staircase "
        "descends into complete "
        "darkness. A low, "
        "distorted groan "
        "echoes from below, "
        "followed by a "
        "piercing, high-pitched "
        "screech that carries "
        "throughout the graveyard.",

        "Something begins "
        "ascending the stairs.",

        "A towering, hunched "
        "figure emerges from "
        "the darkness. "
        "Standing nearly "
        "seven feet tall, "
        "the figure resembles "
        "an elderly woman, "
        "her body unnaturally "
        "dense and heavy "
        "beneath layers "
        "of weathered clothing.",

        "Her back is severely "
        "hunched, and she "
        "supports herself "
        "with a long wooden "
        "staff. Despite "
        "her apparent age, "
        "her movements carry "
        "an unsettling "
        "strength.",

        "She approaches you "
        "slowly, the end "
        "of her staff "
        "striking the stone "
        "with each step.",

        "Suddenly, she slams "
        "the staff into "
        "the ground. "
        "A brilliant beam "
        "of energy erupts "
        "from the orb "
        "mounted at its tip, "
        "shooting high "
        "into the sky.",

        "For a moment, "
        "the beam hangs "
        "above the "
        "burialgrounds "
        "before descending "
        "upon the woman "
        "in a violent "
        "surge of power.",

        "The energy washes "
        "over her body, "
        "empowering her "
        "with unnatural "
        "strength. "
        "The orb atop "
        "her staff glows "
        "brightly as "
        "she turns "
        "toward you.",

        "She announces "
        "herself as Isadora, "
        "the Mother of "
        "the Graves, "
        "and declares "
        "that you have "
        "made a terrible "
        "mistake by "
        "entering her domain.",

        "With a final "
        "deafening screech, "
        "Isadora raises "
        "her staff "
        "and prepares "
        "to attack."
    ],

    "M_3_Isadoras_Sanctuary_a_kill": [
        "Isadora releases "
        "one final, "
        "terrible scream "
        "before collapsing "
        "onto the stone "
        "pathway.",

        "The glowing orb "
        "atop her staff "
        "flickers and "
        "slowly fades. "
        "Across the "
        "burialgrounds, "
        "the unnatural "
        "energy that "
        "animated the "
        "dead begins "
        "to weaken.",

        "The wandering "
        "corpses fall "
        "motionless, "
        "and the graves "
        "grow silent.",

        "For the first "
        "time in years, "
        "the fallen "
        "soldiers of "
        "the kingdom "
        "are finally "
        "allowed to rest.",

        "With the "
        "Mother of "
        "the Graves "
        "defeated, "
        "you continue "
        "toward the "
        "castle itself."
    ],

    "M_3_Isadoras_Sanctuary_a_spare": [
        "Isadora staggers "
        "backward, "
        "her staff "
        "barely supporting "
        "her enormous frame. "
        "The energy "
        "surrounding her "
        "begins to fade "
        "as she realizes "
        "that she has "
        "been defeated.",

        "She watches "
        "you approach, "
        "expecting you "
        "to deliver "
        "the final blow. "
        "Instead, "
        "you lower "
        "your weapon.",

        "For a long "
        "moment, "
        "Isadora "
        "remains silent. "
        "Then she "
        "releases a "
        "low, raspy "
        "laugh, "
        "seemingly "
        "amused by "
        "your unexpected "
        "mercy.",

        "The Mother "
        "of the Graves "
        "acknowledges "
        "your victory "
        "and agrees "
        "to withdraw "
        "her undead "
        "forces from "
        "the castle "
        "grounds.",

        "As a token "
        "of her surrender, "
        "Isadora offers "
        "her assistance "
        "in your campaign "
        "against "
        "Malichondrin.",

        "With another "
        "strike of "
        "her staff, "
        "the reanimated "
        "soldiers "
        "throughout "
        "the graveyard "
        "fall still, "
        "released "
        "from her "
        "command.",

        "You leave "
        "the burialgrounds "
        "behind and "
        "continue "
        "toward the "
        "royal castle, "
        "now accompanied "
        "by the promise "
        "of an unlikely "
        "ally."
    ],


    # FINAL BOSS - MALICHONDRIN
    # WITH SUPPORT

    "boss_p_support": [
        "Having passed through the Forsaken Burialgrounds, "
        "you finally stand before the royal castle. "
        "Its towering stone walls and magnificent architecture "
        "remain much as you remember them, though the banners "
        "of Malichondrin now hang where the kingdom's "
        "original colors once flew.",

        "You enter through the enormous castle doors, "
        "stepping into a grand entrance hall illuminated "
        "by towering windows and elaborate chandeliers. "
        "Before you stretches a magnificent staircase "
        "leading toward the upper floors.",

        "You begin ascending the grand staircase, "
        "your footsteps echoing through the halls. "
        "Every step brings back memories of the "
        "kingdom you once knew, and of everything "
        "that was taken from you.",

        "At last, you reach the highest floor. "
        "A long corridor leads toward two enormous "
        "doors marking the entrance to the throne room.",

        "You push the doors open and step inside.",

        "The throne room is enormous. A magnificent "
        "domed ceiling towers high above you, "
        "supported by massive stone pillars. "
        "Sunlight filters through the windows "
        "near the ceiling, illuminating the "
        "vast chamber below.",

        "At the far end of the room sits Malichondrin, "
        "his throne positioned upon a raised platform. "
        "His back is turned toward you, as though "
        "your arrival is of little concern.",

        "For a moment, the chamber remains silent.",

        "Then Malichondrin slowly rises from his throne. "
        "He turns to face you, a mocking smile "
        "spreading across his face.",

        "'So, the rightful ruler has finally returned,' "
        "he says, his voice echoing throughout "
        "the enormous chamber.",

        "Malichondrin begins to laugh.",

        "'Tell me something. Why do you think creatures "
        "of such great power have followed my commands "
        "all these years? Do you truly believe "
        "they would abandon everything I have "
        "given them for someone like you?'",

        "You stand your ground, refusing to be "
        "intimidated by the king's words.",

        "Suddenly, the enormous doors behind you "
        "begin to open."
    ],


    # INDIVIDUAL ALLY ENTRANCES
    # DISPLAY ONLY IF THE BOSS WAS SPARED

    "boss_ally_damrog": [
        "Heavy footsteps echo through the chamber "
        "as Damrog, the Goblin King, enters "
        "the throne room.",

        "The powerful goblin approaches your side, "
        "his weapon resting firmly in his hands. "
        "The creature who once ruled Valendore "
        "through fear now stands ready to "
        "fight for its liberation.",

        "Damrog turns toward Malichondrin, "
        "his expression filled with determination."
    ],

    "boss_ally_ardin": [
        "The sound of armored footsteps "
        "echoes throughout the chamber "
        "as Ardin the Great enters "
        "the throne room.",

        "The once arrogant commander "
        "now stands beside the very "
        "warrior he had once believed "
        "himself capable of defeating.",

        "Ardin draws his weapon, "
        "turning to face the king "
        "he once served."
    ],

    "boss_ally_isidora": [
        "An unnatural chill sweeps "
        "through the chamber as "
        "Isadora, the Mother "
        "of the Graves, "
        "emerges from the doorway.",

        "Her towering, hunched "
        "figure moves slowly "
        "across the stone floor, "
        "supported by her "
        "ancient wooden staff.",

        "The orb at its tip "
        "begins to glow as "
        "Isadora takes her "
        "place beside you, "
        "preparing to turn "
        "her terrible power "
        "against Malichondrin."
    ],


    # FINAL CONFRONTATION
    # DISPLAY AFTER THE SPARED ALLIES ARRIVE

    "boss_p_support_final": [
        "Malichondrin looks upon "
        "the powerful beings "
        "now standing against him.",

        "The creatures and commanders "
        "who once served his ambitions "
        "have chosen to abandon "
        "his rule. Each was "
        "given the opportunity "
        "to live, and each "
        "has chosen to repay "
        "that mercy with loyalty.",

        "For the first time, "
        "Malichondrin appears "
        "uncertain.",

        "He steps down from "
        "his throne and "
        "draws his weapon.",

        "'Then you shall "
        "all fall together.'",

        "With your allies "
        "standing beside you, "
        "you prepare for "
        "the final battle "
        "to reclaim "
        "the Fallen Kingdom."
    ],


    # FINAL BOSS - WITHOUT SUPPORT

    "boss_p": [
        "Having passed through the Forsaken Burialgrounds, "
        "you finally arrive at the royal castle. "
        "Its towering stone walls rise above you, "
        "a reminder of the kingdom's former greatness.",

        "You enter through the enormous castle doors "
        "and find yourself standing in a magnificent "
        "entrance hall. Elaborate chandeliers hang "
        "above the polished stone floors, and a "
        "grand staircase stretches toward "
        "the upper levels.",

        "You begin ascending the staircase, "
        "your footsteps echoing through "
        "the otherwise silent castle.",

        "You have fought your way through "
        "Valendore, crossed the bloodstained "
        "battlefields, and overcome the "
        "horrors of the royal burialgrounds.",

        "Every enemy who stood between you "
        "and the throne has been defeated. "
        "Nothing remains between you "
        "and the king who stole your homeland.",

        "At the highest floor, you approach "
        "two enormous doors leading into "
        "the royal throne room.",

        "You push them open.",

        "A magnificent domed ceiling towers "
        "above the enormous chamber. "
        "Massive pillars support its walls, "
        "and sunlight streams through "
        "the windows far overhead.",

        "At the opposite end of the room, "
        "Malichondrin sits upon the throne "
        "that once belonged to your kingdom. "
        "His back is turned toward you.",

        "The king slowly rises, "
        "turning to face the warrior "
        "who has finally reached him.",

        "A mocking laugh escapes his lips.",

        "'So, you have finally arrived.'",

        "He studies you for a moment "
        "before continuing.",

        "'Tell me, did you truly believe "
        "that cutting down everyone "
        "who stood in your path "
        "would make you worthy "
        "of ruling this kingdom?'",

        "Malichondrin gestures toward "
        "the enormous, empty chamber.",

        "'Look around you. "
        "Where are your followers? "
        "Where are your armies? "
        "Who stands beside you now?'",

        "His laughter echoes "
        "throughout the throne room.",

        "You look around the chamber. "
        "There are no allies to answer "
        "his challenge. No armies "
        "waiting to support you.",

        "You have reached the throne "
        "through strength alone, "
        "and alone you must "
        "face its occupant.",

        "Malichondrin steps down "
        "from his throne "
        "and draws his weapon.",

        "'Come, then. "
        "Let us see whether "
        "your strength alone "
        "is enough to defeat me.'",

        "You prepare your weapon "
        "and face Malichondrin "
        "for the final battle."
    ],


    # ENDING - THE RESTORED KINGDOM
    # WITH SUPPORT

    "boss_a_support": [
        "Malichondrin falls to the floor "
        "of the throne room, defeated "
        "at last. His reign of tyranny "
        "has finally come to an end.",

        "For a moment, silence fills "
        "the enormous chamber.",

        "You look toward the throne "
        "that was stolen from your kingdom "
        "so many years ago. "
        "After years of exile, "
        "training, and hardship, "
        "you have finally reclaimed "
        "what was rightfully yours.",

        "You ascend the steps "
        "of the raised platform "
        "and take your place "
        "upon the throne.",

        "The allies who fought "
        "beside you stand "
        "before the throne, "
        "acknowledging your "
        "victory and the "
        "beginning of "
        "a new reign.",

        "But your greatest achievement "
        "is not simply the defeat "
        "of Malichondrin.",

        "Throughout your journey, "
        "you chose mercy when "
        "you could have chosen death. "
        "Those you spared "
        "now stand ready "
        "to help restore "
        "the kingdom.",

        "With the support of "
        "your newfound allies, "
        "the long process "
        "of rebuilding begins.",

        "Years pass.",

        "The ruined streets "
        "of Valendore are "
        "restored, and families "
        "return to the homes "
        "they were once "
        "forced to abandon.",

        "Rainas Keep once again "
        "welcomes weary travelers "
        "and workers returning "
        "from the mines. "
        "The laughter of "
        "its patrons fills "
        "the tavern halls.",

        "The Hoardlands are "
        "cleared of stolen goods, "
        "and the old fairgrounds "
        "once again host "
        "markets and celebrations.",

        "The Bloodstained Fields "
        "are cultivated once more. "
        "Golden wheat stretches "
        "across the countryside, "
        "providing food for "
        "the growing population.",

        "The royal gardens "
        "are freed from "
        "their terrible curse. "
        "Flowers bloom where "
        "gravestones once stood, "
        "and the fallen "
        "are finally "
        "allowed to rest.",

        "People return from "
        "distant lands, "
        "trade flourishes, "
        "and the kingdom "
        "slowly regains "
        "the prosperity "
        "it once knew.",

        "From your throne, "
        "you watch over "
        "a kingdom that "
        "has finally "
        "found peace.",

        "The Fallen Kingdom "
        "has risen again.",

        "ENDING UNLOCKED: "
        "THE RESTORED KINGDOM"
    ],


    # INDIVIDUAL ALLY ENDING ACKNOWLEDGMENTS
    # DISPLAY ONLY FOR SPARED BOSSES

    "boss_ending_damrog": [
        "Damrog, the Goblin King, "
        "pledges the strength "
        "of his followers "
        "to rebuilding "
        "the ruined settlements "
        "of Valendore.",

        "The goblins who once "
        "occupied the countryside "
        "now work alongside "
        "its returning citizens, "
        "helping restore "
        "the homes and markets "
        "they once destroyed."
    ],

    "boss_ending_ardin": [
        "Ardin the Great "
        "pledges his military "
        "experience and the "
        "loyalty of his "
        "remaining soldiers "
        "to protecting "
        "the restored kingdom.",

        "Under his command, "
        "the royal army "
        "is reorganized "
        "to defend "
        "the people "
        "rather than "
        "oppress them."
    ],

    "boss_ending_isidora": [
        "Isadora, the Mother "
        "of the Graves, "
        "releases the fallen "
        "soldiers from "
        "their unnatural "
        "servitude.",

        "With her dark "
        "powers no longer "
        "used to torment "
        "the dead, "
        "the burialgrounds "
        "are finally "
        "allowed to "
        "return to peace."
    ],


    # ENDING - RULER OF NOTHING
    # WITHOUT SUPPORT

    "boss_a": [
        "Malichondrin collapses "
        "upon the floor "
        "of the throne room. "
        "The king who stole "
        "your kingdom "
        "has finally "
        "been defeated.",

        "You stand over "
        "his fallen body, "
        "your journey "
        "at last complete.",

        "For years, "
        "you dreamed "
        "of this moment. "
        "You imagined "
        "returning to "
        "your homeland, "
        "defeating the "
        "usurper king, "
        "and reclaiming "
        "your rightful "
        "place upon "
        "the throne.",

        "And now, "
        "that moment "
        "has arrived.",

        "You slowly "
        "approach "
        "the throne "
        "and ascend "
        "the steps "
        "of its "
        "raised platform.",

        "You turn "
        "toward the "
        "enormous chamber "
        "before finally "
        "taking your seat.",

        "You are king.",

        "But the throne "
        "room is silent.",

        "There are "
        "no cheering "
        "crowds outside "
        "the castle walls. "
        "No loyal commanders "
        "waiting to "
        "serve you. "
        "No allies "
        "standing "
        "beside you.",

        "The kingdom "
        "is yours, "
        "but there "
        "is nobody "
        "left to "
        "help rebuild it.",

        "Years pass.",

        "The streets "
        "of Valendore "
        "remain abandoned. "
        "Its ruined homes "
        "continue to "
        "crumble beneath "
        "the weight "
        "of time.",

        "The once "
        "prosperous farmlands "
        "remain barren, "
        "their soil "
        "still scarred "
        "by the wars "
        "that destroyed "
        "the kingdom.",

        "The old "
        "fairgrounds "
        "stand empty, "
        "and the "
        "taverns that "
        "once welcomed "
        "travelers "
        "remain silent.",

        "The royal "
        "gardens are "
        "still haunted "
        "by the "
        "memory of "
        "the fallen, "
        "their beauty "
        "lost beneath "
        "years of "
        "decay.",

        "You have "
        "reclaimed "
        "the throne, "
        "but the "
        "kingdom you "
        "remember "
        "is gone.",

        "There are "
        "no armies "
        "to command, "
        "no flourishing "
        "towns to "
        "govern, "
        "and no "
        "prosperous "
        "lands to "
        "rule.",

        "You sit "
        "upon the "
        "throne "
        "you fought "
        "so desperately "
        "to reclaim.",

        "You have "
        "won your "
        "kingdom back.",

        "But at "
        "what cost?",

        "ENDING UNLOCKED: "
        "RULER OF NOTHING"
    ],

    "boss_a_dead": [
    "Your weapon slips from your grasp as you collapse before Malichondrin. The king looks upon you with contempt, watching as the last of your strength fades.",

    "After years of exile, preparation, and hardship, your attempt to reclaim the throne has ended in defeat.",

    "Malichondrin returns to his throne, and the kingdom remains under his rule. Whatever hope remained among its people fades into silence.",

    "The kingdom you fought so desperately to restore shall remain forever fallen.",

    "ENDING UNLOCKED: ",
    "The Fallen Heir"
],
}

class decisions:
    def __init__(self):
        self.spared_enemies = 0
        self.spared_bosses = []
    def spare(self, enemy):
        if enemy.boss:
            self.spared_bosses.append(enemy.name)
        else:
            self.spared_enemies += 1
    def choose(self, enemy):
        if enemy.boss:
            b_s_c = True
            while b_s_c == True:
                choice_boss = input(f"{enemy.name} can now be spared. Would you like to spare them?: ").strip().upper()
                if choice_boss == "Y" or choice_boss == "YES":
                    self.spare(enemy)
                    print(f"{enemy.name} has been shown the grace of your mercy.")
                    return "Spare"
                elif choice_boss == "N" or choice_boss == "NO":
                    print(f"You strike {enemy.name} one final time, and they fall to the ground.")
                    enemy.health = 0
                    return "Kill"
                else:
                    print(f"{choice_boss} is not a valid option.")
        else:
            e_s_c = True
            while e_s_c == True:
                choice_enemy = input(f"{enemy.type} can now be spared. Would you like to spare them?: ").strip().upper()
                if choice_enemy == "Y" or choice_enemy == "YES":
                    self.spare(enemy)
                    print(f"The {enemy.type} has been shown the grace of your mercy.")
                    return "Spare"
                elif choice_enemy == "N" or choice_enemy == "NO":
                    print(f"You strike the {enemy.type} one final time, and they fall to the ground.")
                    return "Kill"
                else:
                    print(f"{choice_enemy} is not a valid option.")
                
decision_handler = decisions()

dead = dead = "Your strength fades as you collapse to the ground. After years of exile and preparation, your journey has come to an unfortunate end. The kingdom you once called home remains beyond your grasp, and your name becomes yet another forgotten chapter in its fallen history."