class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        position={}
        for i,num in enumerate(nums):
            position[num]=i
        for old,new in operations:
            idx=position[old]
            nums[idx]=new
            position[new]=idx
            del position[old]
        return nums
        