# Write a Python program that:
#     1.Takes a number n as input.
#     2.Prints the FizzBuzz sequence from 1 to n
#         For numbers divisible by 3, print "Fizz"
#         For numbers divisible by 5, print "Buzz"
#         For numbers divisible by both 3 and 5, print "FizzBuzz"
#         Otherwise, print the number itself.



num = int(input("Enter a number : "))
result=[]

for i in range(1,num+1):
    if (i%3 ==0 and i%5 ==0):
        result.append("FizzBuzz")
    elif (i%5 ==0):
        result.append("Buzz")
    elif (i%3 ==0):
        result.append("Fizz")
    else:
        result.append(i)
        # pass

print(result)