# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseKGroup(self, head, k):
        length=0
        curr=head
        while curr!= None:
            length+=1
            curr=curr.next
        if length<k:
            return head 
        prev=None
        curr=head
       
        for i in range(k):
            forward=curr.next
            curr.next=prev
            prev=curr
            curr=forward
        reversehead= self.reverseKGroup(curr, k)
        head.next=reversehead
        return prev
        
        