# cstrings are used to document functions, classes, and modules. In Python, they are written in triple quotes. They are accessible using the __doc__ attribute.

def sum(a,b):
    '''This function takes two input and return the sum of that'''
    return a+b

print(sum.__doc__, sum(3,4))