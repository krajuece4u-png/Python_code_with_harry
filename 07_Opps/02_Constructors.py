class Employee:
    company = "Google"
    def __init__(self,name, salary,sex): # Constructor
        self.name = name
        self.saraly = salary
        self.sex = sex

    def get_salary(self):
        return self.saraly
    def get_info(self):
        return f"Employee Name is {self.name}. Salary is {self.saraly} and sex is {self.sex}"
    

a = Employee("Harry",25000,"Male")
b = Employee("Neha",25000,"Female")

print(a.get_salary())
print(a.company)
print(a.name)
print(a.get_info())
print(b.get_info())