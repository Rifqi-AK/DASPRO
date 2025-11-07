#no4
hari = input("masukkan hari: ")
penonton = input("Kategori dewasa/mahasiswa/anak-anak: ")

if(hari == "senin" or hari == "selasa" or hari == "rabu" or hari == "kamis" or hari == "jumat"):
    if(penonton == "dewasa"):
        print("harga tiket Rp50000")
    elif(penonton == "mahasiswa"):
        print("harga tiket Rp40000")
    elif(penonton == "anak-anak"):
        print("harga tiket Rp30000")
    
if(hari == "sabtu" or hari == "minggu"):
    if(penonton == "dewasa"):
        print("harga tiket Rp70000")
    elif(penonton == "mahasiswa"):
        print("harga tiket Rp60000")
    elif(penonton == "anak-anak"):
        print("harga tiket Rp40000")
    
    