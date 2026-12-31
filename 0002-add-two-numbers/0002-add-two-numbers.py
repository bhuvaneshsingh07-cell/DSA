# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def addTwoNumbers(self, l1, l2):

        carry=0
        anslist=ListNode(-1)
        anstail=anslist
        while l1 !=None or l2!=None or carry!=0:
            sumo=0
            if l1!=None:
                sumo=sumo+l1.val
                l1=l1.next
            if l2!=None:
                sumo=sumo+l2.val
                l2=l2.next
            sumo=sumo+carry
            value=sumo%10
            
            carry=sumo/10
            newnode=ListNode(value)
            anstail.next=newnode
            anstail=newnode
        
        anslist=anslist.next
        return anslist 

