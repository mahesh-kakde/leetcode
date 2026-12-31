root1 = [3,9,20,None,None,15,7]
root2 = [3,9,20,15,7]

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def build_tree(arr):
    if not arr:
        return None

    nodes = []

    for value in arr:
        if value is None:
            nodes.append(None)
        else:
            nodes.append(TreeNode(value))

    j = 1

    for node in nodes:
        if node is not None:
            if j < len(nodes):
                node.left = nodes[j]
                j += 1

            if j < len(nodes):
                node.right = nodes[j]
                j += 1

    return nodes[0]

from collections import deque
def sol(root):
    if not root:
        return []

    ans = []
    q = deque([root])

    while q:
        n = len(q)
        total = 0

        for _ in range(n):
            node = q.popleft()
            total += node.val

            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)

        ans.append(total / n)

    return ans

root1 = build_tree(root1)
root2 = build_tree(root2)

print(sol(root1))
print(sol(root2))