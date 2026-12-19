class Solution(object):
    def sumFourDivisors(self, nums):
        sumofdivisor={}
        sumo=[]
        for i in nums:
            count=0
            sumoffactor=0
            for j in range(1,int(i**0.5)+1):
                if i%j==0:
                    if j==i//j:
                        count+=1
                        sumoffactor+=j

                    else:
                        count+=2
                        sumoffactor+=j+(i//j)
            sumo.append(sumoffactor)
            sumofdivisor[i]=count
        total=0
        for i in range(len(nums)):
            if sumofdivisor[nums[i]]==4:
                total+=sumo[i]
        return total
        

                

        