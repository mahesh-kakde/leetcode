head1, pos1 = [3,2,0,-4], 1
head2, pos2 = [1,2], 0
head3, pos3 = [1], -1

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def build_list(arr, pos):
    if not arr:
        return None

    nodes = [ListNode(val) for val in arr]

    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]

    if pos != -1:
        nodes[-1].next = nodes[pos]

    return nodes[0]

def sol(head):
    slow = head
    fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

        if slow == fast:
            return True

    return False

head1 = build_list(head1, pos1)
head2 = build_list(head2, pos2)
head3 = build_list(head3, pos3)

print(sol(head1))
print(sol(head2))
print(sol(head3))