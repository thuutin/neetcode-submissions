# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:
        print(math.gcd(2, 4))
        node = head
        while node:
            nex = node.next
            if nex != None:
                node.next = ListNode(math.gcd(nex.val, node.val))
                node.next.next = nex
                node = nex
            else:
                break
        return head