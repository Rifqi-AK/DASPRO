buah = ["apel", "jeruk", "ceri", "durian", "apel", "mangga"]
#ganti buah ceri
buah[2]="cherry"
#user input nama buah
x = input("masukan nama buah")
y = int(input("posisi list buah"))
buah.insert(y,x)
print(buah)

#urutkan item
buah.sort()
print(buah) 