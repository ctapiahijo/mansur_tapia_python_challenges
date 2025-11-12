def count_word(text):
    
    map = {}
    words_list = []
    word = ""
    
       #.split () 
    for char in text: #iterate over the text
        if char == "." or char == "," or char == "!" or char == "?" or char == ";" or char == ":":
            continue
        elif char == " ": # when we encounter a blank space we assume that the word has ended.
            if word: # we need to make sure that we do not encounter another empty space in the beginning of the next word
                words_list.append(word) # Now that we have the word can now append it to the list
                word = "" # after appending we can reset the word variable to empty waiting for another word
        else:
            word += char 
            
    if word:
        words_list.append(word)
    #.lower()
    for w in words_list: # Iterate over the whole list
        lower_word = "" # get a variable redy to hold the lowercase characters
        for c in w:  # convert each character to lowercase manually
            if 'A' <= c <= 'Z':
                lower_word += chr(ord(c) + 32)  # uppercase to lowercase
            else:
                lower_word += c # already lowercase
        
        if lower_word in map: # iterate over the map (dictionary)
            map[lower_word] += 1 #if it is in the dictionary the add 1 to it as the value
        else:
            map[lower_word] = 1 # if it is not in the dictionary then add 1 to it to give it a value
    
    return map #return the dictionary          
        
                
print(count_word("hello, hello, hello"))        
        