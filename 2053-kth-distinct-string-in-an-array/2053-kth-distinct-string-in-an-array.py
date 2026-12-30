class Solution(object):
    def kthDistinct(self, arr, k):
        hashmap={}
       
        for i in arr:
            hashmap[i]=hashmap.get(i,0)+1
        count=0
        for i in arr:
            if hashmap[i]==1:
                count+=1
                if count==k:
                    return i
        return ""