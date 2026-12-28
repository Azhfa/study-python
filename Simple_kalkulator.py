def kalkulator():
    def tambah(a,b):
        return a + b
    def kurang(a,b):
        return a - b
    def kali(a,b):
        return a * b
    def bagi(a,b):
        if b == 0:
            print("angka tidak bisa dibagi 0")
            return
        else :
            return a / b

    ulang = "y"
    while ulang != "n":
        print("================================")
        print("===========Kalkulator===========")
        angka1 = float(input("Masukan angka pertama : "))
        operasi = input("Masukan Operasi (+,-,*,/) : ")
        angka2 = float(input("Masukan angka ke dua : "))

        if operasi == "+":
            print(f"{angka1} + {angka2} = {tambah(angka1,angka2)}")
        elif operasi == "-":
            print(f"{angka1} - {angka2} = {kurang(angka1,angka2)}")
        elif operasi == "*":
            print(f"{angka1} * {angka2} = {kali(angka1,angka2)}")
        elif operasi == "/":
            if angka2 == 0:
                print("Pembagian tidak valid")
            else:
                print(f"{angka1} / {angka2} = {bagi(angka1,angka2)}")        
        else :
            print("OPERASI TIDAK VALID")

        ulang = input("apakah ingin mengulanginya? y/n :").lower()
        if ulang == "n":
            print("sampai jumpa lain kali")
            return

