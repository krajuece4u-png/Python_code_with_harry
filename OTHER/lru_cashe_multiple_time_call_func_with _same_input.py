
from functools import lru_cache

@lru_cache(maxsize=None) 
def convert_unit(value, unit_type):
    print(f"Calculating for {value} {unit_type}...")  # To show when calculation happens
    if unit_type == "height":
        return value / 100     # cm to m
    elif unit_type == "weight":
        return value * 2.20462 # kg to lbs
    elif unit_type == "length":
        return value * 0.393701 # cm to inches
    else:
        return value


print(convert_unit(180, "height"))
print(convert_unit(70, "weight"))
print(convert_unit(180, "height"))
