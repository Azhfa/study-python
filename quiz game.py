import json
import os
import random

def quiz():
    def clear_screen():
        os.system('cls' if os.name == 'nt' else 'clear')
    
    
    while True :
        print("="*40)
        print("Selamat datang di quiz game")
        print("="*40)
        print()
        
        print("apa yang ingin anda lakukan?"
        "\n1. Start game"
        "\n2. Exit")
        apa = input(": " )
     
        if apa == "1":
            clear_screen()
            ulang = "y"
            while ulang == "y":
                print("Pilih quiz yang ingin di mainkan : "
                "\n 1. Bank Soal ke 1"
                "\n 2. Bank Soal ke 2" \
                "\n 3. Kembali")
                Pilih_quiz = input(": ")

                if Pilih_quiz == "1":
                    try:
                        with open("soal1.json", "r") as file:
                            soal = json.load(file)       
                    except FileNotFoundError:
                        soal = {}
                    clear_screen()
                    
                elif Pilih_quiz == "2":
                    try :   
                        with open("soal2.json", "r") as file:
                            soal = json.load(file)
                    except FileNotFoundError:
                        soal = {}
                    clear_screen()

                elif Pilih_quiz == "3":
                    break

                else :
                    print("pilihan tidak valid")
                    continue

                if Pilih_quiz in {"1","2"}:
                    
                    if not soal:
                        print("Bank soal kosong atau tidak tersedia!")
                        continue
                    
                    
                    skor = 0
                    corect = 0
                    incorect = 0

                    random.shuffle(soal)
                    for i in soal:
                        print(i["pertanyaan"])
                        for key, value in i["pilihan"].items():
                            print(f"{key}.{value}")
                        while True:    
                            jawabanUser = input("Jawaban : ").upper()

                            if jawabanUser in ["jawaban"]:
                                break
                            else :
                                print("Jawaban tidak valid")

                        if jawabanUser == i["pilihan"]:
                            skor += 10
                            corect += 1
                        else :
                            skor += 0
                            incorect += 1
                        clear_screen()
                


                    print(f"Skor akhir anda adalah {skor}")
                    print(f"jawaban benar adalah {corect} soal")
                    print(f"jawaban salah adalah {incorect} soal")
                    print()

                while True:
                    ulang = input("apakah anda ingin ulang? (y/n) : ")
                    if ulang == "y" or ulang == "n":
                        break
                    else :
                     print("pilihan tidak valid. ulangi!")
                if ulang == "n":
                    break

        elif apa == "2":
            return

        else :
            clear_screen()
            print("pilihan tidak valid. Ulangi!")
quiz()