import numpy as np

nilai_siswa = np.array([80, 85, 92, 65, 71, 88, 75, 90, 82, 68,
                        77, 83, 95, 59, 70, 81, 87, 74, 91, 63,
                        79, 84, 93, 60, 76, 89, 72, 86, 94, 61])
nilai_urut = np.sort(nilai_siswa)[::-1]
nilai_tertinggi = nilai_urut[0:5]
print(f"Nilai siswa : {nilai_siswa}")
print(f"Nilai siswa berurut : {nilai_urut}")
print(f"Nilai 5 siswa tertinggi: {nilai_tertinggi}")