class Solution(object):
    def plusOne(self, digits):
        str1="".join(map(str,digits))
        addone=int(str1)+1
        addone=str(addone)
        n=len(addone)
        ans=[0]*n
       
        for i in range(len(addone)):
            ans[i]=int(addone[i])
        return ans
