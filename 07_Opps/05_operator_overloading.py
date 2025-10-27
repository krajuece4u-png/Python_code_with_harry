class point:

    def __init__(self,x,y):
        self.x = x
        self.y = y

    def add(self,p):
        return point(self.x+p.x, self.y +p.y)
    
    def print_point(self):
        print(f"The new point's X value is {self.x} and y is {self.y}")

    def __add__(self,p):
        return point(self.x+p.x, self.y +p.y)

p1= point(2,7)
p2= point(8,6)

# p =p1.add(p2) # return a new point which is sum of p1 and p2
p = p1+p2 #we over loaded the + oparetor by using __add__ function

p.print_point()
