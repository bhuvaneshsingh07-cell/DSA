class Solution(object):
    def combinationSum2(self, candidates, target):
        """
        :type candidates: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        def solve(candidates,target,index,ans,finalans):
            if target==0:
                finalans.append(ans[:])
                return 
            if target<0:
                return 
            if index>=len(candidates):
                return 
            #Included
            curr=candidates[index]
            ans.append(curr)
            solve(candidates,target-curr,index+1,ans,finalans)
            #Backtracking to get empty list for another combination
            ans.pop()
            #Exculded
            while index+1<len(candidates) and candidates[index]==candidates[index+1]:
                index+=1
            solve(candidates,target,index+1,ans,finalans)
        index=0
        candidates.sort()
        ans=[]
        finalans=[]
        solve(candidates,target,index,ans,finalans)
        return finalans
        
        