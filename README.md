LAPORAN PRAKTIKUM STRUKTUR DATA
BINARY TREE DAN DEPTH-FIRST SEARCH (DFS)
TUGAS 1: IMPLEMENTASI BINARY TREE
1. Tujuan
Mempelajari struktur data Binary Tree serta membuat fungsi untuk menghitung tinggi pohon, jumlah node, dan jumlah leaf.
2. Struktur Binary Tree
        A
       / \
      B   C
     / \   \
    D   E   F
3. Hasil Pengujian
- Tinggi pohon: 2
- Jumlah node: 6
- Jumlah leaf: 3
4. Analisis
Pohon tersebut bukan Full Binary Tree karena node C hanya memiliki satu anak. Pohon tersebut juga bukan Perfect Binary Tree dan bukan Skewed Binary Tree.
TUGAS 2: IMPLEMENTASI DFS
1. Pengertian DFS
Depth-First Search (DFS) adalah algoritma untuk menelusuri struktur pohon sedalam mungkin sebelum berpindah ke cabang lainnya.
2. Jenis DFS Traversal
1. Preorder (NLR): Node, Left, Right.
2. Inorder (LNR): Left, Node, Right.
3. Postorder (LRN): Left, Right, Node.
3. Hasil Pengujian
- Preorder: A, B, D, E, C, F
- Inorder: D, B, E, A, C, F
- Postorder: D, E, B, F, C, A
4. Studi Kasus Ukuran Direktori
Struktur direktori:
Root
├── Dokumen
│   ├── Skripsi.pdf (2400 KB)
│   └── Laporan.docx (600 KB)
└── Media
    └── Video_Demo.mp4 (15000 KB)
Perhitungan:

2400 + 600 + 15000 = 18000 KB.

Total ukuran direktori Root adalah 18000 KB.
5. Pertanyaan Analisis
Mengapa penghitungan ukuran folder atau penghapusan direktori menggunakan Post-Order Traversal dan bukan Pre-Order?

Jawaban:

Post-Order Traversal mengunjungi seluruh anak atau subfolder terlebih dahulu sebelum mengunjungi folder induk. Dalam menghitung ukuran folder, ukuran file dan subfolder harus diketahui terlebih dahulu sebelum menghitung total folder induk. Begitu juga dalam penghapusan direktori, isi folder harus dihapus sebelum folder induknya.
KESIMPULAN
Dari praktikum ini dapat disimpulkan bahwa Binary Tree merupakan struktur data yang dapat menyimpan informasi secara hierarki. DFS memiliki tiga metode penelusuran, yaitu Preorder, Inorder, dan Postorder. Ketiganya memiliki urutan penelusuran yang berbeda.
