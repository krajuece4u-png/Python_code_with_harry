class Solution:
    def lengthOfLongestSubstring(self, s):
        palindrom = []  
        sln = len(s)
        for i in range(sln):
            for j in range(i+1,sln+1):
                text= s[i:j]
                if text==text[::-1]:
                    palindrom.append(text)
        long_palindrom = max(palindrom, key=len, default=s[0])
        print(long_palindrom)
    
s=Solution()
sorted_array = s.lengthOfLongestSubstring("cbbd")
print(sorted_array)


class Solution:
    def longestPalindrome(self, s: str) -> str:
        palindrom = []  
        sln = len(s)

        for i in range(sln):
            for j in range(i + 1, sln + 1):
                text = s[i:j]
                if text == text[::-1]:
                    palindrom.append(text)

        long_palindrom = max(palindrom, key=len, default=s[0])
        return long_palindrom

