def caesar_cipher(words, shift): 
    result = ""
    for chars in words:
        
        x = ord(chars)
        
        #lowercase letters
        if 97 <= x <= 122: #all lowercase letters are between 97 and 122
            shifted = x + shift
            if shifted > 122:
                shifted = 97 + (shifted - 123)  # we need to wrap around in order to keep all input as letters
            result += chr(shifted)
        
        # uppercase letters
        elif 65 <= x <= 90: #all uppercase letters are between 65 and 90
            shifted = x + shift
            if shifted > 90:
                shifted = 65 + (shifted - 91)  # we need to wrap around the opposite way 
            result += chr(shifted)                                               

        else:
            result += chars # Here we are handling everything else that is not in those ranges like commas
                            # and other signs (!..etc)
    return result


print(caesar_cipher("abc", 3)) #Output:  "def"  
print(caesar_cipher("xyz", 2)) #Output:  "zab"  
print(caesar_cipher("Hello, World!", 5)) #Output:  "Mjqqt, Btwqi!"
        