# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        result=[]
        cur=head
        node=[]
        while cur:
            node.append(cur)
            cur=cur.next
        l=0
        r=len(node)-1
        numleft=0
        numright=0
        dummy=ListNode()
        prev=dummy
        while l<=r:
            if numleft<=numright:
                result=node[l]
                l+=1
                numleft+=1
            else:
                result=node[r]
                r-=1
                numright+=1
            prev.next=result
            prev=result
        prev.next=None


