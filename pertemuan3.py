#LIST tipe data yang bisa memunculkan isi variable lebih dari 1
a = ["hiu", "gurame", "plankton", "paus"]
#index dibaca dari 0 bukan 1
a.append("cupang") #menambah index variable di akhir
a[2]="nila" #mengganti index Variable
a.insert(2,"lele") #menambah variable di index bebas
a.pop(4) #menghapus item dngan index
#List bisa menyimpan tipe data yang berbeda beda bahlan list itu sendiri
#contoh a = ["gurame", 12, true, 3.14]
#contoh a = [[a,12],[b,28]]
b = ["ayam", "bebek", "burung", "angsa"]
a.extend(b) #menambah item dari lst lainnya
a.sort() #mengurutkan item sesuai abjad
a.remove("ayam") #menghapus item dengan nama item  
#print(lent(a)) #menghitng banyak data

print(a)