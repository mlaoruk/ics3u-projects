#this is old and unused code due to month as a number
def findBirthdate(person_number):
    print("Enter birthday for Person " + str(person_number) + " in format YYYY/MM/DD:")

    valid = False
    while not valid: #Loops if the birthdate inputted is invalid
        date_input = input("Date: ")
        parts = date_input.split("/") #Splits the numbers/text wherever there is a "/" symbol
        if len(parts) == 3: #If there are less or more than three parts, it will tell the user to use the format YYYY/MM/DD
            try: #If there is an error from the next three lines, this means that the user inputted a non-number character and it will tell user to enter numbers only
                year = int(parts[0]) #Just a placeholder thing, but I don't actually need to use the year for this assignment
                month = int(parts[1]) #The month is the second part of the string after splitting
                day = int(parts[2]) #The day is the third part of the string after splitting
                if 1 <= month <= 12 and 1 <= day <= 31: #Checks if birthdate inputted is a valid date
                    valid = True
                else:
                    print("Month must be 1-12 and day must be 1-31.")
            except:
                print("Invalid input. Please enter numbers only.")
        else:
            print("Please use the format YYYY/MM/DD.")

    return month, day #Returns the month and day info