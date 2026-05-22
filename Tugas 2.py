# Program menghitung jumlah karakter dalam data kata menggunakan for loop

data_kata = ["algoritma", "komputer", "python", "jaringan", "Dausssss", "internet", "praktek_pemrograman"]

for kata in data_kata:
    jumlah = len(kata)
    print(kata, "terdiri dari", jumlah, "karakter")