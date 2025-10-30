# 6. map(), filter(), and reduce()
# Use map() to convert [1, 2, 3, 4, 5] into their cubes.

# my_list = [1, 2, 3, 4, 5]

# def sqpnm(x):
#     return x**3

# cubslist =map(sqpnm,my_list) 
# print(list(cubslist))


# # Use filter() to get only even numbers from [10, 11, 12, 13, 14] .
# num_list = [10, 11, 12, 13, 14]

# def evenfun(x):
#     if x%2==0:
#         return x
    
# evenum_list = filter(evenfun, num_list)
# print(list(evenum_list))


# Use reduce() from functools to find the product of all elements in [1, 2,3, 4] .
from functools import reduce

numlist = [1, 2,3, 4,1]

def product_fun(x,y):
    return x+y
total = reduce(product_fun, numlist)

print(total)
