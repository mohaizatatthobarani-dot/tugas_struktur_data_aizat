# Program Sequential Search untuk mencari huruf "a" dalam kata "aizat"

kata = "aizat"
cari = "a"
ditemukan = False

for i in range(len(kata)):
    if kata[i] == cari:
        print(f"Huruf '{cari}' ditemukan pada indeks ke-{i}")
        ditemukan = True
        break

if not ditemukan:
    print(f"Huruf '{cari}' tidak ditemukan")
    
