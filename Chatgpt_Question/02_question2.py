# Print the multiplication table of a number entered by the user (up to 10).
num = int(input("Enter the value to check the multiplication table from 1 to 10 :"))
table = [num * i for i in range(1,11)]
print(table)