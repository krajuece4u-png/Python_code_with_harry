
def isGreterthan9(x):
    if x>9:
        return True
    else:
        return False
    
number_list = [3,8,9,10,44,2,10,11,3,8,19]

filter_number = filter(isGreterthan9,number_list)
print(list(filter_number))
    