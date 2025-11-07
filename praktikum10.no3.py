import numpy as np

keuntungan = np.array([100000,170000,100000,200000,150000,150000,100000,
                       120000,130000,180000,300000,200000,100000,100000])
rata2 = np.mean(keuntungan)
keuntungan_min = np.min(keuntungan)
keuntungan_max = np.max(keuntungan)

hari_min = np.argmin(keuntungan)+1
hari_max = np.argmax(keuntungan)+1

print(f"rata-rata keuntungan toko : {rata2}")
print(f"keuntungan tertinggi {keuntungan_max} diperoleh pada hari ke {hari_max}")
print(f"keuntungan tertinggi {keuntungan_min} diperoleh pada hari ke {hari_min}")