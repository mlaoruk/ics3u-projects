##
# Golf scores counter
#
# @author: Mark Lou
# @course: ICS3UC
# @date: 28/3/25
##
#Setting the scores to start at 0 and just creating a placeholder
overallScore1 = 0
overallScore2 = 0

#Setting "valid" to False for input validation
valid = False

#If valid is not set to True, this loop will never end
while not valid:
    try:
        # Asking user for input of number of holes
        holes = int(input("Number of holes to score: "))
        if holes > 0:  # Ensuring the number is positive
            valid = True
        else:
            print("Please enter a positive number!")
    except ValueError:
        print("Please enter a valid number!")

#Asking user for 2 names
name1 = input("Player 1 name: ").strip()
name2 = input("Player 2 name: ").strip()

#Everything inside this loop runs the number of times the variable "holes" is set to
for i in range(holes):

    #Setting valid variables back to False for another input validation
    valid1 = False
    valid2 = False

    #Loop that runs until a valid input is received for Player 1
    while not valid1:
        scores1 = input(name1 + " - Score on hole " + str(i + 1) + " (bogey, par, birdie, eagle): ").strip().lower()
        if scores1 in ["bogey", "par", "birdie", "eagle"]:
            if scores1 == "bogey":
                overallScore1 += 1
            elif scores1 == "birdie":
                overallScore1 -= 1
            elif scores1 == "eagle":
                overallScore1 -= 2
            valid1 = True  #Input set as valid
        else:
            print("Invalid input! Please enter bogey, par, birdie, or eagle.")

    #Loop that runs until a valid input is received for Player 2
    while not valid2:
        scores2 = input(name2 + " - Score on hole " + str(i + 1) + " (bogey, par, birdie, eagle): ").strip().lower()
        if scores2 in ["bogey", "par", "birdie", "eagle"]:
            if scores2 == "bogey":
                overallScore2 += 1
            elif scores2 == "birdie":
                overallScore2 -= 1
            elif scores2 == "eagle":
                overallScore2 -= 2
            valid2 = True  # Mark input as valid
        else:
            print("Invalid input! Please enter bogey, par, birdie, or eagle.")

#Displaying final scores
if overallScore1 > 0:
    print(name1 + ", your final score over " + str(holes) + " holes is " + str(overallScore1) + " over par")
elif overallScore1 < 0:
    print(name1 + ", your final score over " + str(holes) + " holes is " + str(abs(overallScore1)) + " under par")
else:
    print(name1 + ", your final score over " + str(holes) + " holes is 0 (par).")

if overallScore2 > 0:
    print(name2 + ", your final score over " + str(holes) + " holes is " + str(overallScore2) + " over par")
elif overallScore2 < 0:
    print(name2 + ", your final score over " + str(holes) + " holes is " + str(abs(overallScore2)) + " under par")
else:
    print(name2 + ", your final score over " + str(holes) + " holes is 0 (par).")

#Congrats messages
if overallScore1 < overallScore2:
    print("Congrats " + name1 + "! You won!")
elif overallScore2 < overallScore1:
    print("Congrats " + name2 + "! You won!")
else:
    print("GG! You both tied at " + str(overallScore1) + " points!")