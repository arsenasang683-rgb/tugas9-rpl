
from custom_queue import LinkedQueue


class TreeNode:
    """Representasi simpul Binary Tree."""

    def __init__(self, data, size_kb=0):
        self.data = data
        self.size_kb = size_kb
        self.left = None
        self.right = None


class BinaryTree:
    """Implementasi Binary Tree."""

    def __init__(self, root_data=None):
        self.root = TreeNode(root_data) if root_data is not None else None

    # TUGAS 1: ANALISIS STRUKTURAL

    def get_height(self, node):
        if node is None:
            return -1

        left_height = self.get_height(node.left)
        right_height = self.get_height(node.right)

        return 1 + max(left_height, right_height)

    def count_nodes(self, node):
        if node is None:
            return 0

        return (
            1
            + self.count_nodes(node.left)
            + self.count_nodes(node.right)
        )

    def count_leaves(self, node):
        if node is None:
            return 0

        if node.left is None and node.right is None:
            return 1

        return (
            self.count_leaves(node.left)
            + self.count_leaves(node.right)
        )

    # TUGAS 2: DEPTH-FIRST SEARCH (DFS)

    def preorder_traversal(self, node, result=None):
        """NLR: Node -> Left -> Right."""
        if result is None:
            result = []

        if node is not None:
            result.append(node.data)
            self.preorder_traversal(node.left, result)
            self.preorder_traversal(node.right, result)

        return result

    def inorder_traversal(self, node, result=None):
        """LNR: Left -> Node -> Right."""
        if result is None:
            result = []

        if node is not None:
            self.inorder_traversal(node.left, result)
            result.append(node.data)
            self.inorder_traversal(node.right, result)

        return result

    def postorder_traversal(self, node, result=None):
        """LRN: Left -> Right -> Node."""
        if result is None:
            result = []

        if node is not None:
            self.postorder_traversal(node.left, result)
            self.postorder_traversal(node.right, result)
            result.append(node.data)

        return result

    # TUGAS 3: BREADTH-FIRST SEARCH (BFS)

    def level_order_traversal(self):
        """Mengunjungi node berdasarkan tingkat atau level."""
        if self.root is None:
            return []

        result = []
        queue = LinkedQueue()
        queue.enqueue(self.root)

        while not queue.is_empty():
            current = queue.dequeue()
            result.append(current.data)

            if current.left is not None:
                queue.enqueue(current.left)

            if current.right is not None:
                queue.enqueue(current.right)

        return result


# STUDI KASUS: KALKULASI UKURAN DIREKTORI

def calculate_total_size(node):
    """Menghitung total ukuran direktori dengan Post-Order."""

    if node is None:
        return 0

    # Kunjungi subtree kiri
    left_size = calculate_total_size(node.left)

    # Kunjungi subtree kanan
    right_size = calculate_total_size(node.right)

    # Hitung ukuran setelah anak-anak selesai dikunjungi
    total_size = node.size_kb + left_size + right_size

    return total_size


# REKONSTRUKSI BINARY TREE

def build_tree_from_traversal(preorder_list, inorder_list):
    if not preorder_list or not inorder_list:
        return None

    root_val = preorder_list[0]
    root = TreeNode(root_val)

    mid_idx = inorder_list.index(root_val)

    root.left = build_tree_from_traversal(
        preorder_list[1:mid_idx + 1],
        inorder_list[:mid_idx]
    )

    root.right = build_tree_from_traversal(
        preorder_list[mid_idx + 1:],
        inorder_list[mid_idx + 1:]
    )

    return root


if __name__ == "__main__":

    # TUGAS 1: MEMBUAT BINARY TREE
    tree = BinaryTree("A")

    tree.root.left = TreeNode("B")
    tree.root.right = TreeNode("C")

    tree.root.left.left = TreeNode("D")
    tree.root.left.right = TreeNode("E")
    tree.root.right.right = TreeNode("F")

    print("=== TUGAS 1: ANALISIS BINARY TREE ===")
    print("Tinggi pohon :", tree.get_height(tree.root))
    print("Jumlah node  :", tree.count_nodes(tree.root))
    print("Jumlah leaf  :", tree.count_leaves(tree.root))

    # TUGAS 2: DFS TRAVERSAL
    print("\n=== TUGAS 2: DFS TRAVERSAL ===")

    print("Preorder  :", tree.preorder_traversal(tree.root))
    print("Inorder   :", tree.inorder_traversal(tree.root))
    print("Postorder :", tree.postorder_traversal(tree.root))

    # STUDI KASUS DIREKTORI
    root = TreeNode("Root", 0)

    root.left = TreeNode("Dokumen", 0)
    root.right = TreeNode("Media", 0)

    root.left.left = TreeNode("Skripsi.pdf", 2400)
    root.left.right = TreeNode("Laporan.docx", 600)

    root.right.left = TreeNode("Video_Demo.mp4", 15000)

    print("\n=== STUDI KASUS UKURAN DIREKTORI ===")

    total = calculate_total_size(root)

    print("Ukuran Skripsi.pdf  : 2400 KB")
    print("Ukuran Laporan.docx : 600 KB")
    print("Ukuran Video_Demo   : 15000 KB")
    print("Total ukuran Root   :", total, "KB")

    # PENGUJIAN TUGAS 3: REKONSTRUKSI BINARY TREE

    pre_seq = ['A', 'B', 'D', 'E', 'C', 'F']
    in_seq = ['D', 'B', 'E', 'A', 'C', 'F']

    tree_root = build_tree_from_traversal(pre_seq, in_seq)

    reconstructed_tree = BinaryTree()
    reconstructed_tree.root = tree_root

    print("\n=== HASIL TUGAS 3 ===")
    print("BFS:", reconstructed_tree.level_order_traversal())
    print(
        "Postorder:",
        reconstructed_tree.postorder_traversal(reconstructed_tree.root)
    )
