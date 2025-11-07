#Kasus 1
hobi_A = {"membaca", "berenang", "musik", "traveling"}
hobi_B = {"musik", "gaming", "traveling", "fotografi"}

#no ke 1
c = hobi_A.union(hobi_B)
print(c)

#no ke 2
d = hobi_A.intersection(hobi_B)
print(d)

#no ke 3
e = hobi_A.difference(hobi_B)
print(e)

#no ke 4
print("gaming" in hobi_A)

#kasus 2
semester_1 = {"matematika","Pemrogaman Dasar","Bahasa Inggris", "Sistem Digital"}
semester_2 = {"Pemrogaman Dasar", "Basis Data", "Bahasa Inggris", "Jaringan Komputer"}

#no ke 1
f = semester_1.intersection(semester_2)
print(f)

#no ke 2
g = semester_1.union(semester_2)
print(g)

#no ke 3
h = semester_2.difference(semester_1)
print(h)

#kasus no 3
hari_pertama = {"Andi", "Budi", "Citra", "Dewi", "Eka"} 
hari_kedua = {"Budi", "Citra", "Fajar", "Gita", "Andi"}

#no ke 1
i = hari_pertama.intersection(hari_kedua)
print("Yang hadir di kedua harinya:",i) 

#no ke 2
j = hari_pertama.symmetric_difference(hari_kedua)
print("Yang hadir di satu hari kerja:",j)

#no ke 3
k = hari_pertama.union(hari_kedua)
print("jumlah total peserta unik:" ,len(k))

#kasus 4
kalimat = "python adalah bahasa pemograman yang mudah dan python sangat populer"

#no ke 1
kalimat_bagi= set(kalimat.split())
print(kalimat_bagi)

#no ke 2 
print(len(kalimat_bagi))

#no ke 3
print("java" in kalimat_bagi)

#kasus 5
cabang_A ={"beras", "gula", "minyak", "kopi", "susu"}
cabang_B ={"beras", "gula", "teh", "kopi", "cokelat"}

#no ke 1
l = cabang_A.intersection(cabang_B)
print("produk yang ada di kedua cabang:", l)

#no ke 2
m = cabang_A.difference(cabang_B)
print("Produk hanya di cabang A:",m)

#no ke 3
n = cabang_A.union(cabang_B)
print("semua produk yang ada:", n)
