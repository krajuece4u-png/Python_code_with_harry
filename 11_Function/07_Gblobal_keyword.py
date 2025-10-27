# This allows functions to change global variables, but excessive use of global is discouraged as it can make debugging harder.


def sum(a,b):
    c=a+b
    global z # This will change the global variable z and not create a local var
    z =0
    return c

z = 10
print(z)
print(sum(2,5))
print(z)


