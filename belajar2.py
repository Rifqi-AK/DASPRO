#contph functiom 
def penjumlahan(a,b) :
    hasil = a + b
    print(hasil)
    return hasil

penjumlahan(2,3)

def greeting(nama):
    print(f"Halo{nama}")

greeting ("sasa")

globalVar = 10
def globalFunction():
    print()

def lokalFunction():
    lokalVar=3


def funcPertama(): #membuat funcion
    print("perintah ini menggunakan function")

funcPertama() #memanggil function


def greeting(nama):
    print(f"Halo {nama}")

greeting ("Rifqi")
greeting ("Gio")

def ganjilgenap(a):
    if a % 2 == 0 :
        print("Genap")
    else:
        print("ganjil")

def funcArgs(*angka):
    print(f"Angka Terakhir {angka[-1]}")

funcArgs(1,2,3,4,5,6,7,8)

def funcArgs(*angka):
    print(f"Angka yang dimasukan {angka[:]}")

funcArgs(1,2,3,4,5,6,7,8)

def funcKwargs(**angka):
    print(f"Angka yang dimasukan {angka['ketiga']}")


def namaBuah(buah):
    for i in buah:
        print(i)

buah = ["apel","anggur","jeruk", "mangga"]

namaBuah(buah)

def luasPersegi(sisi):
    return sisi * sisi
print(luasPersegi(5))

def kosong():
    pass
#untuk menhindari eror