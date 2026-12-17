import random
import time

##
# Madlibs
#
# @author: Mark Lou
# @course: ICS3UC
# @date: 21/2/25
##

# Random
animal = ["dog", "cat", "bear", "shark", "pig", "Midea WHD-113FSS1 Double Door \
Mini Fridge with Freezer for Bedroom Office with Adjustable Legs Removable \
Glass Shelves Compact Refrigerator, 3.1 cu ft, Stainless Steel",
"Cordless Vacuum Cleaner, 550W 45Kpa 70 Mins Stick Vacuum, Cordless Vacuums \
with Wall-Mount Charging, Vacuum Cleaners with Aroma Tablet,1.8L Dust Cup"]
randomanimal = random.choice(animal)

# Get all my inputs
name = input("What is your name? ")
verb = input("Choose an action verb that ends in -ing: ")
adjective = input("Choose any adjective: ")
number = input("How old are you? ")
noun = input("Choose a noun: ")
emotion = input("How are you feeling? ")
weapon = input("Choose a weapon: ")
Time = input("What time of day is it? ")
action = input("Choose an action word (past tense): ")
phrase = input("What is a phrase that you say a lot? ")

# Tell my story
print("Once upon a time, there was a " + number + " year old named " + name + 
" who was on a camping trip by himself. " + name + " " + verb + 
" through a deep " + adjective + 
" forest in the middle of nowhere after wandering away from the campsite." +
" Suddenly, a " + noun + " dressed up as a " + randomanimal + " came " + verb + 
" right back at them and made " + name + " feel " + emotion + ". " + name + 
" then remembered that they had a " + weapon + 
" in their left pocket, so they finished the " + noun + " off with the " + 
weapon + ", celebrated, danced, and called it a " + Time + "...")
time.sleep(3)
print("...")
time.sleep(3)
print("...")
time.sleep(3)
print("...")
time.sleep(3)
print("But wait... oh no! The " + noun + " unexpectedly came back to life! " 
+ name + " thought they had killed the " + noun + " with the " + weapon + 
", but somehow, the " + noun + " suddenly " + action + " right back up! " + 
name + " was shocked at the sight of the " + noun + " covered in " + 
adjective + " blood, and panicked. " + name + " ultimately had enough, said '" +
phrase + "' and " + action + " away. Unfortunately for " + name + ", the " + 
noun + " chased them down, and " + name + 
" started to run out of breath. It looked like the end, but " + name + 
" suddenly had another great idea. " + name + " quickly pulled out the " + 
weapon + " again and this time, shoved it down the " + noun + "'s throat. The " 
+ noun + " exploded into pieces which hit " + name + 
", except the pieces were coated in acid and uranium, killing " + name + "...")
time.sleep(1)
print("THE END")