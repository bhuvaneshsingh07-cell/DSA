class Solution(object):
    def checkPerfectNumber(self, num):
        """
        :type num: int
        :rtype: bool
        """
        
        sumofdiv=0
        for i in range(1,int(num**0.5)+1):
            if num%i==0:
                sumofdiv+=i
                if i != num // i:
                    sumofdiv+=num//i
        
        if sumofdiv-num==num:
            return True
        else:
            return False
