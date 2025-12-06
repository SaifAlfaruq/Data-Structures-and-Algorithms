'''
1. Sorting algorithms adalah mengurutkan algoritma dengan merge sort dan quick sort
2. menggunakan rumus linear logaritmik : O(n log n)
3. Konsep Simpel: Melihat Semua dan Mengurutkan dengan Cepat
    Bayangkan Anda harus mengurutkan setumpuk 1000 kartu nama (n=1000).
    Linier (n): harus melihat dan memindahkan setiap kartu setidaknya satu kali.
    Logaritmik (log n): menggunakan strategi "Pecah dan Kuasai" (Divide and Conquer)\
        yang memotong pekerjaan menjadi setengah berulang kali.
4. Jadi, O(n log n) berarti: Anda melakukan pekerjaan O(log n) (pemecahan/penggabungan)\
    untuk setiap elemen di list (n)

    KALO GA PAHAM, BACA NOTE AJA DI BAWAH.
'''
def merge_sort(arr):
    # 1. KASUS DASAR (Base Case): Jika list hanya 1 elemen, selesai (tinggi pohon = 0)
    if len(arr) <= 1:
        return arr
    
    # --- FASE 1: PEMECAHAN (log n) ---
    mid = len(arr) // 2
    
    # Panggilan Rekursif untuk memecah paruh kiri dan kanan
    left_half = merge_sort(arr[:mid]) 
    right_half = merge_sort(arr[mid:])
    
    # --- FASE 2: PENGGABUNGAN (n) ---
    # Gabungkan dua list terurut kembali
    return merge(left_half, right_half)

def merge(left, right):
    result = []
    i = 0  # Penunjuk kiri
    j = 0  # Penunjuk kanan
    
    # Proses Perbandingan dan Penggabungan (Linear terhadap ukuran total left + right)
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
            
    # Tambahkan sisa elemen yang belum dimasukkan
    result.extend(left[i:])
    result.extend(right[j:])
    return result

# --- Contoh Penggunaan ---
data = [38, 27, 43, 3, 9, 82, 10]
print(f"Data awal: {data}")
sorted_data = merge_sort(data)
print(f"Data terurut (O(n log n)): {sorted_data}")

'''
NOTE :
- Sebenarnya inti dari sorting algorithms itu simpel.
- pertama kita urutkan datanya secara linear (lurus)
- kedua itu divide (pecah) dengan cara logaritmik (potong separo) atau log_2 n
'''