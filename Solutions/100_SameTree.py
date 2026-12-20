p1, q1 = [1,2,3], [1,2,3]
p2, q2 = [1,2], [1,None,2]
p3, q3 = [1,2,1], [1,1,2]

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

def sol(p, q):
    if not p and not q:
        return True

    if not p or not q:
        return False

    if p.val != q.val:
        return False

    return sol(p.left, q.left) and sol(p.right, q.right)

p1, q1 = build_tree(p1), build_tree(q1)
p2, q2 = build_tree(p2), build_tree(q2)
p3, q3 = build_tree(p3), build_tree(q3)

print(sol(p1, q1)) # True
print(sol(p2, q2)) # False
print(sol(p3, q3)) # False