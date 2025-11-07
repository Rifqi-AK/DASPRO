a = {"apel","jeruk","ceri","durian"}
b = {"strawberry","blueberry","apel","jeruk"}
#print(a)
#for item in a:
  #  print(item) menampilkan seluruh item yang ada perbaris
#print(len(a)) mencari banyak data
#a.add("semangka") menambah item
#c = a

#c = a.update(b)
#print(c)
#a.intersection_update(b) #menampilkan item yang sama
# c= a.intersection(b) print(c) #disimpan dulu jadi data lama masih ada 
#a.symetric_difference_update(b)
C = a.symetric_difference(b)
print(C)
