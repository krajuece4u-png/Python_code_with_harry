class employee:
    company="TCS"

    def __init__(self,name,salary,sex,company):
       self.name=name
       self.salary=salary
       self.sex=sex
       self.company = company

    def get_salary(self):
        return self.salary
    def get_info(self):
        print(f"Name of the employee is {self.name} with monthly salar {self.salary} and sex is {self.sex}")

e1 = employee("raju",2394,"Male","ACER") 
print(e1.get_salary())

e1.get_info()
print(e1.company)
print(employee.company)#Example of instance class
        
# Object introspection
print(dir(e1))