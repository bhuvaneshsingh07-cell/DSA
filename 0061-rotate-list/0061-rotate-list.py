# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def rotateRight(self, head, k):
        if head==None or head.next==  None:
            return head

        curr=head
        length=1
        while curr.next!=None:
            curr=curr.next
            length+=1
        k=(k%length)
        if k==0:
            return head
        step=length-k-1

        curr.next=head

       
        curr=head
        
        for i in range(step):
            curr=curr.next

        newhead=curr.next
        curr.next=None
        return newhead

