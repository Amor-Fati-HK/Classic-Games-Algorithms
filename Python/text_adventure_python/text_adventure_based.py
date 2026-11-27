"""
File: text_adventure_based.py
Author: HK

"""

# The Room Class

class Room:
# Every location in the game is a 'Room'. It needs to know: 
# - Its name and Description
# - Which directions lead to other rooms
# - Whether it comtains an item
    def __init__(self,name,description):
        self.name=name
        self.description=description
        self.exits={} # Dictionnary: {'north': room_instance}
        self.item=None
        self.item_hidden=True # Items must be searched for

    def add_exit(self, direction, room):
        self.exits[direction]=room

    def set_item(self, item):
        self.item=item

    def get_description(self):
        return self.description


class Player:
    #Simple but crucial

    def __init__(self, start_room):
        self.current_room=start_room
        self.previous_room=None
        self.inventory=[]

    def move(self, direction):
        if direction in self.current_room.exits:
            #Save current room as previous before moving
            self.previous_room = self.current_room
            self.current_room=self.current_room.exits[direction]
            return True
        return False

    def go_back(self):
        if self.previous_room:
            temp=self.current_room
            self.current_room=self.previous_room
            self.previous_room=temp
            return True
        return False

    def take_item(self, item_name):
        if self.current_room.item and item_name.lower() in self.current_room.item.lower():
            self.inventory.append(self.current_room.item)
            item_name=self.current_room.item
            self.current_room.item=None
            return f"You picked up the {item_name}."
        return f"There is no'{item_name} here to take"

class Game:

    def __init__(self):
        self.setup_world()
        self.is_running=True

    def setup_world(self):
        # --- Create 10 rooms ---
        # Forest Area
        forest_clearing=Room(
            "Forest Clearing",
            "You stand in a sunlit clearing surrounded by acient oasks. Birds chrip overhead, and a gentle breeze rustles the leaves. Paths lead in multiple directions, invinting exploration."        
        )

        #Cave Arena
        damp_cave=Room(
            "Damp Cave",
            "Water drips from stalactites above, echoing through the cavern. The air is cold and smelles of wet stone. Torches flicker on the walls, placed by someone long ago."
        )

        #Castle Exterior
        castle_gate=Room(
            "Castle Gate",
            "A massive iron gate stands before you, covered in intricate engravings of dragons and knights. The castle looms above, its towers piercing the cloudy sky."
        )

        #Castle Interior
        castle_hall=Room(
            "Castle Hall",
            "Grand stone pillars line the hallway, supporting a vaulted ceiling. Tattered banners hang from the walls, depicting battles from a forgotten age. Footsteps echo on the marble floor."        
        )

        #Library (Item Location)
        old_library=Room(
            "Old Library",
            "Rows of dusty bookshelves stretch into darkness. Ancient tomes line the shelves, their leather covers cracked with age. A faint smell of parchment fills the air. A ladder leans against one shelf."
        )

        #Garden 
        royal_garden=Room(
            "Royal Garden",
            "Overgrown roses and ivy cover the stone pathways. A dried-up fountain sits in the center, surrounded by statues of forgotten kings. The once-maintained garden has returned to nature."    )

        #Kitchen
        castle_kitchen=Room(
            "Castle Kitchen",
            "Copper pots hang from the ceiling, and a large stone fireplace dominates one wall. Dried herbs are bundled and hung to cure. It looks like no one has cooked here in decades."       
        )

        #Tower
        watch_tower=Room(
            "Watch Tower",
            "You climb a spiral staircase to reach this high vantage point. Through narrow windows, you can see the forest below and mountains in the distance. Wind whistles through the arrow slits."
        )

        #Dungeon
        dark_dungeon=Room(
            "Dark Dungeon",
            "Chains hang from the damp walls, and the floor is covered in straw. A single barred window lets in a sliver of light. You hear scuttling sounds in the corners."       
        )

        #Throne Room (Win Condition)
        throne_room=Room(
            "Throne Room",
            "A magnificent golden throne sits atop a raised dais. Red carpets lead to it, and stained glass windows cast colorful patterns on the floor. This is where the kingdom's ruler once sat."
        )

        # ---- Connect the rooms ----

        # Forest Clearing connections (START)
        forest_clearing.add_exit("north", damp_cave)
        forest_clearing.add_exit("east", castle_gate)
        forest_clearing.add_exit("south", royal_garden)

        # Damp Cave connections
        damp_cave.add_exit("south", forest_clearing)
        damp_cave.add_exit("east",dark_dungeon)

        #Castle Gate connections
        castle_gate.add_exit("west",forest_clearing)
        castle_gate.add_exit("east", castle_hall)
        castle_gate.add_exit("north", old_library)

        #Castle Hall connections
        castle_hall.add_exit("west",castle_gate)
        castle_hall.add_exit("north",throne_room)
        castle_hall.add_exit("east",castle_kitchen)
        castle_hall.add_exit("south",royal_garden)

        #Old Library connections (key location)
        old_library.add_exit("south", dark_dungeon)
        old_library.add_exit("north", watch_tower)

        # Royal Garden connections
        royal_garden.add_exit("north", forest_clearing)
        royal_garden.add_exit("east", castle_hall)

        #Castle Kitchen connections
        castle_kitchen.add_exit("west", castle_hall)

        #Watch Tower connections
        watch_tower.add_exit("south", old_library)

        #Dark Dungeon connections
        dark_dungeon.add_exit("west", damp_cave)
        dark_dungeon.add_exit("north", old_library)
        dark_dungeon.add_exit("south", castle_gate)

        #Throne Room connections
        throne_room.add_exit("south", castle_hall)

        # ------ Add Items -----

        forest_clearing.set_item("Compass")
        damp_cave.set_item("Rusty Lantern")
        old_library.set_item("Golden Key")
        royal_garden.set_item("Silver Ring")
        castle_kitchen.set_item("Chef's Knife")
        watch_tower.set_item("Spyglass")
        dark_dungeon.set_item("Broken Chain")
        castle_hall.set_item("Royal Banner")

        #Initialize Player
        self.player = Player(forest_clearing)

    def show_room(self):
        room=self.player.current_room
        print(f"\n--- {room.name} ---\n")
        print(room.get_description())
        print("\nCommands: go [direction], go back, info, peek[direction], search, take[object]")

    def parse_input(self, command):
        parts = command.lower().split()
        if not parts:
            return

        action = parts[0]

        if action in ["quit","exit"]:
            self.is_running=False

        elif action == "go":
            if len(parts)>1:
                if parts[1] == "back":
                    if self.player.go_back():
                        self.show_room()
                    else:
                        print("\nYou haven't been anywhere yet!")
                else:
                    direction=parts[1]
                    if self.player.move(direction):
                        self.check_win_condition()
                        if self.is_running:
                            self.show_room()
                    else:
                        print(f"\nYou can't go {direction}")
            else:
                print("\nGo where? Example: go north or go back")

        elif action == "info":
            room=self.player.current_room
            print(f"\nYou are in {room.name}")
            if room.exits:
                exits=", ".join(room.exits.keys())
                print(f"Exits: {exits}")
            else:
                print("There are no exits from here.")

        elif action == "peek":
            if len(parts)>1:
                direction = parts[1]
                room = self.player.current_room
                if direction in room.exits:
                    next_room=room.exits[direction]
                    print(f"\nPeeking {direction}: ")
                    print(f"You see {next_room.name}. {next_room.description[:100]}")
                else:
                    print(f"\nYou can't peek {direction}. There's nothing there")
            else:
                print("\nPeek where? Example: peek north")

        elif action == "search":
            room=self.player.current_room
            if room.item and room.item_hidden:
                room.item_hidden=False
                print(f"\nYou search carefully and find a {room.item}!")
            elif room.item and not room.item.hidden:
                print(f"\nYou already found the {room.item} here.")
            else:
                print(f"\nYou search thoroughly but find nothing hidden.")

        elif action == "take":
            if len(parts) > 1:
                item_name=" ".join(parts[1:])
                room=self.player.current_room

                if room.item and not room.item_hidden and item_name.lower() in room.item.lower():
                    print(f"\n{self.player.take_item(item_name)}")
                elif room.item and room.item_hidden:
                    print(f"\nYou don't see a '{item_name}' here. Try searching first")
                else:
                    print(f"\nThere is no '{item_name}' here to take")
            else:
                print("\nTake what? Example: take key")

        elif action == "inventory":
            if self.player.inventory:
                print(f"\nInventory: {', '.join(self.player.inventory)}")
            else:
                print("\nInventory: Empty")
            self.show_room()

        else:
            print("\nUnknown command. Try: go [direction], go back, info, peek [direction], search, take [object]")

    def check_win_condition(self):
        """Checks win/loss state only when player moves"""
        if self.player.current_room.name == "Throne Room":
            if "Golden Key" in self.player.inventory:
                print("\n YOU WIN! You place the Golden Key in throne's lock. The kingdom is yours !")
                self.is_running = False
            else:
                print("The throne is locked. You need the Golden Key to claim victory")

    def run(self):
        print("Welcome to the Python Adventure!")
        print("Find the Golden Key and bring it to the Throne Room to win!")
        print("Type 'search' to find hidden objects in each room.\n")

        #Start with room display
        while self.is_running:
            command=input("\n>")
            self.parse_input(command)

if __name__ == "__main__":
    game = Game()
    game.run()