'''
1. Hash Table adalah struktur data berbentuk dictionary (Key-Value Pair)
2. Kareana berbentuk key-value, maka data dapat diakses dengan sangat cepat, cukup ambil key nya.
'''
# Membuat Hash Table (menggunakan Python Dictionary)
hash_table_karyawan = {}

# 1. SISIPKAN/TAMBAH DATA (Insert/Assign) - O(1)
# Kunci: ID (String), Nilai: Nama
hash_table_karyawan["ID001"] = "Budi Santoso"
hash_table_karyawan["ID007"] = "Ani Wijaya"
hash_table_karyawan["ID015"] = "Citra Dewi"

print("Isi Hash Table:")
print(hash_table_karyawan) 
# Output: {'ID001': 'Budi Santoso', 'ID007': 'Ani Wijaya', 'ID015': 'Citra Dewi'}

# 2. AKSES/CARI DATA (Look-up) - O(1)
nama_ani = hash_table_karyawan["ID007"] 
print(f"\nNama karyawan ID007: {nama_ani}") 

# 3. HAPUS DATA (Delete) - O(1)
del hash_table_karyawan["ID001"]

print("\nHash Table setelah ID001 dihapus:")
print(hash_table_karyawan) 
# Output: {'ID007': 'Ani Wijaya', 'ID015': 'Citra Dewi'}


'''
3. Ada keadaan, dimana jumlah key-value melebihi slot indeks yang tersedia.
4. Misal kita punya 1000 indeks, tapi ternyata key-value ada 1001. Berarti akan ada 1 key\
    yang numpang di indeks yang sudah ada.
5. Masalah ini dinamakan collision (kolisi).
6. Kita bahas di bab selanjutnya.
'''