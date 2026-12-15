head1 = [[7,None],[13,0],[11,4],[10,2],[1,0]]
head2 = [[1,1],[2,1]]
head3 = [[3,None],[3,0],[3,None]]

class Node:
    def __init__(self, val=0, next=None, random=None):
        self.val = val
        self.next = next
        self.random = random

def build_list(arr):
    if not arr:
        return None

    nodes = [Node(val) for val, _ in arr]

    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]

    for i, (_, rand_idx) in enumerate(arr):
        if rand_idx is not None:
            nodes[i].random = nodes[rand_idx]

    return nodes[0]

def get_list(head):
    if not head:
        return []

    nodes = {}
    curr = head
    idx = 0

    while curr:
        nodes[curr] = idx
        curr = curr.next
        idx += 1

    ans = []
    curr = head

    while curr:
        rand_idx = nodes[curr.random] if curr.random is not None else None
        ans.append([curr.val, rand_idx])
        curr = curr.next

    return ans

def sol(head):
    if not head:
        return None

    old_to_new = {}
    curr = head

    while curr:
        old_to_new[curr] = Node(curr.val)
        curr = curr.next

    curr = head

    while curr:
        new_node = old_to_new[curr]
        new_node.next = old_to_new.get(curr.next)
        new_node.random = old_to_new.get(curr.random)
        curr = curr.next

    return old_to_new[head]

head1 = build_list(head1)
head2 = build_list(head2)
head3 = build_list(head3)

print(get_list(sol(head1)))
print(get_list(sol(head2)))
print(get_list(sol(head3)))