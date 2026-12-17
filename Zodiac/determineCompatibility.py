def determineCompatibility(sign1, sign2):
    #I created a dictionary to determine which element the zodiac falls under
    elements = {
        "Aries": "Fire", "Leo": "Fire", "Sagittarius": "Fire",
        "Taurus": "Earth", "Virgo": "Earth", "Capricorn": "Earth",
        "Gemini": "Air", "Libra": "Air", "Aquarius": "Air",
        "Cancer": "Water", "Scorpio": "Water", "Pisces": "Water"
    }

    element1 = elements.get(sign1) #Gets the element for the first sign
    element2 = elements.get(sign2) #Gets the element for the second sign

    compatible = element1 == element2 #Boolean thingy, will return true if the two elements are the same, which means that the two are compatible

    return compatible #Returns true or false based on if element1 is the same as element2