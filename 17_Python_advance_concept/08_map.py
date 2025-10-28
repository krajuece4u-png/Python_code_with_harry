number = [1, 2, 3, 4, 5]

def square(a):
    return a * a

square_numbers = map(square, number)
print(list(square_numbers))
