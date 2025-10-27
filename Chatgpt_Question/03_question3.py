
# Count how many times the letter "a" appears in "banana".

word = "banana"
# n=0
# for i in range (0,len(word)):
#     if(word[i]=="a"):
#         n=n+1
# print(n)

# alternative solution
print(word.count("a")) 
print(sum(1 for ch in word if ch == "a"))



