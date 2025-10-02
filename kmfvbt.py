class Solution(object):
    def findFinalValue(self, nums, original):
        
      nums.sort()

      while original in nums:
         original = original * 2
    
      return original

