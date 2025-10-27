class animal:
    location ="India"

    def __init__(self,name):
        self.name = name

    def speak(self):
        print("Speaking now..../.")

class dog(animal):
    def speak(self):
        super().speak() # Calling the parent class method
        print("Woof!")

# a = animal("Dog")
# a.speak()
b=dog("Cat")
b.speak()
print(b.location)
print(b.name)

