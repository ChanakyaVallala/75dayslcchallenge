from collections import Counter
class Solution:
    def countWords(self, words1: list[str], words2: list[str]) -> int:
        res=0
        s1=set(words2)
        s2=set(words1)
        words1.extend(words2)
        c=Counter(words1)
        for key,val in c.items():
            if val==2 and key in s1 and key in s2:
                res+=1
        return res 
        