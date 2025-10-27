
s= {12,4,5,2,9,3}
print(s, type(s))
# print(s[2]) #TypeError: 'set' object is not subscriptable

s.add(34)
print(s)
s.remove(2)#removeelement if it is present in the set if not then throw error
print(s)
s.discard(87)# it remove the element if it is present in the set