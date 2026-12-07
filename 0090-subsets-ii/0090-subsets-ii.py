class Solution(object):
    def subsetsWithDup(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        def solve(nums,index,output,ans):
            if index>=len(nums):
                ans.append(output[:])
               
                return
            currentvalue=nums[index]
            #include kroga 
            output.append(currentvalue)
            solve(nums,index+1,output,ans)
            #Backtracking
            output.pop()
            #excluded
            while (index+1)<len(nums) and nums[index]==nums[index+1]:
                index+=1
            solve(nums,index+1,output,ans)
        index=0
        nums.sort()
        output=[]
        ans=[]
        
        
        solve(nums,index,output,ans)
        

        return ans

        
        