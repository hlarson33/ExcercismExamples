def is_valid(isbn):
    clean_isbn = isbn.replace('-', '')
    isbn_sum = 0
    if len(clean_isbn) != 10:
        return False
        
    for i in range(10):
        char = clean_isbn[i]
        weight = 10 - i
        if i == 9 and char == 'X':
            isbn_sum += 10
        elif char.isdigit():
            isbn_sum += int(char) * weight
        else:
            return False
            
    return isbn_sum % 11 == 0

        
                
        
        
