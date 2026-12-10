class Solution:
    def reverse(self, x: int) -> int:
        k=0
        if x<0:
            k=1
        x=abs(x)
        c=0
        while x>0:
            c=(c*10)+x%10
            x//=10
        if k:
            c=-c
        if -(2**31)>c or c>(2**31)-1:
            return 0
        return c
        