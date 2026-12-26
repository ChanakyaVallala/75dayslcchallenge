class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        d={}
        res=[]
        for i in bulbs:
            if i not in d:
                d[i]=0
            if i in d:
                if d[i]==0:
                    d[i]=1
                else:
                    d[i]=0
        for key,val in d.items():
            if val==1:
                res.append(key)
        res.sort()
        return res