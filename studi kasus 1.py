#STUDI KASUS
print("STUDI KASUS 1")
def linear_search(arr, target):
    for i in range (len(arr)):
        if arr[i] == target:
            return i
    return -1
data= [70, 75, 80, 85, 90, ]
angka_dicari = 75 #target
hasil = linear_search(data, angka_dicari)
print(data)
if hasil !=-1:
    print("angka", angka_dicari, " ada di indeks ke -", hasil)
else:
    print("angka tidak ditemukan")