def is_palindrome(word):
    word_lowercase = ""
    reversed_word_lowercase = ""
    
    #lower()
    for x in word: #iterate over the input
        if x == " ": continue #exclude white spaces
        
        x_num = ord(x) #get the number from the ascii table
        
        if x_num >= 48 and x_num <= 57: #handling number input
            x_letter = chr(x_num + 64) ##getting the number to be lowercase equivalent  and convert to letter
            word_lowercase += x_letter #add it to the final result
        
        elif x_num > 96: #check if the word is already a lowercase
             x_letter = chr(x_num) #convert to letter
             word_lowercase += x_letter #add it to the final result
        
        else:     
            x_letter = chr(x_num + 32) #add 32 to the number to get lowercase and convert to letter
            word_lowercase += x_letter #add to the final result
    
    #reverse lowercase result
    for x in word_lowercase[::-1]:
        reversed_word_lowercase += x
    #compare words
    if word_lowercase == reversed_word_lowercase:
        return True
    else:
        return False
    
    
    

print(is_palindrome("racecar"))
print(is_palindrome("hello"))
print(is_palindrome("A man a plan a canal Panama"))
     
        