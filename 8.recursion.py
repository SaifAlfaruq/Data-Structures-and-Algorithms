'''
1. Rekursi adalah fungsi yang memanggil dirinya sendiri.
2. Rekursi akan terpenuhi dengan 2 hal :
    1. base case (kasus dasar)
    2. recursive call with progress (panggilan rekursif dg input yg menyusut).
    misal faktorial 4, berarti dia harus punya dasar, cth 1
    call dia juga harus menyusut, 4x3x2x1.
    setelah dipanggil kalikan semuanya dg berurutan = (1x2=2) -> (3xhasil(2)=6) -> (4xhasil(6)=24)
    hasilnya 24
'''
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None    # Cabang kiri
        self.right = None   # Cabang kanan

def hitung_tinggi_pohon(node):
    # 1. KASUS DASAR (Base Case): Jika cabang kosong, tingginya adalah 0
    if node is None:
        return 0
    
    # 2. PANGGILAN REKURSIF: Hitung tinggi cabang kiri dan kanan
    tinggi_kiri = hitung_tinggi_pohon(node.left)
    tinggi_kanan = hitung_tinggi_pohon(node.right)
    
    # 3. GABUNGKAN SOLUSI: Ambil yang tertinggi, dan tambah 1 (untuk node saat ini)
    return 1 + max(tinggi_kiri, tinggi_kanan)

# --- Contoh Penggunaan ---

# Membuat Tree:
#      A (Root)
#     / \
#    B   C
#       /
#      D
root = Node("A")
root.left = Node("B")
root.right = Node("C")
root.right.left = Node("D") # Pohon miring di kanan

tinggi = hitung_tinggi_pohon(root)
print(f"Tinggi pohon adalah: {tinggi}") 
# Output: 3 (Jalur terpanjang: A -> C -> D)


'''
note :
- Secara harfiah, kata "recursive" atau "rekursif" berasal dari bahasa Latin:
    Re-: Berarti "kembali" atau "lagi".
    Currere: Berarti "berlari" atau "berjalan".
- Jadi, arti harfiah dari rekursif adalah "berlari kembali" atau "berulang kembali".
- Dalam konteks pemrograman, ini merujuk pada sebuah proses atau fungsi yang memanggil dirinya sendiri\
    untuk mengulang suatu tindakan atau pemecahan masalah hingga kondisi tertentu tercapai.
'''