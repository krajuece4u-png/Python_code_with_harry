class employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        
    @property
    def first_name(self):
        return self.name.split(' ')[0]
    
    @first_name.setter
    def first_name(self,first):
            l = self.name.split(' ')
            new_name = f"{first} {l[1]}"
            self.name = new_name
            return new_name

e = employee("kaji raju",2201074)

# print(f"oringinal name is: {e.name}")
# # print(e.first_name())
# print(f"Updated name is: {e.set_first_name("jesmin")}")
# print(e.first_name())

print(e.first_name)
e.first_name = "sk"
print(e.name)