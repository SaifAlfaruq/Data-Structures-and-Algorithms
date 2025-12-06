'''
1. Stack (tumpukan) adalah struktur data linear yang mengikuti prinsip LIFO.
2. LIFO = Last In, First Out. Yang terakhir masuk adalah yang pertama keluar
'''
# Membuat Stack (menggunakan List)
my_stack = []

# 1. Push (Menambah ke atas/akhir)
my_stack.append("Data A")
my_stack.append("Data B")
my_stack.append("Data C")
print(f"Stack setelah Push: {my_stack}") # Output: ['Data A', 'Data B', 'Data C']

# 2. Pop (Menghapus dari atas/akhir)
last_item = my_stack.pop() # Menghapus 'Data C'
print(f"Item yang di-Pop: {last_item}") # Output: Data C
print(f"Stack setelah Pop: {my_stack}") # Output: ['Data A', 'Data B']

# 3. Peek/Top (Melihat item teratas)
if my_stack:
    top_item = my_stack[-1]
    print(f"Item teratas (Peek): {top_item}") # Output: Data B


'''
3. Queue (antrian) adalah struktur data linear yang mengikuti prinsip FIFO.
4. FIFO = First In, First Out. Yang pertama masuk adalah yang pertama keluar.
'''
from collections import deque

# Membuat Queue (menggunakan deque)
my_queue = deque(["Pelanggan 1", "Pelanggan 2"])

# 1. Enqueue (Menambah ke belakang/kanan)
my_queue.append("Pelanggan 3")
print(f"Queue setelah Enqueue: {list(my_queue)}") # Output: ['Pelanggan 1', 'Pelanggan 2', 'Pelanggan 3']

# 2. Dequeue (Menghapus dari depan/kiri)
first_item = my_queue.popleft() # Menghapus 'Pelanggan 1'
print(f"Item yang di-Dequeue: {first_item}") # Output: Pelanggan 1
print(f"Queue setelah Dequeue: {list(my_queue)}") # Output: ['Pelanggan 2', 'Pelanggan 3']


'''
5. Heap adalah struktur data berbasis pohon biner lengkap (complete binary tree) yang memenuhi properti Heap.
6. Tujuan utama Heap adalah mengimplementasikan Priority Queue (Antrian Prioritas) secara efisien. 
7. Ada 2 jenis Heap: Max Heap dan Min Heap.
8. Max Heap: Nilai dari setiap Node lebih besar atau sama dengan nilai child Node-nya.
   Elemen terbesar selalu berada di akar.
9. Min Heap: Nilai dari setiap Node lebih kecil atau sama dengan nilai child Node-nya.
   Elemen terkecil selalu berada di akar.
'''
import heapq
# Secara default, heapq mengimplementasikan Min Heap
my_min_heap = []

# 1. Insert (Memasukkan data ke Heap)
heapq.heappush(my_min_heap, 30) # Masuk
heapq.heappush(my_min_heap, 10) # Masuk ke akar (paling kecil)
heapq.heappush(my_min_heap, 20) # Masuk
print(f"Heap setelah Insert: {my_min_heap}") # Output: [10, 30, 20] -> (10 di akar)

# 2. Extract Min (Mengambil elemen terkecil)
smallest = heapq.heappop(my_min_heap) # Mengambil 10 (akar)
print(f"Item terkecil yang diekstrak: {smallest}") # Output: 10
print(f"Heap setelah Extract: {my_min_heap}") # Output: [20, 30] -> (20 sekarang di akar)

# *Catatan: Min Heap di Python disajikan dalam bentuk list, tapi susunannya 
# memastikan elemen di indeks 0 selalu yang terkecil.*