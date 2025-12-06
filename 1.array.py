'''
1. Sebenarnya di python tidak ada array, hanya list yang berfungsi sebagai array serbaguna.
'''
# Membuat sebuah Array (List di Python)
array_angka = [10, 20, 30, 40, 50]

# 1. Akses Elemen (Akses Cepat O(1))
elemen_kedua = array_angka[1] 
print(f"Elemen pada indeks 1: {elemen_kedua}")  # Output: 20

# 2. Sisipkan Elemen di Tengah (Lambat O(n))
# Menyisipkan 25 pada indeks 2, elemen 30, 40, 50 harus digeser
array_angka.insert(2, 25)
print(f"Array setelah penyisipan: {array_angka}") # Output: [10, 20, 25, 30, 40, 50]

# List berfungsi seperti array serbaguna
my_list = [10, "hello", 3.14, True]
print(my_list[0])  # Output: 10

'''
2. Tidak seperti list yang dinamis, python juga punya array statis.
3. array.array adalah array statis.
4. ia hanya bisa menyimpan elemen dengan tipe data yang sama, seperti integer/float.
'''
import array

# 'i' adalah kode tipe untuk integer bertanda (signed integer)
# Array ini HANYA dapat menyimpan integer
my_array = array.array('i', [1, 2, 3, 4, 5]) 
print(my_array) # Output: array('i', [1, 2, 3, 4, 5])

'''
5. Yang paling penting untuk data science adalah NumPy-array (ndarray)
6. mirip dengan array.array, ia hanya akan menyimpan elemen dengan tipe data yang sama.
7. array.array maupun ndarray keduanya akan menyimpan memori yang lebih kecil\
    karena tipe data di dalamnya sama.
8. numpy array diimplementasikan dalam bahasa C, menjadikan performanya jauh lebih cepat daripada list python.
9. numpy array mendukung array multidimensi (matriks).
10. yang mana matriks/array multidimensi adalah ilmu penting dalam machine learning dan statistik.
'''
import numpy as np

# Membuat array NumPy
numpy_array = np.array([1.0, 2.5, 3.0, 4.5])
print(numpy_array) 
# Output: [1.  2.5 3.  4.5] (Semua diubah menjadi float)