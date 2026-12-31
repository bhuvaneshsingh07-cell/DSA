# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution(object):
    def detectCycle(self, head):
        slow=head
        fast= head
        check=False
        
        while fast!=None and fast.next!=None:
            fast=fast.next.next
            slow=slow.next
            if slow==fast:
                check=True
                break

        if check==False:
            return None
        slow=head
        while   fast!= slow :
            fast=fast.next
            slow=slow.next
        return slow

        