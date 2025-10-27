# Write a Python program that asks the user for a number.
#     If the number is divisible by 3, print "Fizz"
#     If it is divisible by 5, print "Buzz"
#     If it is divisible by both 3 and 5, print "FizzBuzz"
#     Otherwise, just print the number itself.

num = int(input("Enter a number : "))
if (num%3 ==0 and num%5 ==0):
    print("FizzBuzz")
elif (num%5 ==0):
    print("Buzz")
elif (num%3 ==0):
    print("Fizz")
else:
    print(num)





