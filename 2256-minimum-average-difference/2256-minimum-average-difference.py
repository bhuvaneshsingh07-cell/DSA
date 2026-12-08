class Solution(object):
    def minimumAverageDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        leftsum=[]
        leftsum.append(nums[0])
        for i in range(1,len(nums)):
            a=nums[i]+leftsum[i-1]
            
            
            leftsum.append(a)

        n=len(nums)
        rightsum=[0]*n
        rightsum[n-1]=nums[n-1]
        for j in range(n-2,-1,-1):
            rightsum[j]=rightsum[j+1]+nums[j]
        
        rightsum.pop(0)
        rightsum.append(0)
        Min=float('inf')
        minindex=0
        diff=0
        
        for i in range(len(nums)):
            leftavg=leftsum[i]//(i+1)
            if i==n-1:
                rightavg=0
            else:
                rightavg=rightsum[i]//(n-i-1)
            diff=abs(leftavg-rightavg)
            if Min>diff:

                Min=diff
                minindex=i
        return minindex

