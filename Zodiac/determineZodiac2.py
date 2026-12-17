#new version
def zodiac(month, day):
    result = "Unknown"  #Default result and also if theres an misinput or whatever

    #All of this is pretty straightforward, just checks and sorts out the dates (month and day) into the respective zodiac symbols
    if (month == "March" and day >= 21) or (month == "April" and day <= 19):
        result = "Aries"
    elif (month == "April" and day >= 20 and day <= 30) or (month == "May" and day <= 20):
        result = "Taurus"
    elif (month == "May" and day >= 21 and day <= 31) or (month == "June" and day <= 21):
        result = "Gemini"
    elif (month == "June" and day >= 22 and day <= 30) or (month == "July" and day <= 22):
        result = "Cancer"
    elif (month == "July" and day >= 23 and day <= 31) or (month == "August" and day <= 22):
        result = "Leo"
    elif (month == "August" and day >= 23 and day <= 31) or (month == "September" and day <= 22):
        result = "Virgo"
    elif (month == "September" and day >= 23 and day <= 30) or (month == "October" and day <= 23):
        result = "Libra"
    elif (month == "October" and day >= 24 and day <= 31) or (month == "November" and day <= 21):
        result = "Scorpio"
    elif (month == "November" and day >= 22 and day <= 30) or (month == "December" and day <= 21):
        result = "Sagittarius"
    elif (month == "December" and day >= 22 and day <= 31) or (month == "January" and day <= 19):
        result = "Capricorn"
    elif (month == "January" and day >= 20 and day <= 31) or (month == "February" and day <= 18):
        result = "Aquarius"
    elif (month == "February" and day >= 19 and day <= 29) or (month == "March" and day <= 20):
        result = "Pisces"

    return result #Returns the zodiac