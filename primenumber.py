def is_prime(num):
    if num <= 1:
        return False # return false since we know 1 is always a divisor
    
    for x in range(2 , num): #iterate over all numbers except for 1 and itself since we know num will 
                            #always be a divisor    
        if num % x == 0:    # if any number in between is a divisor then it is not a prime number
            return False 
    return True                        
        

print(is_prime(2))
print(is_prime(11))
print(is_prime(15))
print(is_prime(1))
print(is_prime(0))