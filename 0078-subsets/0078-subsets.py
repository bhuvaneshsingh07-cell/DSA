class Solution(object):
    def subsets(self, nums):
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
            solve(nums,index+1,output,ans)
        index=0
        output=[]
        ans=[]
        solve(nums,index,output,ans)
        return ans

        