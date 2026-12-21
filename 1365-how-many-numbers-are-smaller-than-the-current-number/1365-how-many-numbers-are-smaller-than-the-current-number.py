class Solution(object):
    def smallerNumbersThanCurrent(self, nums):
        
        a=len(nums)
        arr=[0]*a
        for i in range(0,a):
            count=0
            for j in range(0,a):
                
                if nums[i]>nums[j]  and i!=j:
                    count+=1
            arr[i]=count
        return arr

        