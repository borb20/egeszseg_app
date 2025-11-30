def bmi(suly, magassag):
    m = magassag / 100
    return suly / (m * m)

def bmr(suly, magassag, kor, neme):
    if neme == "F":
        return (10 * suly) + (6.25 * magassag) - (5 * kor) + 5
    else:
        return (10 * suly) + (6.25 * magassag) - (5 * kor) - 161

def idealis_testsuly(magassag, neme):
    neme = neme.upper()
    if neme == "F":
        return magassag - 100
    else:
        return magassag - 105