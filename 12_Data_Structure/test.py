x = int(input("enter x: "))
y = int(input(  "enter y: "))
z = int(input(  "enter z: "))
n = int(input(  "enter n: "))
    
result = []

for i in range(x):
    for j in range(y):
        for k in range(z):
            if (i + j + k) != n:
                result.append([i, j, k])
print(result)