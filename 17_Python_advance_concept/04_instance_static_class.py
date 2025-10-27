class Employee:
    company = "TCS"
    def __init__(self,name,salary):
        self.name = name 
        self.salary = salary
    
#   This an instance method (default)
    def print_info(self):
        info = f"The name is {self.name} and the salary is {self.salary}"
        print(info)
    #Static method
    @staticmethod
    def sum(a,b):
        return a+b

    #Class Method
    @classmethod
    def print_com_cls(cls):
        print(cls.company)

    @classmethod
    def chnage_com_name(cls,new_com):
        cls.company = new_com

e1 = Employee("Sourabh",35000)
e2 = Employee("Ronisha",65205)

print(Employee.company)
print(e1.salary)
# print(Employee.name) This will through an error
e1.print_info()
e2.print_info()

print(e1.sum(3,5))
e1.print_com_cls()
e1.chnage_com_name("google")
e1.print_com_cls()
print(Employee.company)