kucing = { 
    "nama":"takuro",
    "umur":2,
    "ras": "persian",
    "jantan" : True,
    "hobi" : ["makan", "tidur"]}

#print(kucing["nama"]) atau Print(kucing.get(nama))

def hitung_kata(kalimat):
  """Menghitung jumlah kata dalam kalimat."""
  # Memecah kalimat berdasarkan spasi dan menghilangkan string kosong
  kata_kata = kalimat.split()
  return len(kata_kata)

def kapital_semua(kalimat):
  """Mengubah kalimat menjadi huruf kapital semua."""
  return kalimat.upper()

def balik_urutan_kata(kalimat):
  """Membalik urutan kata dalam kalimat."""
  # Memecah kalimat menjadi list kata
  kata_kata = kalimat.split()
  # Membalik urutan list kata
  kata_kata_terbalik = kata_kata[::-1]
  # Menggabungkan kembali kata-kata menjadi sebuah kalimat dengan spasi
  return ' '.join(kata_kata_terbalik)

def main():
  """Fungsi utama program."""
  # Meminta input kalimat dari pengguna
  kalimat_input = input("Masukkan sebuah kalimat: ").strip()

  # Memastikan kalimat tidak kosong
  if not kalimat_input:
    print("Kalimat tidak boleh kosong. Program berhenti.")
    return

  while True:
    # Menampilkan menu
    print("\n--- Menu Operasi Kalimat ---")
    print("1. Hitung jumlah kata dalam kalimat")
    print("2. Tampilkan kalimat dalam huruf kapital semua")
    print("3. Balik urutan kata dalam kalimat")
    print("4. Keluar")

    pilihan = input("Pilih operasi (1/2/3/4): ")

    # Memproses pilihan pengguna
    if pilihan == '1':
      jumlah = hitung_kata(kalimat_input)
      print(f"\n✅ Hasil Operasi 1:")
      print(f"Jumlah kata dalam kalimat adalah: **{jumlah}**")
    elif pilihan == '2':
      kapital = kapital_semua(kalimat_input)
      print(f"\n✅ Hasil Operasi 2:")
      print(f"Kalimat dalam huruf kapital semua: **{kapital}**")
    elif pilihan == '3':
      terbalik = balik_urutan_kata(kalimat_input)
      print(f"\n✅ Hasil Operasi 3:")
      print(f"Urutan kata dalam kalimat dibalik: **{terbalik}**")
    elif pilihan == '4':
      print("👋 Terima kasih telah menggunakan program ini. Sampai jumpa!")
      break  # Keluar dari loop dan program
    else:
      print("❌ Pilihan tidak valid. Silakan masukkan angka 1, 2, 3, atau 4.")

# Menjalankan fungsi utama
if __name__ == "__main__":
  main()
