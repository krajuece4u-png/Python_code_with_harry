# Create a class Employee with a private attribute _salary .
# Use @property to define a getter for salary.
# Use @salary.setter to prevent setting negative values (print a warning instead).
# Create an object and test by setting positive and negative salaries.

class Employee():
    def __init__(self,salary):
        self.salary = salary

    @property
    def salary_am(self):
        return self.salary
    
    @salary_am.setter
    def salary_am(self,newsalry):
        if newsalry<0:
            print("warning: negetiv value is not allowed")
        else:
            self.salary =newsalry

e = Employee(20000)
print(e.salary_am)
e.salary_am = 5
print(e.salary_am)

    
