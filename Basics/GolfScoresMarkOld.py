##
# Golf scores counter
#
# @author: Mark Lou
# @course: ICS3UC
# @date: 28/3/25
##

#Setting the score to start at 0 and just creating a placeholder
overallScore = 0

#Setting "valid" to False for input validation
valid = False

#If valid is not set to True, this loop will never end
while not valid:
    try:
        #Asking user for input of number of holes
        holes = int(input("Number of holes to score: "))
        #Setting valid to True in order to stop the loop
        valid = True

    #This only runs if the user inputs a non number causing an error
    except:
        print("Please enter a valid number!")

#Everything inside this loop runs the number of times the variable "holes" is set to
for i in range(holes):

    #Setting valid back to False for another input validation
    valid = False

    #Loop that runs until "valid" is set to True
    while not valid:
        #Asking user for the score they got on each hole
        scores = input("Score on hole " + str(i + 1) + " (bogey, par, birdie, eagle): ").lower()

        #Adds one to the score if user inputted "bogey" and also sets "valid" to True to confirm it was a valid input
        if scores == "bogey":
            overallScore = overallScore + 1
            valid = True

        #Does nothing but set "valid" to True to confirm it was a valid input
        elif scores == "par":
            valid = True

        #Subtracts one from the score if the user inputted "birdie" and also sets "valid" to True to confirm it was a valid input
        elif scores == "birdie":
            overallScore = overallScore - 1
            valid = True

        #Subtracts two from the score if the user inputted "eagle" and also sets "valid" to True to confirm it was a valid input
        elif scores == "eagle":
            overallScore = overallScore - 2
            valid = True
        
        #Runs if input was not one of the four
        else:
            print("Please input either bogey, par, birdie, or eagle.")


#Runs if the score is greater than zero
if overallScore > 0:
    print("Your final score over " + str(holes) + " holes is " + str(overallScore) + " over par")
    
#Runs if the score is smaller than zero
elif overallScore < 0:
    
    #Sets the score to its absolute value to remove the negative symbol
    overallScore = abs(overallScore)
    print("Your final score over " + str(holes) + " holes is " + str(overallScore) + " under par")

#Runs if the score is equal to 0 (neither)
else:
    print("Your final score over " + str(holes) + " holes is 0 (par).") 