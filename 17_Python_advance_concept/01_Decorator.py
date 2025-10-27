# Decorater is a func that takes a function it create a new function inside it's body (wrapper) and return a new function.
def decorator(func):
    def wrapper():
        print("I am about to print hello")
        func()
        print("I have printed say_hello func")
    return wrapper

def say_hello():
    print("Hello!")

a = decorator(say_hello)
a()            