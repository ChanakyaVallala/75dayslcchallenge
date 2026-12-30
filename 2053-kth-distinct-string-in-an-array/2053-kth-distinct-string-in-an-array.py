from collections import Counter
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        c=dict(Counter(arr))
        for key,val in c.items():
            if val==1:
                k-=1
            if k==0:
                return key
        return ""
        