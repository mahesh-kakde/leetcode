head1 = [1,1,2]
head2 = [1,1,2,3,3]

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

def sol(head):
    curr = head

    while curr and curr.next:
        if curr.val == curr.next.val:
            curr.next = curr.next.next
        else:
            curr = curr.next

    return head

head1 = build_list(head1)
head2 = build_list(head2)

print(get_list(sol(head1))) # [1,2]
print(get_list(sol(head2))) # [1,2,3]