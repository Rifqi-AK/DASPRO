#no3
Jenis_Kendaraan = input("jenis kendaraan mobil/motor: ")
Lama_Parkir = int(input("Berapa lama parkir dalam jam: "))
if(Jenis_Kendaraan=="motor"):
    if(Lama_Parkir >= 1 and Lama_Parkir <= 10):
        print("Biaya parkir: Rp",3000 + (Lama_Parkir - 1)*2000)
    elif(Lama_Parkir > 10):
        print("Biaya parkir: Rp20000")
    
elif(Jenis_Kendaraan=="mobil"):
    if(Lama_Parkir >= 1 and Lama_Parkir <= 10):
        print("Biaya parkir: Rp",5000 + (Lama_Parkir - 1)*3000)
    elif(Lama_Parkir > 10):
        print("Biaya parkir: Rp30000")