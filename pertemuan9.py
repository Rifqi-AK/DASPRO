"""""
def ganjilgenap(a = 2):
    if a % 2 == 0 :
        print("Genap")
    else:
        print("ganjil")

ganjilgenap()
ganjilgenap(3)
ganjilgenap(5)

def ganjilgenap(a):
    if a % 2 == 0 :
        print("Genap")
    else:
        print("ganjil")

ganjilgenap()
ganjilgenap(3)
ganjilgenap(5)

def ganjilgenap(*a):
    bilgenap = []
    bilganjil = []
    for i in a :
        if i % 2 == 0 :
            bilgenap.append(i)
        else:
            bilganjil.append(i)

a = int(input("masukkan beberapa angka"))
"""

#no1
def fibonacci(n):
    deret = []
    a,b = 0,1
    for i in range(n):
        deret.append(a)
        a, b = b, a + b
        return deret
jumlah = int(input("masukkan jumlah angka fibonacci: "))
hasil = fibonacci(jumlah)
print(hasil)

#no2
def Vtabung():
    hasil = 3.14*r*r*t
    return hasil

r = float(input("masukkan jari jari: "))
t = float(input("masukkan tinggi: "))
print(f"Volume tabung adalah {Vtabung()}")

#no3
def total_rata_rata(*a):
    total = sum(a)
    rata2 = total/len(a)
    return total, rata2
    
a_input = input("masukkan beberapa angka dengan pisahkan oleh koma : ")
a_list = [int(x) for x in a_input.split(",")]

total, rata2 = total_rata_rata(*a_list)
print(f"Total: {total}")
print(f"Rata-rata: {int(rata2)}") 