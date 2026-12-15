head1, n1 = [1,2,3,4,5], 2
head2, n2 = [1], 1
head3, n3 = [1,2], 1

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

def sol(head, n):
    dummy = ListNode(0, head)
    slow = dummy
    fast = dummy

    for _ in range(n):
        fast = fast.next

    while fast.next:
        slow = slow.next
        fast = fast.next

    slow.next = slow.next.next

    return dummy.next

head1 = build_list(head1)
head2 = build_list(head2)
head3 = build_list(head3)

print(get_list(sol(head1, n1)))
print(get_list(sol(head2, n2)))
print(get_list(sol(head3, n3)))