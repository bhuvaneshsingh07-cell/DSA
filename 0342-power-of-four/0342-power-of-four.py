class Solution(object):
    def isPowerOfFour(self, n):
        """
        :type n: int
        :rtype: bool
        """
        def solve(n):
            if n==1:
                return True
            if n<=0:
                return False
            if n%4!=0:
                return False
            ans=solve(n//4)
            return ans
        finalans=solve(n)
        return finalans
        