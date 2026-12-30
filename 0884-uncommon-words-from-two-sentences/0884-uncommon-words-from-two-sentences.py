from collections import Counter
class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> list[str]:
        res=[]
        a=s1.split(" ")
        b=s2.split(" ")
        a.extend(b)
        c=Counter(a)
        for key,val in c.items():
            if val==1:
                res.append(key)
        return res
        