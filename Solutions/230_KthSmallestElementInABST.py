root1, k1 = [3,1,4,None,2], 1
root2, k2 = [5,3,6,2,4,None,None,1], 3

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

def sol(root, k):
    count = k
    ans = 0

    def inorder(node):
        nonlocal count, ans

        if not node:
            return

        inorder(node.left)

        if count == 0:
            return

        count -= 1
        if count == 0:
            ans = node.val
            return

        inorder(node.right)

    inorder(root)

    return ans

root1 = build_tree(root1)
root2 = build_tree(root2)

print(sol(root1, k1))
print(sol(root2, k2))