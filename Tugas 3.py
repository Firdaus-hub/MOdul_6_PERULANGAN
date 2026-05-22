tinggi = int(input("Tinggi segitiga: "))

for i in range(tinggi):
    print(" " * (tinggi - i - 1) + str(i) * (2 * i + 1))