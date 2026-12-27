class Solution:
    def replaceDigits(self, s: str) -> str:
        temp=[]
        f=0
        for i in s:
            temp.append(i)
        for i in range(len(temp)):
            if f==0:
                f=1
            else:
                a=ord(temp[i-1])+int(temp[i])
                temp[i]=chr(a)
                f=0
        return "".join(temp)
                
        