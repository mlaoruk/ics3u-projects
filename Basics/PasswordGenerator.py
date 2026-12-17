import random

##
# Password Generator
#
# @author: Mark Lou
# @course: ICS3UC
# @date: 27/2/25
##

#Inputs
print("Let's make a password. Give me the following info:")
name = input("Name: ")
year = input("Year of birth: ")
day = input("Day of birth: ")
colour = input("Favourite color: ")
number = input("Favourite number: ")
country = input("Country: ")
postal = input("Postal code (6 dights, do not put a space): ")

#Changing variables
postal1 = postal.upper()
postal2 = (postal1[0:3])
postal3 = (postal1[3:6])
name1 = name.capitalize()
name2 = name[:3].capitalize()
name3 = name[1:].capitalize()
country1 = country[:3]
country2 = country[2].capitalize()
year1 = year[2:4]
colour1 = colour[::-1]

#Sets of words (for my random auto password #3 generator)
word1 = [postal1, postal2, postal3, year1]
word2 = [name1, name2, name3, colour1]
word3 = [country1, country2, day, number]

random1 = random.choice(word1)
random2 = random.choice(word2)
random3 = random.choice(word3)

#Generating password #1 (using tuple and a combining word)
tuple = (postal3, name2, country1)
between = number
password1 = between.join(tuple)

#Generating password #2 (regular)
password2 = name3 + colour1 + day + year1

#Generating password #3 (random generator)
password3 = random1 + random2 + random3

#Outputs
print("Password Suggestions:")
print("➼ " + password1)
print("➼ " + password2)
print("➼ " + password3)