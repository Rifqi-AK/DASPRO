print("selamat datang di sistem")
print('Hallo kak' + str(input('siapa nama kamu')))

uang_saku = input('berapa uang di dompet kamu sekarang:')
uang_digital = input('berapa uang di e wallet kamu sekarang:')
total_uang = int(uang_saku) + int(uang_digital) 

print('jadi uang kamu sekarang ada:' + str(total_uang))

if total_uang >= 200_000:
    print('ternyata uang kamu banyak')
else:
    print('yahh kamu harus cari uang sepertinya')       