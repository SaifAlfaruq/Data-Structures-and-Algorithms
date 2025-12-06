'''
1. Linekd list bukan struktur data bawaan python.
2. Linked list adalah konsep fundamental DSA.
3. Selain linked list, ada konsep DSA yang lain juga, seperti : stack, queue, tree, graph.
4. karena linked list adalah konsep, maka dia bisa bebas diimplementasikan.
5. di python, merepresentasikan node dan pointer adalah dengan membuat class dan object.
'''
# CODE LINKED LIST LENGKAP
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def print_list(self):
        current_node = self.head
        while current_node is not None:
            print(current_node.data, end=" -> ")
            current_node = current_node.next
        print("None")

# --- ALUR PEMBUATAN LIST DAN CARA MEMBACANYA ---

# 1. Inisialisasi List Kosong
my_list = LinkedList() 
# my_list.head = None

# 2. Membuat Node Awal
node_1 = Node("A")
# node_1.data = "A"
# node_1.next = None

# 3. Menetapkan Node Awal sebagai Head List
my_list.head = node_1
# my_list.head sekarang menunjuk ke Node "A"

# 4. Membuat Node Kedua
node_2 = Node("B")
# node_2.data = "B"
# node_2.next = None

# 5. Menghubungkan Node Pertama ke Node Kedua
my_list.head.next = node_2
# Sekarang, Node "A" menunjuk ke Node "B". Rantai: A -> B

# 6. Membuat dan Menghubungkan Node Ketiga
node_3 = Node("C")
node_2.next = node_3 
# Sekarang, Node "B" menunjuk ke Node "C". Rantai: A -> B -> C

# 7. Membaca Seluruh List (Traversal)
print("Isi Linked List:")
my_list.print_list() 
# Output: A -> B -> C -> None