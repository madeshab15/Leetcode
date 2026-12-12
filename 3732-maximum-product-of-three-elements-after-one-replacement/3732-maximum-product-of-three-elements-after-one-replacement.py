class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort(key=abs,reverse=True)
        a=nums[0]
        b=nums[1]
        product=a*b
        if product<0:
            return product * -100000
        else:
            return product* 100000

        