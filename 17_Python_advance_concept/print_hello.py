# It is foring test perpose only

class student:
    school_class = 10

    def __init__(self, name,roll,sex):
        self.name = name
        self.roll = roll
        self.sex = sex
    
    def printfun(self):
        print( f"Name of the student is {self.name} and roll is {self.roll} and sex {self.sex} and class is {student.school_class}")

raju = student("RAJU","ECE174005", "Male")


raju.printfun()
print("Hello World!")
