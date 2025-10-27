class emp:
    company="TCS"
    
    def getSalary(self):
        return 34000
    

e1 = emp()
print(emp.company)
print(e1.getSalary())
print(emp.getSalary(e1))

emp2 = emp()
print(emp2.getSalary())

