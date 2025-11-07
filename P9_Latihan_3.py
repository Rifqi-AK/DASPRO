#Rifqi Alfyanto K
#2508292

def hitung(jam_mulai, menit_mulai, detik_mulai, jam_selesai, menit_selesai, detik_selesai):
    waktu_mulai = jam_mulai * 3600 + menit_mulai * 60 + detik_mulai
    waktu_selesai = jam_selesai * 3600 + menit_selesai * 60 + detik_selesai 

    selisih = waktu_selesai - waktu_mulai

    jam = selisih // 3600
    sisa = selisih % 3600
    menit = sisa // 60
    detik = sisa % 60
    return jam, menit, detik

jam_mulai = int(input("Masukkan jam mulai : "))
menit_mulai = int(input("Masukkan menit mulai : "))
detik_mulai = int(input("Masukkan detik mulai : "))
jam_selesai = int(input("Masukkan jam selesai : "))
menit_selesai = int(input("Masukkan menit selesai : "))
detik_selesai = int(input("Masukkan detik selesai : "))

jam, menit, detik = hitung(jam_mulai, menit_mulai, detik_mulai, jam_selesai, menit_selesai, detik_selesai)
print(f"selisih : {jam} jam {menit} menit {detik} detik")
