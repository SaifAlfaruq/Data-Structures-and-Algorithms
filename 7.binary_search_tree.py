'''
1. Binary search tree mencari data berdasarkan angka.
2. BST harus dari data yang urut.
3. BST akan mencari data langsung ke tengah.
    Jika Target = Tengah, elemen ditemukan.
    Jika Target < Tengah, elemen pasti ada di paruh kiri. Set Akhir = Tengah - 1.
    Jika Target > Tengah, elemen pasti ada di paruh kanan. Set Awal = Tengah + 1.
4. BST menggunakan rumus O(log n)
5. Dalam ilmu komputer, Logaritma (O(log n)) selalu menggunakan Basis 2 (log_2 n),\
    karena Komputer bekerja dengan sistem biner (dua pilihan: 0 atau 1).
6. Cara kerja BST simpel, yaitu dengan membelah data menjadi 2 terus menerus sampai ketemu targetnya.
7. Misal ada 1.024 data, potong data jadi 2 (512), jika tidak ditemukan potong lagi 2 (256), dst.

'''
def binary_search(data_list, target):
    low = 0
    high = len(data_list) - 1

    print(f"Mencari target: {target} dalam list terurut.")
    
    # Loop berjalan log(n) kali
    while low <= high:
        mid = (low + high) // 2 # Hitung titik tengah
        guess = data_list[mid]   # Nilai di titik tengah
        
        print(f"  Percobaan: low={low}, high={high}, mid={mid}, nilai={guess}")

        if guess == target:
            return f"Ditemukan di Indeks {mid}"
        elif guess < target:
            # Target ada di kanan, buang paruh kiri
            low = mid + 1
        else: # guess > target
            # Target ada di kiri, buang paruh kanan
            high = mid - 1
            
    return "Target tidak ditemukan"

# Data harus terurut!
sorted_data = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

# Mencari 90 (n=10. Maksimal 4 langkah diperlukan)
print(binary_search(sorted_data, 90))
print("\n" + "="*40 + "\n")
# Mencari 25 (Tidak ada)
print(binary_search(sorted_data, 25))