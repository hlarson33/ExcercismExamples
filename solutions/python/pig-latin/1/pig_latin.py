def translate(text):

    def translate_word(word):

        if word.startswith(("a", "e", "i", "o", "u", "xr", "yt")):
            return word + "ay"

        i = 0

        while i < len(word):

            if word[i:i+2] == "qu":
                i += 2
                return word[i:] + word[:i] + "ay"

            elif word[i] == "y" and i > 0:
                return word[i:] + word[:i] + "ay"

            elif word[i] in "aeiou":
                return word[i:] + word[:i] + "ay"

            i += 1

    words = text.split()

    translated = []

    for word in words:
        translated.append(translate_word(word))

    return " ".join(translated)