print("////////Welcome to holiday Planner////////////\n\n")

print("Step 1: Pick your holiday type? ")
print("  1 - Beach holiday")
print("  2 - Mountain holiday")
 
choice = int(input("Enter 1 or 2: \n"))
 
if choice == 1:
    print("Step 2: Pick your beach activity")
    print("  1 - Jetski")
    print("  2 - Beach ball")
 
    beach_activity = int(input("Enter 1 or 2: \n"))
 
    if beach_activity == 1:
        print("You picked  : Jetski")
        print("Best time   : Morning")
        print("Remember    : Carry sunscreen and water")
    else:
        print("You picked  : Beach ball")
        print("Best time   : Evening")
        print("Remember    : Carry a ball")
 
elif choice == 2:
    print("Step 2: Pick your mountain activity")
    print("  1 - Biking")
    print("  2 - Camping\n")
 
    mountain_activity = int(input("Enter 1 or 2: \n"))
 
    if mountain_activity == 1:
        print("You picked  : Biking")
        print("Best for    : Off road trials")
        print("Remember    : Wear a fitted helmet")
    else:
        print("You picked  : Camping")
        print("Best for    : Setting up close to nature")
        print("Remember    : Carry a tent and flashlight")
 
else:
    print("Your input is not a valid choice.")
    print("Please enter 1 for Beach Holiday or 2 for Mountain Holiday.")
 
print("========== Your Holiday Plan Is Ready ============")