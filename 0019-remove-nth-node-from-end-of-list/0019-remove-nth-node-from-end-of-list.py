# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeNthFromEnd(self, head, n):
        if head==None:
            return head
        

        prev=head
        
        curr=head
        for i in range(n):
            curr=curr.next
        if curr== None:
            return head.next

        while curr!=None:
            curr=curr.next
            prev=prev.next
        
        
        pre=head
        current=head

        while current!=prev:
            pre=current
            current=current.next
        pre.next=current.next

        return head
            
