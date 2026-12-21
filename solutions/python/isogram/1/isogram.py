def is_isogram(phrase):
    phrase = phrase.lower()
    alphabet = 'qwertyuiopasdfghjklzxcvbnm'
    characters = list(phrase)
    for letter in alphabet:
        sum = 0
        for i in characters:
            if letter == i:
                sum += 1
            if sum > 1:
                return False
    return True
            
