#new version
def findBirthdate(person_number):
    print("Enter birthday for Person " + str(person_number) + " in format YYYY Month DD (full month name):")

    months = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December")
    valid = False
    while not valid: #Loops if the birthdate inputted is invalid
        date_input = input("Date: ")
        parts = date_input.split(" ") #Splits the numbers/text wherever there is a "/" symbol
        if len(parts) == 3: #If there are less or more than three parts, it will tell the user to use the format YYYY/MM/DD
            try: #If there is an error from the next three lines, this means that the user inputted a non-number character and it will tell user to enter numbers only
                year = int(parts[0]) #Just a placeholder thing, but I don't actually need to use the year for this assignment
                month = parts[1] #The month is the second part of the string after splitting
                month = month.capitalize() #Capitalizes the first letter of the month and also uncapitalizes the rest
                day = int(parts[2]) #The day is the third part of the string after splitting
                if month in months and 1 <= day <= 31: #Checks if birthdate inputted is a valid date
                    valid = True
                else:
                    print("Month must be in its full name and day must be 1-31.")
            except:
                print("Invalid input. Please enter numbers only.")
        else:
            print("Please use the format YYYY Month DD.")

    return month, day #Returns the month and day info