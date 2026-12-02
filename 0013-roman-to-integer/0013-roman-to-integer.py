class Solution:
    def romanToInt(self, s):
        prev = 0 
        total = 0 
        roman = {
            'I':1,
            'V':5,
            'X':10,
            'L':50,
            'C':100,
            'D':500,
            'M':1000
        }
        for ch in reversed(s):
            value = roman[ch] 
            if value < prev :
                total-=value
            elif value == prev:
                total= total+value
            else:
                total+=value
            prev = value 
        return total
