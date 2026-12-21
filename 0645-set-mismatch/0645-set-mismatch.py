class Solution(object):
    def findErrorNums(self, nums):
        
        ans=[0,0]
        hashmap={}
        for i in nums:
            hashmap[i]=hashmap.get(i,0)+1
        ans[0]= max(hashmap, key=hashmap.get)
        count=1
        
        for i in range(0,len(nums)):
            if count not in nums:
                ans[1]=count
                break
            count+=1

                
            
        ans[1]=count

        return ans
