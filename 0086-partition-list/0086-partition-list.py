# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def partition(self, head, x):
        smallerlist=ListNode(-1)
        smallertail=smallerlist
        greaterlist=ListNode(-1)
        greatertail=greaterlist

        curr=head
        while curr!=None:
            if curr.val<x:
                
                forward=curr.next
                curr.next=None
                smallertail.next=curr
                smallertail=curr
                curr=forward


            else:
               
                forward=curr.next
                curr.next=None
                greatertail.next=curr
                greatertail=curr
                curr=forward
        greatertail.next=None
    
        smallertail.next=greaterlist.next
        smallerlist=smallerlist.next
        return smallerlist 
