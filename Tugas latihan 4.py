#No 1
number = [10,20,20,30,40,50,50,60]
number_set = set(number)
number_list = list(number_set)
number_list.sort()
print(number_list)

#No 2
students = {
    "Alice": "Computer Science",
    "Bob" : "Mathematics",
    "Charlie" : "Physics",
    "David" : "Computer Scince",
    "Eva" : "Mathematics"
}
macam_jurusan = list(students.values())
Search = input("Masukkan prodi yang ingin anda cari jumlahnya (setiap awal kata huruf kapital): ")
print("Prodi", Search, "sebanyak", macam_jurusan.count(Search))


#No 3
students_info = {
    "Alice": {"age" : 20, "major" : "Computer Science"},
    "Bob" : {"age" : 21, "major" : "Mathematics"},
    "Charlie" : {"age" : 19, "major" : "Physics"},
}
Pencarian = input("Masukkan nama yang anda cari (huruf awal kapital): ")
Umur = students_info[Pencarian]["age"]
Jurusan = students_info[Pencarian]["major"]
print("Umur", Pencarian, "adalah", Umur, "dan Prodi nya adalah", Jurusan )
