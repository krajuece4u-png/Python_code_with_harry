
class animal:       #Parent class or super class
    location = "India"

    def __init__(self, name):
        self.name = name

    def speak(self):
        print("Generic sound of animal")

# a = animal("dog")
# a.speak()


# Example of inheritance
class dog(animal):
    def speak(self):
        super().speak() # we are using the speak function of the parent class
        print(f"sound of {self.name}")

a = dog("dog")
a.speak()
print(a.location)
print()








        