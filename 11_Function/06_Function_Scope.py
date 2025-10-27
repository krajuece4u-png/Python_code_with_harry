# cal Scope (inside a function) – Variables declared inside a function are accessible only within that function.

# global Scope (accessible everywhere) – Variables declared outside any function can be used throughout the program.

def sum(a,b):
    #  a,b are local variable. you cann't aceess this outside the function
     c =a+b
     return c

print(sum(2,7))
d=7 # z is a global variable 
# print(c,a)  after returning the value function delete all the temp variable imediatly 