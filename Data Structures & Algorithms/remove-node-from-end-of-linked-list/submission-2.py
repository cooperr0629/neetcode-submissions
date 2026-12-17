# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        cur=head
        node=[]
        while cur:
            node.append(cur)
            cur=cur.next
        dummy=ListNode()
        prev=dummy
        num=len(node)-n
        for i in range(len(node)):
            if i != num:
                result=node[i]
                prev.next=result
                prev=result
        prev.next=None
        return dummy.next