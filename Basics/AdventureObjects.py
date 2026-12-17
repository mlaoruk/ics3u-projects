##
#Haunted House Adventure Reimagined
#
#@author: Mark Lou
#@course: ICS3UC
#@date: 23/5/25
##

## Classes
class Room:
    def __init__(self, desc):
        self.description = desc
        self.north = None
        self.east = None
        self.south = None
        self.west = None
        
    def move(self, direction):
        result = None
        if direction[0].lower() == "n":
            result = self.north
        elif direction[0].lower() == "e":
            result = self.east
        elif direction[0].lower() == "s":
            result = self.south
        elif direction[0].lower() == "w":
            result = self.west
        return result

## MAIN

## MODEL
#Descriptions for rooms
foyer = Room("You are in the main foyer. This room seems... weirdly quiet.\nDoors lead east to a living room, south to a hallway, and west to what seems to be a pit.")
living = Room("You are in the dusty living room.\nCobwebs hang from the ceiling, and a spider says hi.\nDoors lead west to the main foyer, south to a bedroom, and east to a washroom.")
washroom1 = Room("You are in a small damp washroom with flickering lights.\nYou can go west back to the living room or east into what seems to be a dark secret tunnel behind a mirror...")
tunnel = Room("You are crawling through the secret tunnel under the house.\nYou see a bit of light further east into the tunnel, but something tells you to head back west to the washroom.")
storage = Room("After crawling for a while longer, you appear to be in some type of storage room...\nYou see rotted eyeballs and brains in jars, with cobwebs everywhere. You hear some creaks coming from a crate on a shelf.\nYou spot a trapdoor hidden under a dusty crate... it has words etched on the old wood.\nA padlock with 3 spaces is locking it shut. Maybe it needs some sort of code?\nSomething tells you to quickly get out and back west to the washroom.")
bedroom1 = Room("You are in the first bedroom.\nThe air feels oddly cold. Doors lead north to the living room and south to the kitchen.")
kitchen = Room("You are in the kitchen.\nSomething smells a bit... off. You can either go north to a bedroom or west into a long dark hallway.")
hallway = Room("You are in a hallway.\nThere is blood over the walls, and a ghost looms over to greet you. Doors lead north to the main foyer, east to the kitchen, and west to the second bedroom.")
pit = Room("You stand at the edge of a very deep pit.\nYou are able to make out a ton of piled up bodies in the hole. Your gut instincts advise you to run out east back to the main foyer as soon as possible.")
bedroom2 = Room("You are in a bedroom with broken furniture and the door hinges off.\nDoors lead north to the hallway and south to a second washroom.")
washroom2 = Room("You are in a filthy washroom with a cracked mirror.\nYou spot decayed bones in the sink. You see scratch marks on the corner of the mirror making out the word...RUN...\nYou want to get out north back to the bedroom.")
              
# Link up the rooms
foyer.east = living
foyer.south = hallway
foyer.west = pit
living.east = washroom1
living.south = bedroom1
living.west = foyer
washroom1.east = tunnel
washroom1.west = living
tunnel.east = storage
tunnel.west = washroom1
storage.west = tunnel
bedroom1.north = living
bedroom1.south = kitchen
kitchen.north = bedroom1
kitchen.west = hallway
hallway.north = foyer
hallway.east = kitchen
hallway.west = bedroom2
pit.east = foyer
bedroom2.north = hallway
bedroom2.south = washroom2
washroom2.north = bedroom2

#Setup
room_list = [] #Placeholder for the list of rooms
currentRoom = foyer #Sets starting room to main foyer
done = False #Sets done to false for the loops
score = 0 #Creates a placeholder for the score for the secret room achievement



## Main Game Loop
done = False
while not done: #Loops game until user escapes
    print("\n") #Prints blank line
        
    # Where are we now
    print(currentRoom.description)
    direction = input("What do you want to do? (n/e/s/w or escape): ").lower()
    
    if direction == "escape" or direction == "esc":
        done = True
    
    if direction == "run" and currentRoom == storage:
        print("\nYou punch in the 3 letter code and open the trapdoor under the box.\nYou climb down a ladder and you appear to be in a well lit clean room with what seems like hundreds of gold bars.")
        score = score + 1
        done = True
    
    # Move in that direction - if it exists
    nextRoom = currentRoom.move(direction)
    
    #If there is no room there
    if nextRoom == None:
        print("You walked into a wall")
    else:
        currentRoom = nextRoom



if score == 1:
    print("\nNEW ACHIEVEMENT UNLOCKED: GOLD!\nTHE END...")

else:
    print("\nMaybe there was something hidden in that house...")