# Class: A class is blueprint or atemplate for creating objects. For example, that containes name, age, and father name.

# Object: An object is an instance that created from a class.Like Form which contain that data for Harry is an Object.(When the class is defined, only the description for the object is defined. Therefore, no memory or storage is allocated.)

class Employee:
    # Class Attribute
    company = "Google"
    def get_salary(self): # Self is manatory to use in each function isside class.
        return 25000
    
d = Employee() #Employee creation
print(d.get_salary())
print(d.company)
