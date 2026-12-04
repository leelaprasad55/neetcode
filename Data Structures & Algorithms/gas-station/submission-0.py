class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        t=0
        tan=0
        s=0
        for i in range(len(gas)):
            d=gas[i]-cost[i]
            t+=d
            tan+=d
            if tan<0:
                s=i+1
                tan=0
        if t<0:
            return -1
        return s
