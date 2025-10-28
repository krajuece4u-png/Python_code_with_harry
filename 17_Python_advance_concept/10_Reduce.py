from functools import reduce
number_list = [24,69,10,95,0,23,1]

def add(x,y):
    return x+y

reduce_num = reduce(add,number_list)
print(reduce_num)