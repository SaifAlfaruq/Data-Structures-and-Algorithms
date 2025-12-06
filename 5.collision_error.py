'''
Cara menangani kolisi ada 2 :
1. Chaining (rantai)
2. Open addressing (pengalamatan terbuka)
'''

'''
1. Chaining adalah memasukkan key baru ke slot indeks yang ada,\
    dan membuat indeks tersebut menjadi linked list.
2. Contoh "Budi" dan "Santi" sama-sama ada di indeks nomor 5
'''
# Array Hash Table dengan 5 slot
hash_table = [[] for _ in range(5)] # Setiap slot adalah list kosong (rantai)

# Fungsi Hash (sangat sederhana: modulo 5)
def hash_func(key):
    return key % 5

# --- KASUS KOLISI ---

# 1. Masukkan Kunci 10
key_a = 10
index_a = hash_func(key_a) # 10 % 5 = 0
hash_table[index_a].append(f"Key {key_a}") 
# Hasil: [['Key 10'], [], [], [], []]

# 2. Masukkan Kunci 5 (Kolisi dengan 10)
key_b = 5
index_b = hash_func(key_b) # 5 % 5 = 0
hash_table[index_b].append(f"Key {key_b}")
# Hasil: [['Key 10', 'Key 5'], [], [], [], []]

# 3. Masukkan Kunci 25 (Kolisi lagi)
key_c = 25
index_c = hash_func(key_c) # 25 % 5 = 0
hash_table[index_c].append(f"Key {key_c}")
# Hasil: [['Key 10', 'Key 5', 'Key 25'], [], [], [], []]

print("Hash Table setelah Chaining:")
print(hash_table)