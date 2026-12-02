class Solution:
    def numberOfSpecialChars(self, word: str) -> int:
        count=0
        lower=set()
        upper=set()
        for ch in word:
            if ch.islower():
                lower.add(ch)
            elif ch.isupper():
                upper.add(ch)

        for ch in upper:
            if ch.lower() in lower:
                count+=1
            # elif 
            #     count+=1
            
        # if lower(ch)==upper(i):
        #     count+=1
        return count
        