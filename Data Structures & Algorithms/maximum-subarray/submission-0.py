class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        t=0
        mx=nums[0]
        for i in nums:
            if t<0:
                t=0
            t+=i
            if t>mx:
                mx=t

        return mx

        