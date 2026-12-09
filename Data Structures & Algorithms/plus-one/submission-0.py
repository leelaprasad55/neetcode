class Solution:
    def plusOne(self, d: List[int]) -> List[int]:
        s=""
        for i in d:
            s+=str(i)
        s=int(s)+1
        l=list(map(int,str(s)))
        return l