# 3. Static & Class Methods
# Create a class MathUtils with:
# A @staticmethod called add(a, b) that returns a + b .
# A @classmethod called description(cls) that prints "This is a utility class for math operations."
# Call both methods without creating an object.


class MathUtils():
    def __init__(self): # Will add this latter
        pass

    @staticmethod
    def total(a,b):
        return a+b

    @classmethod
    def description(cls):
        print("This is a utility class for math operator")
    
print(MathUtils().total(2,5))
MathUtils().description()