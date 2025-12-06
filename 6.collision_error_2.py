'''
1. Selain chaining, ada metode lain yaitu open addressing/probing (penyelidikan).
2. Probing yaitu mencari terus slot kosong yang masih tersedia.
3. Ada 3 cara probing :
    1. linear probing, yaitu mecoba mencari indeks berikutnya secara berurutan.
    rumus : i+1, i+2, i+3, ...
    kalau datanya besar akan lebih lambat.
    2. qudratic probing, yaitu mencoba mencari indeks berikutnya dengan penambahan kuadrat.
    rumus : i+1^2, i+2^2, i+3^2, ...
    lebih cepat dari linear.
    3. double hashing
'''

# Contoh linear probing
# Array Hash Table dengan 5 slot (diisi None = Kosong)
hash_table = [None] * 5 

# Fungsi Hash (sangat sederhana: modulo 5)
def hash_func(key):
    return key % 5

# Fungsi untuk Menyimpan Data dengan Linear Probing
def insert_linear_probing(key, value):
    index = hash_func(key)
    
    # Mulai menyelidiki dari indeks hasil hash
    for i in range(len(hash_table)):
        probe_index = (index + i) % len(hash_table) # Modulo untuk looping kembali ke awal array
        
        # Cek: Jika slot kosong (None), masukkan data
        if hash_table[probe_index] is None:
            hash_table[probe_index] = (key, value)
            print(f"Key {key} berhasil disimpan di Indeks {probe_index}")
            return
            
    print(f"ERROR: Hash Table Penuh! Key {key} tidak dapat disimpan.")

# --- KASUS KOLISI ---

# 1. Masukkan Kunci 10
insert_linear_probing(10, "A") # 10 % 5 = 0. Indeks 0 kosong.
# Output: Key 10 berhasil disimpan di Indeks 0

# 2. Masukkan Kunci 5 (Kolisi dengan 10)
insert_linear_probing(5, "B") # 5 % 5 = 0. Indeks 0 SUDAH TERISI.
# Coba Indeks (0 + 1) % 5 = 1. Indeks 1 kosong.
# Output: Key 5 berhasil disimpan di Indeks 1

# 3. Masukkan Kunci 1 (Tidak Kolisi Awal)
insert_linear_probing(1, "C") # 1 % 5 = 1. Indeks 1 SUDAH TERISI (oleh Key 5).
# Coba Indeks (1 + 1) % 5 = 2. Indeks 2 kosong.
# Output: Key 1 berhasil disimpan di Indeks 2

print("\nKeadaan Akhir Hash Table:")
print(hash_table)
# Output: [(10, 'A'), (5, 'B'), (1, 'C'), None, None]

'''
4. Double hasing adalah lompatan yang didefinisikan di H2.
5. Contoh H2 berisi lompatan 7, berarti 50, 57,64.
'''
# Ukuran Hash Table (harus bilangan prima untuk kinerja optimal)
TABLE_SIZE = 7

# Fungsi Hash Pertama (Penentu Posisi Awal)
def hash_func_1(key):
    return key % TABLE_SIZE

# Fungsi Hash Kedua (Penentu Langkah Lompatan)
# Aturan: H2(key) harus selalu menghasilkan nilai non-nol.
# Umumnya menggunakan bentuk: q - (key % q), di mana q < TABLE_SIZE dan prima
def hash_func_2(key):
    q = 5 # q adalah bilangan prima < 7
    return q - (key % q)

# Fungsi Insert (Menyimpan data dengan Double Hashing)
def insert_double_hashing(key):
    # 1. Hitung Posisi Awal
    index = hash_func_1(key)
    
    # 2. Hitung Langkah Lompatan
    step_size = hash_func_2(key)
    
    print(f"Key {key}: Posisi Awal={index}, Langkah Lompatan={step_size}")

    # 3. Lakukan Probing (Mencari slot kosong)
    for i in range(TABLE_SIZE):
        probe_index = (index + i * step_size) % TABLE_SIZE
        
        # Anggap kita berhasil menyimpan jika slot kosong (tidak ada di sini, hanya simulasi)
        print(f"  Percobaan {i+1}: Indeks {probe_index}")
        
        # *Di implementasi nyata, di sini akan dicek apakah hash_table[probe_index] kosong*

# --- KASUS KOLISI SIMULASI ---

# Kunci A dan Kunci B akan berkolisi pada H1 (karena 14 % 7 = 0 dan 7 % 7 = 0)
insert_double_hashing(14)
print("-" * 20)
insert_double_hashing(7)

# --- Output dan Pembacaan ---
# Key 14: Posisi Awal=0, Langkah Lompatan=5 - Mencoba indeks 0, 5, 3, 1, 6, 4, 2...
# Key 7: Posisi Awal=0, Langkah Lompatan=5 - Mencoba indeks 0, 5, 3, 1, 6, 4, 2...
# Key 14 dan 7 memiliki jalur pencarian yang SAMA.

# Coba kunci lain (16) yang juga berkolisi pada H1 (16 % 7 = 2 dan 9 % 7 = 2)
print("-" * 20)
insert_double_hashing(9)
print("-" * 20)
insert_double_hashing(16)

# --- Pembacaan Perbedaan ---
# Key 9: Posisi Awal=2, Langkah Lompatan=2. Mencoba: 2, 4, 6, 1, 3, 5, 0...
# Key 16: Posisi Awal=2, Langkah Lompatan=4. Mencoba: 2, 6, 3, 0, 4, 1, 5...
# Kunci 9 dan 16 BERBEDA jalur pencariannya (Langkah 2 vs Langkah 4), sehingga
# mereka menyebar dengan baik. Inilah keunggulan Double Hashing!


'''
6. Intinya mencegah lebih baik daripada mengobati.
7. cara pencegahan yang baik :
    1. buat hash yang baik, buatkan bersadarkan ID misal ID0001\
        jangan berdasar nama depan, seperti "A" yang berisi "Ahmad, Ali, dan Ani"
    2. mengontrol load factor (faktor muatan)
        kalau data sudah mau penuh, rehashing/buat hash baru yang ukurannya lebih besar.\
        pindah data di hash yang baru.
    3. menggunakan bilang prima, supaya hash tidak tumpang tindih
        - prima adalah lawan dari komposit.
        - syarat bilangan prima ada 2:
            - bilang bulat yang lebih besar dari 1
            - bilangan hanya bisa "dibagi dengan 1 atau angka itu sendiri"
                contoh : semua bilangan ganjil, dan satu bilangan genap yaitu "2"
                            1,2,3,5,7,9,11,13,15,dst.
'''