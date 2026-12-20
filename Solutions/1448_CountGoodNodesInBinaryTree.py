root1 = [3,1,4,3,None,1,5]
root2 = [3,3,None,4,2]
root3 = [1]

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
        return 0

    def dfs(node, max_val):
        if not node:
            return 0

        ans = 0
        if node.val >= max_val:
            ans += 1

        max_val = max(max_val, node.val)

        ans += dfs(node.left, max_val)
        ans += dfs(node.right, max_val)

        return ans

    return dfs(root, root.val)

root1 = build_tree(root1)
root2 = build_tree(root2)
root3 = build_tree(root3)

print(sol(root1)) # 4
print(sol(root2)) # 3
print(sol(root3)) # 1