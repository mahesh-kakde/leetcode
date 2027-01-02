root1 = [4,2,6,1,3]
root2 = [1,0,48,None,None,12,49]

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

def sol(root):
    prev = None
    ans = float("inf")

    def inorder(node):
        nonlocal prev, ans

        if not node:
            return

        inorder(node.left)

        if prev is not None:
            ans = min(ans, node.val - prev)
        prev = node.val

        inorder(node.right)

    inorder(root)

    return ans

root1 = build_tree(root1)
root2 = build_tree(root2)

print(sol(root1))
print(sol(root2))