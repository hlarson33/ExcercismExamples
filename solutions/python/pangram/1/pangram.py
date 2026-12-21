def is_pangram(sentence):
    sentence = sentence.lower()
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    missing_letter = 0
    for letter in alphabet:
        if letter not in sentence:
            missing_letter += 1
    if missing_letter != 0:
        return False
    else:
        return True
        