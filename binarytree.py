class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


#skill treeeeee

root = TreeNode("Basic Attack")
root.left = TreeNode("Power Strike")
root.right = TreeNode("Quick Attack")
root.left.left = TreeNode("whirlwind")
root.left.right = TreeNode("Berserk")


