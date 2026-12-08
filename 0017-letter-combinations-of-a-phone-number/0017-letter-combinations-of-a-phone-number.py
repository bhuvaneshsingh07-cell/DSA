class Solution(object):
    def letterCombinations(self, digits):
        """
        :type digits: str
        :rtype: List[str]
        """
        mapping=["","","abc","def","ghi","jkl","mno","pqrs","tuv","wxyz"]
        output=""
        index=0
        ans=[]
        
        
        def solve(mapping,index,digits,output,ans):
            if len(digits)<=index:
                ans.append(output[:])
                return
            integer=int(digits[index])            
            stringofinteger=mapping[integer]
            for i in stringofinteger:
                output+=i
                solve(mapping,index+1,digits,output,ans)
                #Backtraking to get empty output for next call
                output=output[:-1]
        solve(mapping,index,digits,output,ans)
        return ans


            

