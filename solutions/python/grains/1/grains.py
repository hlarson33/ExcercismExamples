def square(number):
    grains = 2 ** (number - 1)
    if number < 1 or number > 64:
        raise ValueError("square must be between 1 and 64")
    return grains
def total():
    total_grains = (2**64) -1 
    return total_grains
