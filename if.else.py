"""
#Operasi Penjumlahan
a = 2+3
print(a)

#Operasi Pengurangan
b = 10 - 8
print(b)

#Operasi Perkalian
c = 2*5
print(c)

#Operasi Pembagian 
print(17/5)

#Operasi Floor Division
print(17//5)

#Operasi Modulus
print(10%3)

#Operasi Eksponensial
print(2**5)

#Comparison 
#equal == 

print(2.0 == 2)
print(2 == 2)
print(3 ==2)

#not !=
print(2 != 2)
print(3 != 2)

#lebih besar > 
print(2 > 2)
print(3 > 2)

#lebih kecil <
print(2 < 2)
print(3 < 2) 
"""

#lebih besar sama dengan >= 
#lebih kecil sama dengan <=


"""
x = int(input("Masukkan Angka ke 1: "))
y = int(input("Masukkan Angka ke 2: "))

if x>y :
    print(a)
else : 
    print(b)
"""

#Assigment 
"""
x = 2
x+=2 x=x=2
x-=2 x=x-2
x*=2 X=x*2
X/=2 x=x/2
"""

#logical
x= 2
y= 0

#and (keduanya terpenuhi), 
#print(x > 0 and y > 0) false 


#or (salah satu terpenuihi),
#print( x > 0 or y > 0) true

#not (tidak ada yang terpenuhi)
#print(not (x > 0 and y > 0)) true

#in ,in not check variabel atau element
#x in/in not y 
#is, is not check variabel dan element
#x is/is not y 


nilai1 = int(input("masukkan nilai ulangan 1: "))
nilai2 = int(input("masukkan nilai ulangan 2: "))
if (nilai1 > 70 and nilai2 >70):
    print("lulus")

elif(nilai1 > 70 or nilai2 <= 70):
     print("MASIH bisa lulus")

else:
    print("NT Guys")