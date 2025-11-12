def find_max(my_list_):
    if not my_list_: #if the list is empty just return None
        return None
    
    max_value = my_list_[0] #first number from the list for comparison
    for i in range(len(my_list_) - 1): #iterate over the list's size - 1 in order to avoid out of bounds evaluation
        if my_list_[i + 1] > max_value: #i + 1 is the next number compared to the current number being evaluated 
            max_value = my_list_[i + 1] # if the next number is larger then we override max_value's value.
    return max_value            
        
    
print(find_max([4, 9, 1, 17, 2]))
print(find_max([-5, -9, -2, -12]))
print(find_max([42]))
print(find_max([]))