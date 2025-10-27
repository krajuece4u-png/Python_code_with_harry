# Write a function is_palindrome(word) that checks if a word is a palindrome Example: "madam" → True

word = input("Enter any word to check this palindrome or not : ")

def is_palindrome(word):
    index=len(word)
    i = index//2
    for n in range(0,i):
        if (word[n]!=word[index-1-n]):
            return False
    return True

# print(f"\"{word}\" -> {word == word[::-1]}")
print(f"\"{word}\" -> {is_palindrome(word)}")
