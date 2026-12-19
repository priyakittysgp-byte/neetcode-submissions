class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
      sol=[]
      sorted_nums = sorted(nums)
      for i in range(0, len(sorted_nums)-2):
          if sorted_nums[i]>0:
              break
          if i>0 and sorted_nums[i]==sorted_nums[i-1]:
              continue
          target = -sorted_nums[i]
          l=i+1
          r=len(sorted_nums)-1
          while l<r:
                    sum = sorted_nums[l]+sorted_nums[r]
                    if sum==target:
                     sol.append([sorted_nums[i],sorted_nums[l],sorted_nums[r]])
                     while l<r and sorted_nums[l] == sorted_nums[l + 1]:
                         l += 1
                     l+=1
                     r-=1
                    elif sum>target:
                        r-=1
                    else:
                        l+=1
          
      return sol