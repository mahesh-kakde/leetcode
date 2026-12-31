root1, targetSum1 = [5,4,8,11,None,13,4,7,2,None,None,None,1], 22
root2, targetSum2 = [1,2,3], 5
root3, targetSum3 = [], 0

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

def sol(root, targetSum):
    if not root:
        return False

    if not root.left and not root.right:
        return root.val == targetSum

    rem = targetSum - root.val

    return sol(root.left, rem) or sol(root.right, rem)

root1 = build_tree(root1)
root2 = build_tree(root2)
root3 = build_tree(root3)

print(sol(root1, targetSum1)) # True
print(sol(root2, targetSum2)) # False
print(sol(root3, targetSum3)) # False