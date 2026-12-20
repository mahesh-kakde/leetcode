root1 = [1,2,2,3,4,4,3]
root2 = [1,2,2,None,3,None,3]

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
    if not root:
        return True

    def dfs(p, q):
        if not p and not q:
            return True

        if not p or not q:
            return False

        if p.val != q.val:
            return False

        return dfs(p.left, q.right) and dfs(p.right, q.left)

    return dfs(root.left, root.right)

root1 = build_tree(root1)
root2 = build_tree(root2)

print(sol(root1)) # True
print(sol(root2)) # False