root1, subRoot1 = [3,4,5,1,2], [4,1,2]
root2, subRoot2 = [3,4,5,1,2,None,None,None,None,0], [4,1,2]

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

def sol(root, subRoot):
    if not subRoot:
        return True

    def same(p, q):
        if not p and not q:
            return True

        if not p or not q:
            return False

        if p.val != q.val:
            return False

        return same(p.left, q.left) and same(p.right, q.right)

    def dfs(node):
        if not node:
            return False

        if same(node, subRoot):
            return True

        return dfs(node.left) or dfs(node.right)

    return dfs(root)

root1, subRoot1 = build_tree(root1), build_tree(subRoot1)
root2, subRoot2 = build_tree(root2), build_tree(subRoot2)

print(sol(root1, subRoot1)) # True
print(sol(root2, subRoot2)) # False