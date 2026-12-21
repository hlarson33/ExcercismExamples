def convert(number):
    text = ""
    if (number % 3) == 0:
        text += "Pling"
    if (number % 5) == 0:
        text += "Plang"
    if (number % 7) ==  0:
        text += "Plong"
    if (number % 3) and (number % 5) and (number % 7) != 0:
        text = str(number)
    return text
        
