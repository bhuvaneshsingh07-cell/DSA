class Solution(object):
    def rotate(self, nums, k):
        limit=len(nums)
        duplicate=[0]*limit
       
        for i in  range(limit):
            newindex=(i+k)%limit
            
            
            duplicate[newindex]=nums[i]
            
            
        
        nums[:]=duplicate
        return nums                