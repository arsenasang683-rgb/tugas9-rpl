
class TreeNode:
    """Representasi simpul tunggal pada Binary Tree."""

    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinaryTree:
    """Implementasi Binary Tree Kustom dari Nol."""

    def __init__(self, root_data=None):
        self.root = TreeNode(root_data) if root_data is not None else None

    def get_height(self, node):
        if node is None:
            return -1

        left_height = self.get_height(node.left)
        right_height = self.get_height(node.right)

        return 1 + max(left_height, right_height)

    def count_nodes(self, node):
        if node is None:
            return 0

        return 1 + self.count_nodes(node.left) + self.count_nodes(node.right)

    def count_leaves(self, node):
        if node is None:
            return 0

        if node.left is None and node.right is None:
            return 1

        return self.count_leaves(node.left) + self.count_leaves(node.right)


if __name__ == "__main__":

    # Membuat pohon
    tree = BinaryTree("A")

    tree.root.left = TreeNode("B")
    tree.root.right = TreeNode("C")

    tree.root.left.left = TreeNode("D")
    tree.root.left.right = TreeNode("E")
    tree.root.right.right = TreeNode("F")

    # Menampilkan hasil
    print("HASIL ANALISIS BINARY TREE")
    print("Tinggi pohon :", tree.get_height(tree.root))
    print("Jumlah node  :", tree.count_nodes(tree.root))
    print("Jumlah leaf  :", tree.count_leaves(tree.root))
