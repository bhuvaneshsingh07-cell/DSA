# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution(object):
    def getIntersectionNode(self, headA, headB):
        if headA ==None and headB==None:
            return None 
        alist=headA
        blist=headB
        while alist!=None and blist!=None:
            alist=alist.next
            blist=blist.next
        if alist==None:
            adiffer=0
            while blist!=None:
                adiffer+=1

                blist=blist.next
            while adiffer!=0:
                adiffer-=1
                headB=headB.next
                
        else:
            bdiffer=0
            while alist!=None:
                bdiffer+=1
                alist=alist.next
            while bdiffer!=0:
                bdiffer-=1
                headA=headA.next

        
        while headA !=None and headB!=None:
            if headA==headB:
                return headA
            else:
                headA=headA.next
                headB=headB.next
        return None 