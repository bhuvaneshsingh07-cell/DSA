class Solution(object):
    def findTheDifference(self, s, t):
        hashmaps={}
        for i in range(len(s)):
            hashmaps[s[i]]=hashmaps.get(s[i],0)+1
        hashmapt={}
        for i in range(len(t)):
            hashmapt[t[i]]=hashmapt.get(t[i],0)+1

        for key in hashmapt:
            if key not in hashmaps:
                return  key

            elif hashmapt[key] != hashmaps[key]:
               
                return key


