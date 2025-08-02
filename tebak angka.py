import random

angka_rahasia = random.randint(1,100)
ronde = 0
max_ronde = 10

print ("========== Tebak Angka =========")
print ("saya telah memilih satu angka dari 1 - 100!")
print ("maka tebak lah angka yang telah saya pilih")
print ("anda hanya memiliki kesempatan menebak angka " + str(max_ronde) + "kali")

while(ronde < max_ronde) :
    tebakan = int (input("tebakan kamu: "))
    ronde += 1

    if (tebakan < angka_rahasia):
        print("tebakan terlalu kecil!")
    elif (tebakan > angka_rahasia):
        print ("tebakan terlalu besar!")
    else :
        print ("selamat tebakan anda benar!!!")
        break