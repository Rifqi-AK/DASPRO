# Nama : Rifqi Alfyanto K.
# Kelompok : Orion 
# Kode pesrta : ORN-10
while True:
    print("--- Menu Biodata ---")
    print("1. Isi Biodata ")
    print("2. Tampilkan Biodata")
    print("3. Keluar")
    Pilihan = input("Pilih (1/2/3): ")

    if Pilihan == "1" :
      Biodata ={
        "Nama" : input("Masukkan Nama Lengkap: "),
        "Kelas" : input("Masukkan Nama Kelas: "),
        "Prodi" : input("Masukkan Nama Prodi: "),
        "Umur" : input("Masukkan Umur Anda Sekarang: "),
        "No.Telp" : input("Masukkan No.Telp: ")
        }
    
    elif Pilihan == "2" :   
        print("Biodata")
        for x, y in Biodata.items():
            print(x,":",y)
        
    elif Pilihan == "3":
        print("Terima kasih telah menggunakan program ini")
        break
    
    else: 
        print("Pilihan tidak valid. Silahkan masukkan angka 1, 2, atau 3: ")