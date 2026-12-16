class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
                   pre,pos=1,1
                   output=[1]*len(nums)
                   for i in range(len(nums)):
                       output[i]=pre
                       pre=pre*nums[i]
                   for i in range(len(nums)-1,-1,-1):
                       output[i]=output[i]*pos
                       pos=pos*nums[i]
                   return output