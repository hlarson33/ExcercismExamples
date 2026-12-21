def steps(number):
    if number < 1:
        raise ValueError("Only positive integers are allowed")
    total = 0
    while number != 1:
        if (number % 2) > 0:
            number = (number * 3) + 1
        else:
            number = number // 2
        total+=1
    return total
