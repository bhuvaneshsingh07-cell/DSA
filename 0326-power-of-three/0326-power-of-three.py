class Solution(object):
    def isPowerOfThree(self, n):
        """
        :type n: int
        :rtype: bool
        """
        def solve(n):
            
            if n==1:
                return True
            
            if n <=0 :
                return False
            if n%3!=0:
                return False

            ans=solve(n//3)
            return ans
            
        ans=solve(n)
        return ans
            