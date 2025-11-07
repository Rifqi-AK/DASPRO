#No2
Gender = input("Jenis Kelamin Pria/Wanita: ")
Umur = int(input("Masukkan umur: "))
tb = int(input("Masukkan tinggi badan: "))
iq = int(input("Masukkan iq: "))

if(Umur <= 25 and Umur >= 18):
    if(Gender == "Pria" and tb >= 175):
        if(iq >= 130):
            print("Bisa Menjadi model")
    if(Gender == "Wanita" and tb >= 170):
        if(iq >= 130):
            print("bisa menjadi model")
else :
    ("tidak bisa menjadi model")