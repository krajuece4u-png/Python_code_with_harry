class Employee:
    company = "Google"
    def __init__(self,name, salary,sex,company): # Constructor
        self.name = name
        self.saraly = salary
        self.sex = sex
        self.company = company

    def get_salary(self):
        return self.saraly
    def get_info(self):
        return f"Employee Name is {self.name}. Salary is {self.saraly} and sex is {self.sex}"
    

a = Employee("Harry",25000,"Male", "Amazon")

print(a.company) # This will print Amazon because instance variable has more priority than class variable 
print(Employee.company) # This will print Google because b instance does not have company variable so it will take from class variable

#Object Introspection
print(dir(a)) # It will print all the instance variables