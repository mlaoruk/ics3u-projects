#this is old and unused code due to month as a number
def zodiac(month, day):
    result = "Unknown"  #Default result and also if theres an misinput or whatever

    #All of this is pretty straightforward, just checks and sorts out the dates (month and day) into the respective zodiac symbols
    if (month == 3 and day >= 21) or (month == 4 and day <= 19):
        result = "Aries"
    elif (month == 4 and day >= 20 and day <= 30) or (month == 5 and day <= 20):
        result = "Taurus"
    elif (month == 5 and day >= 21 and day <= 31) or (month == 6 and day <= 21):
        result = "Gemini"
    elif (month == 6 and day >= 22 and day <= 30) or (month == 7 and day <= 22):
        result = "Cancer"
    elif (month == 7 and day >= 23 and day <= 31) or (month == 8 and day <= 22):
        result = "Leo"
    elif (month == 8 and day >= 23 and day <= 31) or (month == 9 and day <= 22):
        result = "Virgo"
    elif (month == 9 and day >= 23 and day <= 30) or (month == 10 and day <= 23):
        result = "Libra"
    elif (month == 10 and day >= 24 and day <= 31) or (month == 11 and day <= 21):
        result = "Scorpio"
    elif (month == 11 and day >= 22 and day <= 30) or (month == 12 and day <= 21):
        result = "Sagittarius"
    elif (month == 12 and day >= 22 and day <= 31) or (month == 1 and day <= 19):
        result = "Capricorn"
    elif (month == 1 and day >= 20 and day <= 31) or (month == 2 and day <= 18):
        result = "Aquarius"
    elif (month == 2 and day >= 19 and day <= 29) or (month == 3 and day <= 20):
        result = "Pisces"

    return result #Returns the zodiac