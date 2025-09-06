# adventure_game.py
# Final Project - Haunted Castle Adventure
# Raheemuddin Mohammed
# 09/05/2025

def show_status(current_room, rooms, inventory, health):
    print("\n---------------------------")
    print(f"You are in the {current_room}")
    print(rooms[current_room]['description'])
    
    if 'item' in rooms[current_room]:
        print(f"You see a {rooms[current_room]['item']}")
        
    if 'enemy' in rooms[current_room]:
        print(f"Watch out! There's a {rooms[current_room]['enemy']} here!")

    print(f"Inventory: {inventory}")
    print(f"Health: {health}")
    print("---------------------------")

def show_help():
    print("Available Commands:\n")
    print("  go [direction]     - Move to another room. Example: go north")
    print("  get [item]         - Pick up an item in the room. Example: get torch")
    print("  look               - Describe the current room again")
    print("  inventory          - Show the items you have collected")
    print("  health             - Show your current health status")
    print("  fight              - Fight the enemy (only works in the Throne Room)")
    print("  help               - Show this help message")
    print("  quit               - Exit the game\n")
    print("Room Navigation:")
    print("  Entrance -> go north -> Hallway")
    print("  Hallway -> go east -> Armory (get sword)")
    print("  Hallway -> go north -> Throne Room (fight ghost king)")

def main():
    # Rooms dictionary
    rooms = {
        'Entrance': {
            'description': 'You are at the entrance of the haunted castle.',
            'north': 'Hallway'
        },
        'Hallway': {
            'description': 'A long hallway with flickering torches.',
            'south': 'Entrance',
            'east': 'Armory',
            'west': 'Library',
            'north': 'Throne Room',
            'item': 'torch'
        },
        'Library': {
            'description': 'Dusty room filled with ancient books.',
            'east': 'Hallway',
            'item': 'spellbook'
        },
        'Armory': {
            'description': 'Room with old weapons and armor.',
            'west': 'Hallway',
            'item': 'sword'
        },
        'Throne Room': {
            'description': 'A grand room with a throne. A ghost king blocks your path!',
            'south': 'Hallway',
            'enemy': 'ghost king'
        }
    }

    current_room = 'Entrance'
    inventory = []
    health = 100
    game_over = False

    print("Welcome to the Haunted Castle Adventure!")
    print("Type 'help' for commands.")

    while not game_over:
        show_status(current_room, rooms, inventory, health)
        command = input("> ").lower().strip().split()

        if len(command) == 0:
            print("Invalid command.")
            continue

        action = command[0]

        if action == 'go':
            if len(command) < 2:
                print("Go where?")
                continue
            direction = command[1]
            if direction in rooms[current_room]:
                current_room = rooms[current_room][direction]
            else:
                print("You can't go that way.")

        elif action == 'get':
            if 'item' in rooms[current_room]:
                item = rooms[current_room]['item']
                if len(command) < 2:
                    print("Get what?")
                    continue
                if command[1] == item:
                    inventory.append(item)
                    print(f"You picked up the {item}.")
                    del rooms[current_room]['item']
                else:
                    print(f"There is no {command[1]} here.")
            else:
                print("There's nothing to pick up here.")

        elif action == 'look':
            print(rooms[current_room]['description'])
            if 'item' in rooms[current_room]:
                print(f"You see a {rooms[current_room]['item']}")
            if 'enemy' in rooms[current_room]:
                print(f"An enemy is here: {rooms[current_room]['enemy']}")

        elif action == 'inventory':
            print(f"Your inventory: {inventory}")

        elif action == 'health':
            print(f"Your health: {health}")

        elif action == 'fight':
            if 'enemy' in rooms[current_room]:
                if 'sword' in inventory:
                    print(f"You defeated the {rooms[current_room]['enemy']} with your sword!")
                    del rooms[current_room]['enemy']
                else:
                    health -= 50
                    print(f"You fought bravely but lost health. Current health: {health}")
                    if health <= 0:
                        print("You have died. Game over.")
                        game_over = True
            else:
                print("There is nothing to fight here.")

        elif action == 'help':
            show_help()

        elif action == 'quit':
            print("Thanks for playing!")
            game_over = True

        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()