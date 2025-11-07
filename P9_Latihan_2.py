#Rifqi Alfyanto K
#2508292

def login():
    passwordBenar = "Latihan"
    percobaan = 3
    print("Login ke Daspro123")

    while percobaan > 0:
        password = input("Masukkan password : ")

        if password == passwordBenar:
            print("Selamat Kamu berhasil login!")
            break

        else :
            percobaan -= 1
            if percobaan > 0 :
                print("Password salah! Silahkan coba lagi!")
            else :
                print("Login Gagal! Akses Ditolak")

login()