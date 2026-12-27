# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def mergeNodes(self, head):
        checknode=head.next
        ansnode=head
        while checknode!=None:
            sumo=0
            while checknode.val!=0:
                sumo+=checknode.val
                checknode=checknode.next
            ansnode.val=sumo
            ansnode.next=checknode.next
            checknode=checknode.next
            ansnode=ansnode.next
        return head