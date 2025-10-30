# 8. *args and **kwargs

# Write a function sum_all(*args) that accepts any number of integers and returns their sum.

def sum_all(*args):
    return sum(args)

a = sum_all(1,2,34,5)
print(a)


# Write a function print_details(**kwargs) that prints key-value pairs passed as arguments, for example:

def print_details(**kwargs):
    print(f"{kwargs.keys()}:{kwargs.values()}")
    print(kwargs)

print_details(raju=23,kaji= 57 )