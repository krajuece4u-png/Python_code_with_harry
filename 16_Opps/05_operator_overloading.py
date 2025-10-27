class point:
    def __init__(self,x,y):
        self.x = x
        self.y = y

    def sum(self, p):
        return point((self.x + p.x),(self.y+p.y))
    
    def print_point(self):
        return(f"value of x is {self.x} and value of y is {self.y}")
    
    def __add__(self, p):
        return point((self.x + p.x),(self.y+p.y))

p1 = point(3,5)
p2 = point(5,2)

d = p1.sum(p2) #return a new point which is a sum of the p1 and p2  
c = p1 + p2  #this will call the __add__ method

# print(p1.sum(p2).x)
# print(d.print_point())
# print(d)
print(c.print_point())