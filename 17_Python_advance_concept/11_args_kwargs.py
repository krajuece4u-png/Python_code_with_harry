# def math_sum(*args):
#     return sum(args)

# print(math_sum(1,34,2,1))


# def marks(**kwargs):
#     print(kwargs.keys())
#     print(kwargs.values())
#     for item in kwargs.keys():
#         print(f"The marks of {item} is {kwargs[item]} ")
#         # print({item}, {kwargs[item]})

# marks(raju=20,kaji=25)

def argkwargs(*args,**kwargs):
    print(args)
    print(kwargs)

argkwargs(1,2,3,4,raju=12,kaji=89,pl=12)


    

    



