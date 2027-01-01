# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def swapNodes(self, head, k):
        first=head
        for i in range(0,k-1):
            first=first.next
        
        length=0
        curr=head
        while curr!=None:
            length+=1
            curr=curr.next

        second=head
        temp=first.next
        while temp!=None:
            temp=temp.next
            second=second.next
        first.val,second.val=second.val,first.val
        return head 
        
        