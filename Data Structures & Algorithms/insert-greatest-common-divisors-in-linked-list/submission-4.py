# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:
        node = head
        while node and node.next:
            second = node.next
            gcd = ListNode(math.gcd(second.val, node.val))
            node.next = gcd
            gcd.next = second
            node = second
            
        return head