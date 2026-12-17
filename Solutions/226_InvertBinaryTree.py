root1 = [4,2,7,1,3,6,9]
root2 = [2,1,3]
root3 = []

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

def get_tree(root):
    if not root:
        return []

    from collections import deque

    q = deque([root])
    ans = []

    while q:
        node = q.popleft()
        if node:
            ans.append(node.val)
            q.append(node.left)
            q.append(node.right)
        else:
            ans.append(None)

    while ans and ans[-1] is None:
        ans.pop()

    return ans

def sol(root):
    if not root:
        return None

    root.left, root.right = root.right, root.left

    sol(root.left)
    sol(root.right)

    return root

root1 = build_tree(root1)
root2 = build_tree(root2)
root3 = build_tree(root3)

print(get_tree(sol(root1))) # [4,7,2,9,6,3,1]
print(get_tree(sol(root2))) # [2,3,1]
print(get_tree(sol(root3))) # []