
##
# Choose Your Own Adventure Story
#
# @author: Mark Lou
# @course: ICS3UC
# @date: 7/3/25
##

#Exposition
print("The last thing you remember is falling asleep in your own bed. \
But now, you wake up in a cold, narrow alley, the rough stone beneath you damp \
from an unseen rain. The air is thick with fog, and the city around you is \
utterly silent. A single streetlamp flickers overhead, casting eerie shadows on \
the ground. You glance around, searching for some sign of where you are, but \
the streets are empty, and the buildings stretch high into the mist, \
their windows dark and lifeless.")
print("Then, you notice three possible paths:")
print("1 - A narrow alleyway to your left, where a cat with glowing yellow \
eyes watches you. The air here is thick, as if something unseen is waiting.")
print("2 - A cobblestone road straight ahead, leading to what appears to be \
an abandoned library. A few scattered pages flutter near the entrance, \
whispering as they dance through the air.")
print("3 - A rusted metal door to your right, slightly ajar. Strange symbols, \
faintly glowing, are carved into the frame.")
print("Please input a number: 1, 2, or 3...")

#Get user's input choice
choice = input()


#SECRET ENDING:
print("Input a secret code:")
secretcode = input()
print("Or input a secret number:")
secretnum = input()

if (secretcode == "MRredactedDISTHEBEST" or secretnum == "63"):
    print("You woke up!")
    print("NEW ACHIEVEMENT: SECRET ENDING UNLOCKED!")
    print("NEW ACHIEVEMENT: wakey wakey")
    print("NEW ACHIEVEMENT: survivor")
    print("NEW ACHIEVEMENT: MR redacted LOVER")
    print("NEW ACHIEVEMENT: no nightmares tonight")
    
else:
    #Invalid code/number message
    print("Invalid code/number!")

    #If they choose alleyway
    if choice == "1":
        print("You step into the alley, the cat darting ahead. The path twists and \
narrows, the walls pressing closer. The air feels charged, like the moment \
before a thunderstorm. Then, without warning, the cat stops. Its tail flicks \
once, and then it vanishes, right through a solid brick wall.")
        print("You freeze. Behind you, something moves. The sound of slow, \
deliberate footsteps echoes through the alley, closing in on you. \
You are not alone.")
        print("What do you do?")
        print("1 - Press your hands against the wall where the cat disappeared.")
        print("2 - Turn and face whatever is following you.")

        #Get user's input choice
        choicealley = input()

        #If they choose the wall
        if choicealley == "1":
            print("The bricks are cold beneath your fingertips until suddenly, they \
aren't. The wall ripples like water, and before you can react, you fall \
through. You land hard on smooth stone. A candle flickers on the side of you, \
illuminating hundreds of cats staring at you, with glowing eyes. They \
suddenly all lunge at you, and the last thing you see is a mix of blood and \
claws. You died.")
            
        #If they choose turning around
        elif choicealley == "2":
            print("You take a deep breath and turn around. The fog thickens, \
swirling as if alive. A shape emerges from the mist. It is tall, dark, \
its eyes hollow and glowing red. It doesn't speak, but inside your mind, \
a voice whispers to you, but you cannot decipher what it's saying. Suddenly, \
its hand shoots out of nowhere, strangling and killing you. Pain surges \
through your skull. Darkness rushes in. You die.")



    #If they choose to go to the library
    elif choice == "2":
        print("You walk to the library. The heavy doors creak as you push them \
open. Inside, the library is vast, the air thick with the scent of old paper \
and dust. Bookshelves stretch high into darkness, and moonlight spills \
through cracked windows. At the center of the room, an open book waits on a \
wooden table. Your name is written on the page. As you step closer, the words \
shift and change, forming new sentences before your eyes. The book \
is writing itself.")
        print("What will you do?")
        print("1 - Try to read what is written about you")
        print("2 - Close the book and walk deeper into the library")

        #Get user's input choice
        choicelibrary = input()

        #If they choose to read the book
        if choicelibrary == "1":
            print("You hesitate but continue to walk forwards towards the book. \
You then read the newest words forming beneath your name: 'I see you'. \
Your breath catches as the ink runs across the page, and suddenly, the \
candle beside you flickers out. You start hearing screams coming in from all \
around you, getting closer every millisecond. You die.")
            
        #If they choose to walk deeper
        elif choicelibrary == "2":
            print("You step away from the book and wander deeper into the aisles. \
The shelves stretch impossibly high, filled with books bound in leather \
and gold. One, in particular, catches your attention. As you pull it free, \
the shelf groans and swings open like a door. Behind it, a spiral staircase \
descends into darkness. You start walking down, but your candle dies causing \
you to slip and fall to the bottom. You die.")



    #If they choose to go to the metal door
    elif choice == "3":
        print("You hesitate, then push the rusted door open. A warm glow spills \
from within, revealing a dimly lit chamber. Symbols and hieroglyphics flicker \
across the stone walls, \
changing each second. At the center of the room, you notice a pedestal holds \
a glass vial filled with some swirling, golden liquid. A voice hums through \
the air, though you see no one: 'Drink'. However, your instincts tell you not \
to drink it.")
        print("What will you do?")
        print("1 - Drink the liquid")
        print("2 - Smash it")
        
        #Get user's input choice
        choicedoor = input()

        #If they choose to drink the liquid
        if choicedoor == "1":
            print("The liquid is warm on your tongue, sending a rush of light \
through your veins. Suddenly, memories flood back. This isn't your first time \
here. You remember everything. And worst of all, you remember that you chose \
to forget. This used to be your hometown, which is now abandoned. You die \
from shock.")

        #If they choose to smash the vial
        elif choicedoor == "2":
            print("You hurl the vial to the ground. It shatters, and time itself \
seems to crack and slow down. A massive explosion occurs. The city outside \
vanishes, the walls dissolve, and all that remains is an endless void. \
You die.")

#Ending & Confirmation of code end
print("The End...")