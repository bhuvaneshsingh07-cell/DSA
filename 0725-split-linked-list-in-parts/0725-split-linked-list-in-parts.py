# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def splitListToParts(self, head, k):
        ans= [ListNode() for i in range(k)]
     
        length=0
        curr=head
        while curr!=None:
            length+=1
            curr=curr.next
        basesize=length/k
        extranode=length%k


        curr=head
        prev=None
        for part in range(k):
            if curr==None:
                ans[part]=curr
                continue


            ans[part]=curr
            width=basesize+(1 if extranode > 0 else 0)
            extranode-=1
            for i in range(width):
                prev=curr
                curr=curr.next
            prev.next=None
            prev=None
        return ans

            
            



