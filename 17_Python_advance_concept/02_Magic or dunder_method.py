class Employee:
    company = "TCS"
    def __init__(self,name,salary):
        self.name = name 
        self.salary = salary
    
    def __str__(self):
        return f"The name is {self.name} and the salary is {self.salary}"
    
    def __repr__(self):
        return f" name: {self.name} \n salary is: {self.salary}"
    
    def __len__(self):
        return len(self.name)
    

e = Employee("Ritu",70000)
print(e.name,"\n",e.salary)

print(str(e))
print("\n debug mode is on: \n", repr(e))
print(len(e))