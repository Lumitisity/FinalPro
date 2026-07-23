import time

# Initialize game stats
health = 50
guardtrust = 50
culttrust = 50
Kaelentrust = 0

# Track completion of endings
ending1_complete = False
ending2_complete = False
ending3_complete = False
ending4_complete = False
ending5_complete = False
ending6_complete = False

# Welcome Screen
print("*"*30 + "\n")
print("Shadows of Aetheris")
print("*"*30 + "\n")
input("Press Enter to start...")

print("*"*15 + "\n")
print("Backstory")
print("*"*15 + "\n")
print ("Aetheris is a world held together by ancient magical conduits called the Aether Veins.")
input ("For centuries, these Veins powered cities, healed wounds, fed farms, and opened travel between distant lands.")
input ("Now they are collapsing, and the cracks are spreading into “hollow zones” where reality behaves unpredictably.")
input ("Entire neighborhoods disappear overnight, people forget years of their lives, and some regions loop endlessly through the same hour.")
input("Press Enter to continue...")

playername = input("\nWhat is your name, Veinwalker? ")

print(f"\nWelcome, {playername}. Let your choices shape the broken world.\n")
input("Press Enter to begin your journey...")

# Main game loop
while not (ending1_complete and ending2_complete and ending3_complete):
    
    if health <= 0:
        print("\n[YOU LOSE] \nYou have run out of health and faded into the void.")
        retry = input("Try again? (yes/no): ").lower()
        if retry == 'yes':
            health = 50
            guardtrust = 50
            culttrust = 50
            continue
        else:
            break

    print("\n" + "="*60)
    print(f"STATUS | Health: {health} | Guard Trust: {guardtrust} | Cult Trust: {culttrust} | Kaelen Trust: {Kaelentrust}")
    print("="*60)
    print("Your village of Lorn Hollow,, a quiet settlement that depends on a minor Vein for warmth and harvest. "
    "One night the vein suddenly fractures. The sky unfolds like paper, and the ground shatters and turns glassy, and , revealing glowing, dark red energy underneath, and the village swiftly begins sinking into a hollow zone.")
    
    # --- BRANCH 1 ---
    print("\nWould you like to:")
    print("1. Try to Save Some People")
    print("2. Try to Escape")
    print("3. Accept your Fate")
    branch1 = input("Choose (1-3): ")

    goToSpire = False

    if branch1 == "1":
        print("\nYou race toward some people near you, but they are quickly swallowed by one of the chasms.")
        print("An old ferry keeper quickly pushes you through a nearby Vein gate before it collapses behind you.")
        guardtrust += 10  # Helping people aligns with Guard ideals
        input("Press Enter to awake...")
    elif branch1 == "2":
        print("\nYou nimbly race out of your village, not looking back, and see a Vein gate closing at a breakneck pace.")
        culttrust += 10   # Preserving yourself aligns with Cult survival tenets
        input("Press Enter to awake...")
    elif branch1 == "3":
        print("\nYou are swallowed up by the collapsing veins and dissolve into pure raw light.")
        print("\n--- Ending 1: Part of the Machine ---")
        ending1_complete = True
        print(f"Endings unlocked: [{ '1 ' if ending1_complete else '' }{ '2 ' if ending2_complete else '' }{ '3 ' if ending3_complete else '' }]")
        input("\nPress Enter to restart the timeline and find another path...")
        continue
    else:
        print("Invalid choice!")
        continue

    # Arrival at Orynth
    input("\nYou awake in Orynth, the capital city under strict emergency rule.")
    input("Captain Siera Vale of the Vein Guard approaches you and asks if you have heard of the local collapses.")
    
    # --- BRANCH 2 ---
    print("1. Say yes, continue talking, and learn the Vein Guard perspective.")
    print("2. Say no and walk away swiftly, avoiding her gaze.")
    branch2 = input("Choose (1-2): ")

    if branch2 == "1":
        print("\nShe claims the vein collapses have been entirely caused by rogue magic users.")
        print("1. Believe her narrative.")
        print("2. Question her evidence.")
        branch3 = input("Choose (1-2): ")
        
        if branch3 == "1":
            print("\nYou believe Captain Siera and gain her trust. She offers to take you to a mysterious location.")
            guardtrust += 15
            
            print("\nWould you like to trust her and go along?")
            print("1. Yes")
            print("2. No")
            
            # DYNAMIC TRUST CHECK 1: Guard Path
            if guardtrust >= 60:
                print("[SECRET CHOICE] 3. Request a full Guard escort to ensure maximum safety.")
                guardtrust += 15
                
            branch4 = input("Choose choice: ")
            
            if branch4 == "1":
                print("\nYou go with Captain Siera. She takes you to an isolated prison on a far away island.")
                print("Inside, you meet a mysterious, imprisoned man named Kaelen.")
            elif branch4 == "3" and guardtrust >= 65:
                print("\n[SECRET DIALOGUE UNLOCKED]")
                print("Siera smiles warmly: 'Your loyalty is refreshing, Veinwalker. You travel as an honorary officer.'")
                print("The elite guard escorts you to the high security island prison with honors. You meet Kaelen.")
                Kaelentrust += 5 # Kaelen respects your access
            else:
                input("\nYou refuse Captain Siera's offer. Suspecting treason, she kidnaps you and locks you in a lighthouse.")
                input("You climb to the top of the lighthouse")
                print("At the top of the lighthouse, you find a mysterious man named Kaelen watching the sea.")
                guardtrust -= 20

        else: # branch3 == "2"
            input("\nYou question Captain Siera and lose her trust. She detains you and escorts you to a seaside lighthouse.")
            print("At the top of the tower, you meet a mysterious man named Kaelen watching the ocean horizon.")
            guardtrust -= 15
        
        # Encountering Kaelen
        input("\nKaelen speaks: 'Long ago, Aetheris was not a magically powered civilization.")
        input("Beneath the world, something immense and unknowable was sleeping.")
        input("The first Vein architects discovered that the Veins could redirect that force, not create it.'")
        input("Do you believe Kaelen?")
        print("1. Yes")
        print("2. No")
        branch5 = input("Choose (1-2): ")
        
        if branch5 == "1":
            Kaelentrust += 10
            
        print("\nYou return to Orynth with Captain Siera after exploring the outer perimeter for a full day.")
        goToSpire = True

    elif branch2 == "2":
        # --- CULT ROUTE ---
        input("\nAs you walk away, High Seer Maedra of the Cult of the Unbroken approaches you.")
        input("She claims the veins are an abomination punished by the gods and must be sealed immediately.")
        input("Do you believe them?")
        print("1. Yes")
        print("2. No")
        branch6 = input("Choose (1-2): ")
        
        if branch6 == "1":
            print("\nYou side with the Cult. They want to take you to an abandoned church to recover holy artifacts.")
            culttrust += 20
            print("Would you like to go with them?")
            print("1. Yes")
            print("2. No")
            branch7 = input("Choose (1-2): ")
        else:
            print("\nYou do not believe their radical ideas.")
            culttrust -= 10
            branch7 = "2"

        if branch7 == "1":
            print("\nYou journey alongside the High Seer directly to the ruined ancient church.")
            
            # DYNAMIC TRUST CHECK 2: Cult Path
            if culttrust >= 70:
                print("\n[SECRET DIALOGUE UNLOCKED]")
                print("Because of your immense reverence, Maedra allows you into the hidden inner sanctum.")
                print("You read the secret Prophecy of the Blind Sky before continuing.")
                culttrust += 10
                health += 10 # Blessed by the relics
                
            print("\nPerched on top of a crumbling angel statue, you see a mysterious man named Kaelen.")
            print("Kaelen speaks: 'Long ago, Aetheris was not a magically powered civilization.")
            print("Beneath the world, something immense and unknowable was sleeping.")
            print("The first Vein architects discovered that the Veins could redirect that force, not create it.'")
            
            print("\nDo you believe Kaelen?")
            print("1. Yes")
            print("2. No")
            branch10 = input("Choose (1-2): ")
            if branch10 == "1":
                Kaelentrust += 10
            
            print("\nYou return to Orynth with High Seer Maedra after your bizarre run-in.")
            goToSpire = True
            
        else: # branch7 == "2"
            print("\nThe High Seer travels to the church independently. Upon returning, they drag you into the mountains.")
            print("Would you like to:")
            print("1. Set up camp in the valley")
            print("2. Hike up to the freezing summit to hunt artifacts")
            branch9 = input("Choose (1-2): ")
            
            if branch9 == "1":
                print("\nYou set up camp. When you awake at midnight, you see a mysterious man named Kaelen eating your rations.")
            else:
                print("\nWhile hiking the jagged peaks, you spot a mysterious man named Kaelen perched strangely on an old pine tree in the middle of a expansive forest.")
                
            print("Kaelen smiles: 'Long ago, Aetheris was not a magically powered civilization.")
            print("Beneath the world, something immense and unknowable was sleeping.")
            print("The first Vein architects discovered that the Veins could redirect that force, not create it.'")
            
            print("\nDo you believe Kaelen?")
            print("1. Yes")
            print("2. No")
            branch10 = input("Choose (1-2): ")
            if branch10 == "1":
                Kaelentrust += 10
                
            print("\nYou head back to Orynth with High Seer Maedra as the ground begins to violently shake.")
            goToSpire = True

    # --- THE CLIMAX: HEART SPIRE ---
    if goToSpire:
        print("\nWhen you arrive back at the city, the sky around Orynth has turned a terrifying blood red.")
        print("In the distance, the titanic Heart Spire is physically ripping out of the bedrock into the sky.")
        print("Vein fractures are tearing open across the landscape. You race toward the Heart Spire to try and stop it.")
        print("Once you scale the perimeter, you look up and see Kaelen standing at the peak, laughing into the storm.")
        input("\nPress Enter to scale the Spire...")
        print("\nYou scale the floating architecture. The Heart Spire is a massive tower at the center of the realm—")
        print("part obsidian fortress, part cosmic machine.")
        print("Once you reach the apex, Kaelen reveals that the Veins have reached an absolute critical threshold.")
        print("If nothing is done, the cosmic prison beneath the world will shatter completely.")
        print("His plan is to break the Veins deliberately, forcing a controlled collapse before the deeper thing awakens.")
        print("He believes mercy is impossible—only choices with different costs.")
        print("Kaelen begins merging his physical form with the Spire terminal to initiate the collapse.")
        
        # --- FINAL CHOICE BRANCH ---
        print("\nWhat will you do, Veinwalker?")
        print("1. Kill Kaelen and seize control of the Spire yourself.")
        print("2. Kill Kaelen and completely shatter the Spire core.")
        print("3. Merge your own essence with Kaelen and the Spire together.")
        
        # DYNAMIC TRUST CHECK 3: Climax Interventions
        if guardtrust >= 70:
            print("[SECRET CHOICE] 4. Command Siera's Guard divisions to secure and lock down the Spire base.")
        if culttrust >= 75:
            print("[SECRET CHOICE] 5. Order Maedra's Cult to initiate a planetary stasis ritual on the Spire.")
        branch11 = input("Choose option: ")
        if branch11 == "1":
            print("\n--- Ending 2: Tyrant of the New Dawn ---")
            print("You execute Kaelen and seize control of the spire mechanisms becoming it's monarch.")
            print("The world views you as a god-king and an enemy. Many armies try to scale your tower, but all fail before your power.")
            ending2_complete = True
        elif branch11 == "2":
            print("\n--- Ending 3: The Ash Horizon ---")
            print("You kill Kaelen and cleanly smash the spire terminal to thousands of tiny pieces.")
            print("Without a regulator, the Aether Veins immediately erupt in a blinding flash, wiping out all life on Aetheris permenantly.")
            ending3_complete = True
        elif branch11 == "3":
            print("\n--- Ending 4: Cosmic Equilibrium ---")
            print("You step into the light, merging your essence with Kaelen and the Spire.")
            print("Together, your conscious minds guide the controlled collapse, saving humanity at the cost of your individuality.")
            ending4_complete = True
        elif branch11 == "4" and guardtrust >= 60:
            print("\n[SECRET ENDING UNLOCKED] --- Ending 5: Iron Order ---")
            print("With high Guard trust, your soldiers take total control of the Spire's perimeters.")
            print("Kaelen is arrested, and the Vein Guard locks down the energy network, establishing a total military dystopia.")
            ending5_complete = True
        elif branch11 == "5" and culttrust >= 65:
            print("\n[SECRET ENDING UNLOCKED] --- Ending 6: Age of Silence ---")
            print("With high Cult trust, hundreds of zealots sacrifice themselves at the base of the Spire.")
            print("The machine completely freezes in solid stasis. Magic dies forever, turning Aetheris into a completely mundane world.")
            ending6_complete = True
        else:
            print("Invalid choice or insufficient faction trust!")

    print(f"\nEndings completed: [ Ending 1: {ending1_complete} | Ending 2: {ending2_complete} | Ending 3: {ending3_complete} | Ending 4: {ending4_complete}]")
    if ending5_complete or ending6_complete:
        print(f"\nEndings completed: [ Ending 5: {ending5_complete} | Ending 6: {ending6_complete}]")
    if not (ending1_complete and ending2_complete and ending3_complete and ending4_complete):input("\nThe timeline resets... Press Enter to try another sequence of choices!")
    # Reset game stats at end of game
    health = 50
    guardtrust = 50
    culttrust = 50
    Kaelentrust = 0
#Victory screen
print ("\n" + "*"*60)
print ("🎉 CONGRATULATIONS! You have successfully achieved all endings of Shadows of Aetheris! 🎉")
print("*"*60 + "\n")
time.sleep (1)
if ending5_complete and ending6_complete == True:
    print("*"*60 + "\n")
    print ("🎉 CONGRATULATIONS! You have successfully achieved all secret endings of Shadows of Aetheris! 🎉")
    print("*"*60 + "\n")

input()