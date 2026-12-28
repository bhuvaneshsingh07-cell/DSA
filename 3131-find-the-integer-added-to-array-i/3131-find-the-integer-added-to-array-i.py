class Solution(object):
    def addedInteger(self, nums1, nums2):
        nums2.sort()
        nums1.sort()
        ans=nums2[-1]-nums1[-1]
        return ans