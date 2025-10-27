# Write a program to find the largest number in a list.

list=[212,100,400,9,0,3,999]

result =list[0]
for a in range (1,len(list)):
    if (result<list[a]):
        result = list[a]
print(result)

