# Write a decorator logger that prints "Function is being called" before the function runs. Use it to decorate a function say_hello() that prints "Hello!" .

# def logger(func):
#     def wrapper():  
#         print("function is being called")
#         func()
#     return wrapper


# @logger
# def say_hello():
#     print("Hello World!")

# say_hello()



# Write a decorator timer that calculates how long a function takes to execute. Test it with a function that sums numbers from 1 to 1,000,000.

from time import time
from decimal import    Decimal

def logger(func):
    def wrapper(n):
        time1 = time()
        func(n)
        time2 = time()
        ex_time = time2-time1
        print(Decimal(ex_time))
    return wrapper

@logger
def sumn(n):
    total =0
    for i in range(1,n+1):
        total +=i
    print(total)

sumn(100000)