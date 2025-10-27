class Solution:
    def myAtoi(self, s: str) -> int:
        s = s.strip()
        if not s:
            return 0

        sign = 1
        i = 0 
        result = 0

        # check the sign
        if s[0] in ['-','+']:
            if s[0]== '-':
                sign = -1
                i += 1

            

        # convert the s to digit
        while i<len(s) and s[i].isdigit():
            result = result*10 + int(s[i])
            i += 1

        result = result*sign

        if result < -2**31:
            result = -2**31
        if result>(2**31)-1:
            result = (2**31)-1
        return result


        
        