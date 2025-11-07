# Nama : Rifqi Alfyanto K.
# Kelompok : Orion 
# Kode pesrta : ORN-10

kalimat = input("Masukkan sebuah kalimat: ").strip()

while True:
    print("--- Menu Operasi Kalimat ---")
    print("1. Hitung jumlah kata dalam kalimat")
    print("2. Tampilkan kalimat dalam huruf kapital semua")
    print("3. Balik urutan kata dalam kalimat")
    print("4. Keluar")
    pilihan = input("Pilih operasi (1/2/3/4): ")

    if pilihan == '1':
       kata_kata = kalimat.split()
       jumlah = len(kata_kata)
       print(f"Jumlah kata dalam kalimat adalah: **{jumlah}**")

    elif pilihan == '2':
      kapital = kalimat.upper()
      print(f"Kalimat dalam huruf kapital semua: **{kapital}**")
    
    elif pilihan == '3':
      kata_kata = kalimat.split()
      kata_kata_terbalik = kata_kata[::-1]
      terbalik = ' '.join(kata_kata_terbalik)
      print(f"Urutan kata dalam kalimat dibalik: **{terbalik}**")
    
    elif pilihan == '4':
      print("Terima kasih telah menggunakan program ini. Sampai jumpa!")
      break
    
    else:
      print("Pilihan tidak valid. Silakan masukkan angka 1, 2, 3, atau 4.")
