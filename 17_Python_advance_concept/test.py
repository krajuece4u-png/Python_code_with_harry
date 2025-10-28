import re

def isMatch(self, s: str, p: str) -> bool:
    result = False
    pattern =  re.compile(r'a*')
    if s == p:
        result = True
    else:
        result = bool(pattern.fullmatch(s))
    
    print(result)

isMatch("a","aa","a*")