class Solution:
    def jump(self, nums: List[int]) -> int:
        c=0
        near=0
        mat=0
        for i in range(len(nums)-1):
            near=max(near,i+nums[i])
            if i==mat:
                c+=1
                mat=near
        return c