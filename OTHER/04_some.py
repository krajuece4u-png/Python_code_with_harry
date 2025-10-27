# import random

# print(" Rolling the dice...")
# print("You got:", random.randint(1, 100))


# word = input("Enter a word: ")
# print("Reversed:", word[::-1])

# for i in range(1, 6):
#     print(" "*(5-i) + "*"*(2*i-1))
# for i in range(1,6):
#     print(" "*(5-i) + "*"*(2*i-1))

# user = input("Hi! How are you? ")
# if "good" in user.lower():
#     print("That's awesome! 😃")
# else:
#     print("Hope your day gets better! 🌸")

# import time, sys

# spinner = ['|', '/', '-', '\\']
# for i in range(20):
#     sys.stdout.write("\r" + spinner[i % len(spinner)] + " Loading...")
#     sys.stdout.flush()
#     time.sleep(0.2)



# import time
# import os

# width = 10
# pos = 0
# direction = 1

# for i in range(100):
#     os.system('cls' if os.name == 'nt' else 'clear')  # clear screen
#     print(" " * pos + "❤️")
#     pos += direction
#     if pos == 0 or pos == width:
#         direction *= -1
#     time.sleep(0.05)