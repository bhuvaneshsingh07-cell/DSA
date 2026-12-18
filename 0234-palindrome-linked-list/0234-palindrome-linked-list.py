# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def isPalindrome(self, head):
        #   Middle 
        fast=head
        slow=head
        while fast!=None and fast.next!=None:
            fast=fast.next.next
            slow=slow.next
        
        if fast != None:
            slow = slow.next
        mid=slow
        #Reverse second half
        prev=None
        curr=mid
        while curr!=None:
            forward=curr.next
            curr.next=prev
            prev=curr
            curr=forward
        first=head
        second=prev
        #Compare both list 
        while first!=None and second!=None:
            if first.val!=second.val:
                return False
            else:
                first=first.next
                second=second.next
        return True

        