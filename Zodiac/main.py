from findBirthdate2 import findBirthdate
from determineZodiac2 import zodiac
from determineCompatibility import determineCompatibility

##
# Program that determines your zodiac compatibility with someone else based on your zodiac symbols
#
# @author: Mark Lou
# @course: ICS3UC
# @date: 2025/04/29
##


def main():
    #Using the findBirthdate function (explained in the file)
    month1, day1 = findBirthdate(1)
    month2, day2 = findBirthdate(2)

    #Using the zodiac function (explained in the file)
    sign1 = zodiac(month1, day1)
    sign2 = zodiac(month2, day2)

    #Results
    print("Person 1 is a " + sign1)
    print("Person 2 is a " + sign2)

    #Using the determineCompatibility function (explained in the file)
    compatible = determineCompatibility(sign1, sign2)

    #Informs them if they are compatible or not based on if its set to true or false from determineCompatibility
    if compatible:
        print("You are compatible!")
    else:
        print("You are not compatible.")

main()