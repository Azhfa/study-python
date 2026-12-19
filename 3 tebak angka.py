def tebakangka():
    import random
    

    print("="*20)
    print("tebak tebakan angka!")
    print("="*20)

    
    while True: 
        mulai = input("Apakah anda ingin memulai?(y/n)").lower()
        if mulai == "y" or mulai == "n":
            break
        else:
            print("SALAH WOIII")

    if mulai == "y":
        ulang = "y"
        while ulang == "y":
            percobaan = 0
            angka = random.randint(1, 100)
            while True:   
                try:
                    input_angka = int(input("Masukan angka tebakan: "))
                except ValueError:
                    print("masukan angka yang valid")
                    continue


                if input_angka < 0 or input_angka > 100:
                    print("masukan angka antara 1 dan 100!")
                    continue

                percobaan += 1
                if input_angka > angka :
                    print("Terlalu tinggi!")
                    print()
                
                elif input_angka < angka :
                    print("Terlalu rendah")
                    print()
                
                else:
                    print("Tebakan benar")
                    print(f"angka benar = {angka}")
                    print(f"percobaan yang dilakukan = {percobaan}")    
                    break

            while True :
                ulang = input("Mau ulang g?(y/n)").lower()
                if ulang == "n" or ulang == "y":
                    break
                else:
                    print("Salah huruf Woii")
            if ulang == "n":
                return
                        
                    
    elif mulai == "n":
        return     
          


tebakangka()