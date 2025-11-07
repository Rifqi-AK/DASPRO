for i in "Python" :
   print(f"Huruf:{i}")
    
for i in range(1,6) :
    print(i)

buah = ["apel", "belimbimg", "Ceri", "durian"]
for i in buah :
    print(f"Buah: {i}")

buah = ["apel", "belimbimg", "Ceri", "durian"]
for i in range(len(buah)):
    print(f"Buah: {buah[i]}")

angka = 0
while(angka < 8) :
    print(f"Angka sekarang : {angka}")
    angka += 1

angka = [1,2,3,4,5]

for i in angka :
    if i == 3:
        break
    print(i)

angka = [1,2,3,4,5]

for i in angka :
    if i == 3:
        continue
    print(i)

for i in range(10):
    print(i)

for i in range(2,6):
    print(i)

for i in range(0, 10, 2):
    print(i)

for i in range(10, 0, -1):
    print(i)

#nested loops : looping dalam looping
buah = ["apel", "belimbing", "ceri", "durian", "jeruk"]
angka = [1, 2, 3, 4, 5]
for i in buah :
    for j in angka :
        print(i)
        print(j)

string = "Rifqi"

for karakter in string:
    if karakter == "i":
        continue
    print(f"Huruf: {karakter}")

baris = 0
bintang  = 0

while baris < 10:
    if (bintang >= baris + 1) :
        print()
        baris += 1
        bintang = 0
        continue
    print("*", end="")
    bintang += 1

i = 0
while i < 10:
    print(i)
    i += 1
else:
    print(f"Nilai i sudah tidak memenuhi kondisi karena i = {i}")

list = ["apel", "anggur", "mangga", "jeruk","melon"]
for item in range(len(list)):
    print(list[item])

list = ["apel", "anggur", "mangga", "jeruk","melon"]
for item in list:
    print(item)

list = ["apel", "anggur", "mangga", "jeruk","melon"]
listBaru = []

for i in list:
    listBaru.append(i.upper())
print(listBaru)

tuple = ("apel", "anggur", "mangga", "jeruk", "melon")
for item in tuple:
    print(item)

tuple = ("apel", "anggur", "mangga", "jeruk", "melon")
for item in range(len(tuple)):
    print(tuple[item])

set = {"apel", "anggur", "mangga", "jeruk", "melon"}
for item in set:
    print(item)

kucing = {
    "nama" : "kuro",
    "umur" : 2,
    "ras" : "persian",
    "jantan" : True,
    "hobi" : ["makan", "tidur"]
}
for kunci in kucing :
    print(kunci)

kucing = {
    "nama" : "kuro",
    "umur" : 2,
    "ras" : "persian",
    "jantan" : True,
    "hobi" : ["makan", "tidur"]
}
for i in kucing :
    print(kucing[i])

kucing = {
    "nama" : "kuro",
    "umur" : 2,
    "ras" : "persian",
    "jantan" : True,
    "ucing = {hobi" : ["makan", "tidur"]
}

for x, y in kucing.items():
    print(x,y)

buah = ["apel", "anggur", "mangga", "jeruk", "melon"]
for x in buah:
    print (x)

x = 0
while x < 10:
    x += 1
    if i == 5 :
        continue
print(i)