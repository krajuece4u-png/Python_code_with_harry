class employee:
    company="TCS"

    def __init__(self,name,salary,sex):
       self.name=name
       self.salary=salary
       self.sex=sex

    def get_salary(self):
        return self.salary
    def get_info(self):
        return(f"Name of the employee is {self.name} with monthly salar {self.salary} and sex is {self.sex}")

e1 = employee("raju",2394,"Male") 
print(e1.get_salary())

data = e1.get_info()
# e1.get_info()
        