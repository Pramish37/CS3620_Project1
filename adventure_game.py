# CS 3620 Project 1
# Student: Pramish Mehta

# 1. Global variable for the file as required
FILENAME = "adventure_outcomes.txt"

# 2. Function to save the ending
def save_outcome(result):
    my_file = open(FILENAME, "a")
    my_file.write("Ending: " + result + "\n")
    my_file.close()
    print("Your adventure was saved!")

# 3. Function to read all past endings
def read_outcomes():
    print("\n--- PAST ADVENTURES ---")
    try:
        with open(FILENAME, "r") as file:
            # FIX: Using a for loop to read the file line by line
            for line in file:
                print(line.strip())
    except FileNotFoundError:
        print("No history found yet!")


def technical_lab():
    print("Narrative 11: You walk into the server room.")
    print("Narrative 12: You see a 'red' button and a 'blue' button.")
    # Decision 6
    press = input("Which one do you press? ")
    if press == "red":
        print("Narrative 13: The power went out!")
        save_outcome("Turned off the power.")
    else:
        print("Narrative 14: The computer turned on.")
        save_outcome("Started the computer.")

def secret_tunnel():
    print("Narrative 15: The tunnel is very dark and scary.")
    print("Narrative 16: You see a 'ghost' and a 'door'.")
    # Decision 7
    what_now = input("Ghost or Door? ")
    if what_now == "ghost":
        print("Narrative 17: The ghost is actually a friendly professor.")
        save_outcome("Met a friendly ghost.")
    else:
        print("Narrative 18: The door leads to the Union building.")
        # Decision 8
        food = input("Do you want 'tacos' or 'pizza'? ")
        if food == "tacos":
            save_outcome("Had lunch at the Union.")
        else:
            save_outcome("Ate pizza.")

def path_forest():
    print("Narrative 5: The trees are very tall here.")
    print("Narrative 6: You see a 'coin' and a 'stick' on the ground.")
    # Decision 2
    item = input("Pick up the coin or the stick? ")
    if item == "coin":
        # Decision 3
        print("Narrative 7: A bird tries to grab it. Do you 'fight' or 'run'? ")
        bird_choice = input("Your choice: ")
        if bird_choice == "fight":
            save_outcome("Won against the bird.")
        else:
            save_outcome("Ran away from the bird.")
    elif item == "stick":
        # Decision 4
        print("Narrative 8: You see a 'house' and a 'cave'.")
        place = input("Go to the house or the cave? ")
        if place == "house":
            # Decision 5
            print("Narrative 9: Someone is inside. 'hide' or 'knock'? ")
            inside = input("Action: ")
            if inside == "hide":
                save_outcome("Hidden in the house.")
            else:
                technical_lab() # Decision 6 is inside here
        else:
            save_outcome("Lost in the cave.")
    else:
        save_outcome("Got lost in the woods.")

def start_adventure():
    # Narrative 1 & 2
    print("Narrative 1: You are at the Weber State Duck Pond.")
    print("Narrative 2: It is very cold outside.")
    # Decision 1
    gear = input("Do you take the 'jacket' or the 'map'? ")
    
    if gear == "jacket":
        print("Narrative 3: Now you are warm. You walk to the forest.")
        path_forest()
    elif gear == "map":
        print("Narrative 4: The map shows a 'tunnel' or a 'mountain'.")
        # Decision 9
        way = input("Go to the tunnel or the mountain? ")
        if way == "tunnel":
            secret_tunnel()
        else:
            # Decision 10
            print("Narrative 19: The mountain is very high.")
            move = input("Do you 'climb' or 'rest'? ")
            if move == "climb":
                save_outcome("Climbed the mountain.")
            else:
                save_outcome("Rested on the mountain.")
    else:
        print("Narrative 20: You waited too long and it got dark.")
        save_outcome("Stuck at the pond.")

# --- START THE GAME ---
start_adventure()
read_outcomes()
