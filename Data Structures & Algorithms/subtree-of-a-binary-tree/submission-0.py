# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def checkEquality(self, nodeA, nodeB):
        if nodeA is None and nodeB is None:
            return True
        
        if nodeA is None or nodeB is None:
            return False
        
        if nodeA.val != nodeB.val:
            return False
        
        return self.checkEquality(nodeA.left, nodeB.left) and self.checkEquality(nodeA.right, nodeB.right)

    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if root is None and subRoot is None:
            return False

        if root is None or subRoot is None:
            return False
        
        queue = deque()
        queue.append(root)
        while queue:
            item = queue.popleft()

            if item.val == subRoot.val:
                if self.checkEquality(item, subRoot) is True:
                    return True
            
            if item.left is not None:
                queue.append(item.left)
            if item.right is not None:
                queue.append(item.right)
        
        return False
        