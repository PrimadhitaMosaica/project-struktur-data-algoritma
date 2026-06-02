#=====================
#   DIJIKSTRA
#=====================

import heapq # Mengimpor modul 'heapq' yang membantu kita membuat antrean prioritas. 
#Memastikan node dengan jarak paling kecil diproses lebih dulu.

class Graph:
    def __init__(self):
        self.nodes = {} # Membuat dictionary kosong untuk menyimpan adjacency list graph.
                        # Nantinya setiap node akan punya daftar tetangga dan jaraknya.
    def tambah_edge(self, dari, ke, jarak):   # Fungsi untuk menambahkan hubungan antar node
        if dari not in self.nodes:  # Jika node asal belum ada di graph, buat list kosong dulu
            self.nodes[dari] = []
        if ke not in self.nodes: # Jika node tujuan belum ada di graph, buat list kosong dulu
            self.nodes[ke] = []

        self.nodes[dari].append((ke, jarak))  # Karena graph bersifat dua arah,
                                            # maka hubungan dimasukkan ke dua sisi
        self.nodes[ke].append((dari, jarak))


# Fungsi utama Dijkstra
def dijkstra(graph, start): # Membuat dictionary `dist` untuk menyimpan jarak terpendek
                            # dari titik awal ke semua node lain
    dist = {node: float('inf') for node in graph} # Awalnya semua jarak dianggap sangat jauh (tak hingga)
    prev = {node: None for node in graph}  # Membuat dictionary `prev` untuk mencatat jalur sebelumnya
                                        # supaya nanti jalur bisa dilacak kembali
    dist[start] = 0 # Jarak dari titik awal ke dirinya sendiri tentu bernilai 0
    pq = [(0, start)] # Membuat priority queue yang berisi pasangan (jarak, node)
                    # Node awal dimasukkan pertama kali dengan jarak 0

    while pq: # Selama masih ada node di antrean prioritas
        jarak, node = heapq.heappop(pq) # Mengambil node dengan jarak paling kecil saat ini
        if jarak > dist[node]: # Jika jarak ini ternyata lebih buruk
                            # dibanding yang sudah tersimpan  
            continue    # maka node dilewati saja

        for tetangga, bobot in graph[node]:  # Mengecek semua tetangga yang terhubung langsung
                                            # dengan node saat ini
            total = jarak + bobot # Menghitung total jarak baru
                                # dari start ke tetangga melalui node sekarang
            if total < dist[tetangga]: # Jika jalur baru lebih pendek 
                #dibanding jalur lama yang tersimpan
                dist[tetangga] = total # Update jarak terpendek ke tetangga tersebut
                prev[tetangga] = node # Simpan jejak node sebelumnya untuk pelacakan jalur
                heapq.heappush(pq, (total, tetangga))  # Masukkan tetangga ke antrean prioritas 
                #dengan jarak terbaru
    return dist, prev # Mengembalikan hasil jarak terpendek dan jejak jalurnya

def ambil_jalur(prev, start, tujuan): # Fungsi untuk mengambil jalur terpendek
    jalur = [] # Membuat list kosong untuk menyimpan urutan jalur
    sekarang = tujuan # Mulai dari tujuan, kita akan melacak kembali ke start menggunakan `prev`

    while sekarang:
        jalur.append(sekarang) # Menambahkan node sekarang ke jalur
        sekarang = prev[sekarang]  # Bergerak ke node sebelumnya
            
    jalur.reverse()  # Karena jalur dibuat dari belakang,
                    # maka dibalik agar urut dari start ke tujuan
                    # Jika jalur tidak valid (misalnya tujuan tidak bisa dicapai dari start),
                    # maka jalur yang dihasilkan akan tetap kosong atau tidak lengkap.    
    return jalur


# Data graph
graph = {
    'A': [('B', 3.6), ('C', 1.8), ('D', 2.9)],

    'B': [('A', 3.6), ('C', 4.9), ('E', 7.3),
          ('H', 5.9), ('K', 9.1)],

    'C': [('A', 1.8), ('B', 4.9), ('D', 3.2)],

    'D': [('A', 2.9), ('C', 3.2), ('E', 2.8)],

    'E': [('B', 7.3), ('D', 2.8),
          ('F', 3.8), ('H', 4.7)],

    'F': [('E', 3.8), ('G', 4.6), ('I', 3.8)],

    'G': [('F', 4.6), ('I', 5.6), ('J', 7.5),
          ('L', 4.2), ('N', 5.0), ('O', 7.4)],

    'H': [('B', 5.9), ('E', 4.7),
          ('I', 1.4), ('J', 2.5)],

    'I': [('F', 3.8), ('G', 5.6),
          ('H', 1.4), ('J', 6.3)],

    'J': [('G', 7.5), ('H', 2.5),
          ('I', 6.3), ('K', 6.6), ('L', 4.5)],

    'K': [('B', 9.1), ('J', 6.6), ('L', 11)],

    'L': [('G', 4.2), ('J', 4.5),
          ('K', 11), ('M', 4.0), ('N', 3.8)],

    'M': [('L', 4.0), ('N', 4.5)],

    'N': [('G', 5.0), ('L', 3.8),
          ('M', 4.5), ('O', 11)],

    'O': [('G', 7.4), ('N', 11)]
}

nama_mixue = {
    'A': 'Tanjung Sedari',
    'B': 'Ampel',
    'C': 'Rajawali',
    'D': 'Demak',
    'E': 'Tidar',
    'F': 'Girilaya',
    'G': 'Royal Plaza',
    'H': 'Plaza Surabaya',
    'I': 'Karimun Jawa',
    'J': 'Karangmenjangan',
    'K': 'Mulyosari',
    'L': 'Jemursari',
    'M': 'Rungkut Lor',
    'N': 'Kutisari',
    'O': 'Grand Harvest'
}

# Jalankan program
start = 'A' # Menentukan titik awal
tujuan = 'O' # Menentukan titik tujuan

dist, prev = dijkstra(graph, start)  # Menjalankan algoritma Dijkstra
                                    # untuk mencari jarak terpendek

jalur = ambil_jalur(prev, start, tujuan) # Mengambil urutan jalur terpendek
                                        # dari start ke tujuan

print("="*49)
print("HASIL ALGORITMA DIJKSTRA")
print("="*49)

print(f"Titik Awal   : {start} (Mixue {nama_mixue[start]})")
print(f"Titik Tujuan : {tujuan} (Mixue {nama_mixue[tujuan]})")
print("-"*49)

print("Jalur Terpendek :\n")

for i in range(len(jalur)):
    node = jalur[i]
    if i == 0:
        print(f"   {node} ({nama_mixue[node]})")
    else:
        print(f"   -> {node} ({nama_mixue[node]})")

print("\n" + "-"*49)
print(f"Total Jarak  : {round(dist[tujuan], 2)} km")
print("="*49)


#=========================
#          BFS
#=========================
from collections import deque  # import deque dari collections untuk membuat antrian (queue)

# FUNGSI BFS
def bfs(graph, start, tujuan): # fungsi bfs digunakan untuk mencari jalur dari node awal ke tujuan
    queue = deque([[start]]) # queue/antrian diisi dengan jalur awal
                            # bentuknya list di dalam list karena yang disimpan adalah jalur lengkap
    visited = set() # set untuk mencatat node yang sudah pernah dikunjungi

    while queue:   # program akan terus berjalan selama queue masih ada isinya
        jalur = queue.popleft()  # ambil jalur paling depan dari antrian
        node = jalur[-1]  # ambil node terakhir dari jalur tersebut
                        # karena node terakhir adalah posisi sekarang

        if node == tujuan:  # kalau node sekarang sama dengan tujuan
            return jalur # kembalikan jalur yang ditemukan

        if node not in visited:  # kalau node belum pernah dikunjungi
            visited.add(node)   # tandai node sebagai sudah dikunjungi

            for tetangga, _ in graph[node]:  # cek semua tetangga dari node sekarang
                jalur_baru = list(jalur)  # salin jalur lama supaya jalur asli tidak berubah
                jalur_baru.append(tetangga)  # tambahkan tetangga ke jalur baru
                queue.append(jalur_baru) # masukkan jalur baru ke antrian
                                        # nanti akan dicek pada giliran berikutnya

    return None  # kalau tidak ada jalur menuju tujuan


# DATA GRAPH
graph = {
    'A': [('B', 3.6), ('C', 1.8), ('D', 2.9)],

    'B': [('A', 3.6), ('C', 4.9), ('E', 7.3),
          ('H', 5.9), ('K', 9.1)],

    'C': [('A', 1.8), ('B', 4.9), ('D', 3.2)],

    'D': [('A', 2.9), ('C', 3.2), ('E', 2.8)],

    'E': [('B', 7.3), ('D', 2.8),
          ('F', 3.8), ('H', 4.7)],

    'F': [('E', 3.8), ('G', 4.6), ('I', 3.8)],

    'G': [('F', 4.6), ('I', 5.6), ('J', 7.5),
          ('L', 4.2), ('N', 5.0), ('O', 7.4)],

    'H': [('B', 5.9), ('E', 4.7),
          ('I', 1.4), ('J', 2.5)],

    'I': [('F', 3.8), ('G', 5.6),
          ('H', 1.4), ('J', 6.3)],

    'J': [('G', 7.5), ('H', 2.5),
          ('I', 6.3), ('K', 6.6), ('L', 4.5)],

    'K': [('B', 9.1), ('J', 6.6), ('L', 11)],

    'L': [('G', 4.2), ('J', 4.5),
          ('K', 11), ('M', 4.0), ('N', 3.8)],

    'M': [('L', 4.0), ('N', 4.5)],

    'N': [('G', 5.0), ('L', 3.8),
          ('M', 4.5), ('O', 11)],

    'O': [('G', 7.4), ('N', 11)]
}

nama_mixue = {
    'A': 'Tanjung Sedari',
    'B': 'Ampel',
    'C': 'Rajawali',
    'D': 'Demak',
    'E': 'Tidar',
    'F': 'Girilaya',
    'G': 'Royal Plaza',
    'H': 'Plaza Surabaya',
    'I': 'Karimun Jawa',
    'J': 'Karangmenjangan',
    'K': 'Mulyosari',
    'L': 'Jemursari',
    'M': 'Rungkut Lor',
    'N': 'Kutisari',
    'O': 'Grand Harvest'
}

start = 'A' # node awal pencarian
tujuan = 'O' # node tujuan yang ingin dicari

hasil = bfs(graph, start, tujuan) # jalankan fungsi bfs untuk mencari jalur dari node awal ke tujuan

print("="*49)
print("                HASIL BFS")
print("="*49)

print(f"Titik Awal   : {start} (Mixue {nama_mixue[start]})")
print(f"Titik Tujuan : {tujuan} (Mixue {nama_mixue[tujuan]})")
print("-"*49)

print("Jalur BFS :\n")

for i in range(len(hasil)):
    node = hasil[i]
    if i == 0:
        print(f"   {node} ({nama_mixue[node]})")
    else:
        print(f"   -> {node} ({nama_mixue[node]})")

print("\n" + "-"*49)
print(f"Jumlah Langkah : {len(hasil)-1}")
print("="*49)

    
#=========================  
#      DFS (REKURSIF)
#=========================
def dfs(graph, node, tujuan, visited=None, jalur=None): # fungsi dfs untuk mencari jalur dari node awal ke tujuan

    if visited is None: # jika visited belum ada, buat set kosong
        visited = set()   # untuk menandai node yang sudah dikunjungi

    if jalur is None: # jika jalur belum ada, buat list kosong
        jalur = []        # untuk menyimpan jalur perjalanan

    visited.add(node)  # tandai node sekarang sudah dikunjungi
    jalur.append(node)   # masukkan node sekarang ke jalur

    if node == tujuan:  # jika node sekarang adalah tujuan
        return jalur      # kembalikan jalur yang ditemukan

    for tetangga, _ in graph[node]: # periksa semua tetangga dari node sekarang
        if tetangga not in visited: # jika tetangga belum pernah dikunjungi
            hasil = dfs(graph, tetangga, tujuan, visited, jalur) # lakukan DFS lagi ke tetangga tersebut

            if hasil:  # jika tujuan ditemukan
                return hasil

    jalur.pop()     # jika jalan buntu (dead end)
                    # hapus node terakhir dari jalur (backtracking)

    return None  # jika tidak ada jalur ditemukan


# DATA GRAPH
graph = {
    'A': [('B', 3.6), ('C', 1.8), ('D', 2.9)],

    'B': [('A', 3.6), ('C', 4.9), ('E', 7.3),
          ('H', 5.9), ('K', 9.1)],

    'C': [('A', 1.8), ('B', 4.9), ('D', 3.2)],

    'D': [('A', 2.9), ('C', 3.2), ('E', 2.8)],

    'E': [('B', 7.3), ('D', 2.8),
          ('F', 3.8), ('H', 4.7)],

    'F': [('E', 3.8), ('G', 4.6), ('I', 3.8)],

    'G': [('F', 4.6), ('I', 5.6), ('J', 7.5),
          ('L', 4.2), ('N', 5.0), ('O', 7.4)],

    'H': [('B', 5.9), ('E', 4.7),
          ('I', 1.4), ('J', 2.5)],

    'I': [('F', 3.8), ('G', 5.6),
          ('H', 1.4), ('J', 6.3)],

    'J': [('G', 7.5), ('H', 2.5),
          ('I', 6.3), ('K', 6.6), ('L', 4.5)],

    'K': [('B', 9.1), ('J', 6.6), ('L', 11)],

    'L': [('G', 4.2), ('J', 4.5),
          ('K', 11), ('M', 4.0), ('N', 3.8)],

    'M': [('L', 4.0), ('N', 4.5)],

    'N': [('G', 5.0), ('L', 3.8),
          ('M', 4.5), ('O', 11)],

    'O': [('G', 7.4), ('N', 11)]
}

nama_mixue = {
    'A': 'Tanjung Sedari',
    'B': 'Ampel',
    'C': 'Rajawali',
    'D': 'Demak',
    'E': 'Tidar',
    'F': 'Girilaya',
    'G': 'Royal Plaza',
    'H': 'Plaza Surabaya',
    'I': 'Karimun Jawa',
    'J': 'Karangmenjangan',
    'K': 'Mulyosari',
    'L': 'Jemursari',
    'M': 'Rungkut Lor',
    'N': 'Kutisari',
    'O': 'Grand Harvest'
}

start = 'A' # node awal
tujuan = 'O' # node tujuan

hasil = dfs(graph, start, tujuan) # jalankan fungsi dfs

print("="*49)
print("                HASIL DFS")
print("="*49)

print(f"Titik Awal   : {start} (Mixue {nama_mixue[start]})")
print(f"Titik Tujuan : {tujuan} (Mixue {nama_mixue[tujuan]})")
print("-"*49)

print("Jalur DFS :\n")

for i in range(len(hasil)):
    node = hasil[i]
    if i == 0:
        print(f"   {node} ({nama_mixue[node]})")
    else:
        print(f"   -> {node} ({nama_mixue[node]})")

print("\n" + "-"*49)
print(f"Jumlah Langkah : {len(hasil)-1}")
print("="*49)