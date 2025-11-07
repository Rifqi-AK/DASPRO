#Kasus 1 Daftar Nilai Mahasiswa
nilai = [78,85,62,90,70,88,95,60,72]

#jumlah mahasiswa
print("jumlah mahasiswa", len(nilai))

#rata rata nilai
print("Rata rata nilai", sum(nilai)/len(nilai))

#nilai terendah dan teringgi
print("nilai terendah", min(nilai))
print("nilai tertinggi", max(nilai))

#nilai lulus => 70
nilai.sort()
print("nilai lulus", nilai[2:10])

#Kasus 2 Data Belanja 
belanja = ["beras", "minyak", "gula", "kopi", "susu"]
print("belanjaan awal", belanja)

#Belanjaan ditambah teh
belanja.append("teh")
print(belanja)

#Belanjaan dikurang kopi
belanja.remove("kopi")
print(belanja)

#Belanjaan item ke 2 dan terakhir
print(belanja[1], "dan", belanja[-1])

#Belanjaan diurutkan berdasarkan abjad
belanja.sort()
print(belanja)

#Kasus3 Analisis Kehadiran
Kehadiran = [1,1,0,1,1,0,1]
print("Jumlah Hadir", Kehadiran.count(1))
print("Jumlah tidak Hadir", Kehadiran.count(0))

#Nilai hari ke 3 menjadi 1
Kehadiran[2]=1
print("Jumlah Hadir setelah perubahan", Kehadiran.count(1))
print("Jumlah tidak Hadir setelah perubahan", Kehadiran.count(0))

#Kasus4 
mahasiswa = ["andi", "budi", "citra", "dewi", "eka"]
print(mahasiswa[2])

#tambahan 2 nama ke dalam list
mahasiswa.extend(["fitri","gunawan"])
print(mahasiswa)

#hapus nama budi
mahasiswa.remove("budi")
print(mahasiswa)

#buat list baru dan hanya 3 nama 
print("List baru",mahasiswa[0:3])

#kasus5
transaksi = [50000, -20000, -15000, 30000, -10000]
print("saldo akhir", sum(transaksi))

#jumlah berapa kali pengeluaran
transaksi.sort()
pengeluaran = (transaksi[0:3])
print("jumlah pembelanjaan", len(pengeluaran))

#Transaksi baru
transaksi.append(-25000)

#transaksi terendah dan tertinggi
transaksi.sort(reverse=True)
print("semua transaksi", transaksi)