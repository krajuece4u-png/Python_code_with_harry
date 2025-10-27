# Write a program to generate the first 10 Fibonacci numbers.

# def fib(n):
#     if(n==0 or n==1):
#         return n
#     return fib(n-1)+fib(n-2)

# print(fib(10))

table = [0,1]
for i in range (2,10):
    table.append(table[i-1]+table[i-2])

print(table)