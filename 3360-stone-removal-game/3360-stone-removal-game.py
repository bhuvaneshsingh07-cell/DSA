class Solution(object):
    def canAliceWin(self, n):
        """
        :type n: int
        :rtype: bool
        """
        alice=True
        h=10
        while n>=h:
            n-=h
            h-=1
            alice=not alice
        return not alice 