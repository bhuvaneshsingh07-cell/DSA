class Solution(object):
    def combinationSum3(self, k, n):
        """
        :type k: int
        :type n: int
        :rtype: List[List[int]]
        """
        def solve(number,n,k,index,ans,finalans,count):
            if count>k:
                return
            if n==0 and count==k:
                finalans.append(ans[:])
                return 
            if n<0:
                return 
            if index>=len(number):
                return 
            #Included
            curr=number[index]
            ans.append(curr)
            solve(number,n-curr,k,index+1,ans,finalans,count+1)
            #Backtracking to get empty list for another combination
            ans.pop()
            #Exculded
            while index+1<len(number) and number[index]==number[index+1]:
                index+=1
            solve(number,n,k,index+1,ans,finalans,count)
        index=0
        count=0
        number=[1,2,3,4,5,6,7,8,9]
        ans=[]
        finalans=[]
        solve(number,n,k,index,ans,finalans,count)
        return finalans
        
        
        