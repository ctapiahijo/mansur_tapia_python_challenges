word = input()

def reverse_string(words):
    for character in words[::-1]: # we iterate over the characters starting from the last index 
        print(character, end = "") # we print each character on the same line
        
reverse_string(word)        