##
#Haunted House Adventure
#
#@author: Mark Lou
#@course: ICS3UC
#@date: 11/4/25
##


#Setup
room_list = [] #Placeholder for the list of rooms
current_room = 0 #Sets starting room to 0 (main foyer)
done = False #Sets done to false for the loops
score = 0 #Creates a placeholder for the score for the secret room achievement


#Room 0 - Main foyer
room = ["You are in the main foyer. This room seems... weirdly quiet.\nDoors lead east to a living room, south to a hallway, and west to what seems to be a pit.", 
        None, 1, 7, 8]
room_list.append(room)

#Room 1 - Living room
room = ["You are in the dusty living room.\nCobwebs hang from the ceiling, and a spider says hi.\nDoors lead west to the main foyer, south to a bedroom, and east to a washroom.", 
        None, 2, 5, 0]
room_list.append(room)

#Room 2 - First washroom
room = ["You are in a small damp washroom with flickering lights.\nYou can go west back to the living room or east into what seems to be a dark secret tunnel behind a mirror...", 
        None, 3, None, 1]
room_list.append(room)

#Room 3 - Secret tunnel
room = ["You are crawling through the secret tunnel under the house.\nYou see a bit of light further east into the tunnel, but something tells you to head back west to the washroom.", 
        None, 4, None, 2]
room_list.append(room)

#Room 4 - Storage room
room = ["After crawling for a while longer, you appear to be in some type of storage room...\nYou see rotted eyeballs and brains in jars, with cobwebs everywhere. You hear some creaks coming from a crate on a shelf.\nYou spot a trapdoor hidden under a dusty crate... it has words etched on the old wood.\nA padlock with 3 spaces is locking it shut. Maybe it needs some sort of code?\nSomething tells you to quickly get out and back west to the washroom.", 
        None, None, None, 3]
room_list.append(room)

#Room 5 - First bedroom
room = ["You are in the first bedroom.\nThe air feels oddly cold. Doors lead north to the living room and south to the kitchen.", 
        1, None, 6, None]
room_list.append(room)

#Room 6 - Kitchen
room = ["You are in the kitchen.\nSomething smells a bit... off. You can either go north to a bedroom or west into a long dark hallway.", 
        5, None, None, 7]
room_list.append(room)

#Room 7 - Hallway
room = ["You are in a hallway.\nThere is blood over the walls, and a ghost looms over to greet you. Doors lead north to the main foyer, east to the kitchen, and west to the second bedroom.", 
        0, 6, None, 9]
room_list.append(room)

#Room 8 - Pit
room = ["You stand at the edge of a very deep pit.\nYou are able to make out a ton of piled up bodies in the hole. Your gut instincts advise you to run out east back to the main foyer as soon as possible.", 
        None, 0, None, None]
room_list.append(room)

#Room 9 - Second bedroom
room = ["You are in a bedroom with broken furniture and the door hinges off.\nDoors lead north to the hallway and south to a second washroom.", 
        7, None, 10, None]
room_list.append(room)

#Room 10 - Second washroom
room = ["You are in a filthy washroom with a cracked mirror.\nYou spot decayed bones in the sink. You see scratch marks on the corner of the mirror making out the word...run...\nYou want to get out north back to the bedroom.", 
        9, None, None, None]
room_list.append(room)





#Loops game until user escapes
while not done:
    print("\n") #Prints blank line
    print(room_list[current_room][0])  #Prints the first item in the list, which is the room description

    #Choices
    user_input = input("What do you want to do? (n/e/s/w or escape): ").lower()

    if user_input == "escape" or user_input == "esc":
        done = True

    elif user_input == "n" or user_input == "north":
        next_room = room_list[current_room][1]
        if next_room is None:
            print("You walk into a wall because there is nothing north...")
        else:
            current_room = next_room

    elif user_input == "e" or user_input == "east":
        next_room = room_list[current_room][2]
        if next_room is None:
            print("You walk into a wall because there is nothing east...")
        else:
            current_room = next_room

    elif user_input == "s" or user_input == "south":
        next_room = room_list[current_room][3]
        if next_room is None:
            print("You walk into a wall because there is nothing south...")
        else:
            current_room = next_room

    elif user_input == "w" or user_input == "west":
        next_room = room_list[current_room][4]
        if next_room is None:
            print("You walk into a wall because there is nothing west...")
        else:
            current_room = next_room
            
    elif user_input == "run" and current_room == 4:
        print("\nYou punch in the 3 letter code and open the trapdoor under the box.\nYou climb down a ladder and you appear to be in a well lit clean room with what seems like hundreds of gold bars.")
        score = score + 1
        done = True

    else:
        print("\nPlease input a valid choice! (Either n,e,s, or w)")
        
if score == 1:
    print("\nNEW ACHIEVEMENT UNLOCKED: GOLD!\nTHE END...")

else:
    print("\nMaybe there was something hidden in that house...")