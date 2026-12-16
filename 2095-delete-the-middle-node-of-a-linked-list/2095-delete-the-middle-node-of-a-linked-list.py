# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:
        count=0
        current=head
        while current is not None:
            count+=1
            current=current.next
        if head is None or head.next is None:
            return None
        counttwo=0
        cal=count//2
        current=head
        prev=head
        current=head.next
        while current is not None:
            if counttwo==cal-1:
                prev.next=current.next
                break
            prev=current
            current=current.next
            counttwo+=1
        return head