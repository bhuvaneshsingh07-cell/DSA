class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        count=[]
        for i in range(len(nums)):
            if nums[i]==0:
                count.append(i)
        count.append(len(nums))
        one = len(count)-1
        two = len(count)-2
        
        Max=abs(0-count[0])
        while two>=0 and one>=0:
            onesmax=count[one] - count[two]-1
            if onesmax>Max:
                Max=onesmax
            two-=1
            one-=1
        
        return Max
