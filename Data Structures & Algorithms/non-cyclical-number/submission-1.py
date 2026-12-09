class Solution:
    def isHappy(self, n: int) -> bool:
        s=set()
        while n!=1 and n not in s:
            s.add(n)
            su=0
            t=n
            while(t>0):
                su+=(t%10)**2
                t=t//10
            n=su
        return n==1    