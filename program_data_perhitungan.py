import math as m

angka = []
def akumulasi (angka:int):
    tambah = 0
    for i in range(len(angka)):
        tambah+= angka[i]
    return tambah

def akumulasi_pangkat(angka:float):
    pangkat = 0
    for i in range(len(angka)):
        pangkat = pangkat+(angka[i]**2) 
    return pangkat

n = int(input("Jumlah data :"))
num = 0
for i in range(n):
    num += 1
    data = float(input(f"Masukkan angka {num} :"))
    angka.append(data)


# perhitungan 
ratarata_data = akumulasi(angka)/n
pangkat_jumlah = akumulasi_pangkat(angka)
jumlah_pangkat = (akumulasi(angka)**2)
a = (n*pangkat_jumlah) - jumlah_pangkat #suku atas 
b = n*(n-1) #suku bawah
delta = m.sqrt(abs(a/b))
rn = (delta/ratarata_data)*100
ks = 100 - rn

 # Menampilkan hasil 
print(f"Rata-rata data : {ratarata_data:.2f}")
print(f"Pangkat jumlah data : {pangkat_jumlah:.2f}")
print(f"Jumlah pangkat data : {jumlah_pangkat:.2f}")
print(f"delta : {delta:.2f}")
print(f"Rn : {rn:.2f}")
print(f"KS : {ks:.2f}")

print(angka)
print(akumulasi(angka))
print(akumulasi_pangkat(angka))

    # iscontinue = input("Apakah masih lanjut (y/n):").lower()
    # if iscontinue == "n":
    #     break
    