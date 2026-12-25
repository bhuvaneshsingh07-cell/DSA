# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def oddEvenList(self, head):
        if head==None:
            return head
        if head.next==None:
            return head
        oddhead=head
        oddtail=head
        evenhead=head.next
        eventail=head.next
        while eventail!=None and eventail.next!=None:
            oddtail.next=eventail.next
            oddtail=eventail.next
            eventail.next=oddtail.next
            eventail=oddtail.next

        oddtail.next=evenhead
        return oddhead
