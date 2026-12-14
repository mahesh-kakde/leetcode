head1 = [18,6,10,3]
head2 = [7]

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def build_list(arr):
    if not arr:
        return None

    head = ListNode(arr[0])
    curr = head

    for val in arr[1:]:
        curr.next = ListNode(val)
        curr = curr.next

    return head

def get_list(head):
    ans = []
    curr = head

    while curr:
        ans.append(curr.val)
        curr = curr.next

    return ans

from math import gcd
def sol(head):
    curr = head

    while curr and curr.next:
        gcd_val = gcd(curr.val, curr.next.val)
        new_node = ListNode(gcd_val, curr.next)
        curr.next = new_node
        curr = new_node.next

    return head

head1 = build_list(head1)
head2 = build_list(head2)

print(get_list(sol(head1))) # [18,6,6,2,10,1,3]
print(get_list(sol(head2))) # [7]