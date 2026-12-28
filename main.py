import clearscreen
import GameTebakAngka
import manajemen_kontak
import Simple_kalkulator
import quiz_game

def welcome():
    print("="*50)
    print("Welcome to my mini Project fundamental python")
    print("="*50)
    username = input("Saya bisa panggil anda apa? ")
    clearscreen.clear_screen()
    dashboard(username)

def dashboard(username):
    print("="*50)
    print("Welcome to my mini Project fundamental python")
    print(f"Apa kabar {username}")
    print("="*50)
    print()

    while True : 
        print("Apa yang ingin Anda lakukan?" \
        "\n 1.Kalkulator Sederhana" \
        "\n 2.Game tebak angka" \
        "\n 3.Manajemen kontak" \
        "\n 4.Quiz" \
        "\n 5.Exit")
        doing = input(": ")


        if doing == "1":
            Simple_kalkulator.kalkulator()
            clearscreen.clear_screen()

        elif doing == "2":
            GameTebakAngka.tebakangka()
            clearscreen.clear_screen()

        elif doing == "3":
            manajemen_kontak.manajemen_kontak()
            clearscreen.clear_screen()

        elif doing == "4":
            quiz_game.quiz()
            clearscreen.clear_screen()
            
        elif doing == "5":
            print(f"sampai Jumpa lain kali {username}")
            break

        else :
            print("Pilihan tidak valid")
            continue




welcome()