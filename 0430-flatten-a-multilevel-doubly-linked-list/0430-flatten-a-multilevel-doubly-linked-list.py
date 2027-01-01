"""
# Definition for a Node.
class Node(object):
    def __init__(self, val, prev, next, child):
        self.val = val
        self.prev = prev
        self.next = next
        self.child = child
"""

class Solution(object):
    def flatten(self, head):
        curr=head
        while curr!=None:
            if curr.child!=None:
                temp=curr.child
                while temp.next!=None:
                    temp=temp.next

                temp.next=curr.next
                if curr.next!=None:
                    curr.next.prev=temp
                curr.next=curr.child
                curr.child.prev=curr
                curr.child=None
            else:
                curr=curr.next
        return head 