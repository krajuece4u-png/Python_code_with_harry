# Python provides built-in and third-party modules.
# Example of built-in module
# List of all the built-in modules by python:- https://docs.python.org/3/py-modindex.html

import math
print(math.sqrt(36))

# Create your won module
import mymodule
mymodule.hello()

import requests
r = requests.get("https://www.google.com")
print(r.text)

