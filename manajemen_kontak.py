def manajemen_kontak():
    import json
    import os

    def clear_screen():
        os.system('cls' if os.name == 'nt' else 'clear')

    try:
        with open("kontak.json", "r") as file:
            kontak = json.load(file)

    except FileNotFoundError:
        kontak = {}

    def DaftarKontak():
        print()
        print("===== Daftar Kontak =====")
        print("Nama  Nomor")
        for name, nomor in kontak.items():
            print(name,nomor)
        print()
            

    def TambahKontak():
        while True:
            print()
            print("===== Tambah Kontak =====")
            tambah_berapa = (int(input("Berapa Kontak yang ingin anda Tambahkan?")))
            if tambah_berapa > 0 :
                for _ in range(tambah_berapa):
                    tambah = input("Tambahkan Nama kontak :").lower()
                    if tambah in kontak:
                        print("Nama sudah tersedia")
                        print()
                    else :
                        nomor = input("Masukan nomor kontaknya : ")
                        kontak[tambah] = nomor
                        with open("kontak.json", "w") as file:
                            json.dump(kontak, file, indent=4)
                        print("Kontak berhasil di tambahkan")
                        print()
                        return
            else :
                return

    def HapusKontak():
        while True:            
            print()
            print("===== Hapus Kontak =====")
            hapus = input("Masukan Nama kontak yang ingin di hapus " \
            "\n (ketik exit untuk keluar)" \
            "\n: ").lower()
            if hapus == "exit":
                return
            elif hapus not in kontak:
                print("Nama tidak tersedia")
                print()
            else: 
                del kontak[hapus]
                with open("kontak.json", "w") as file:
                    json.dump(kontak, file, indent=4)
                print("Kontak berhasil di hapus")
                print()
                return

    def CariKontak():
        while True:
            print("===== Cari Kontak =====")
            cari = input("masukan Nama Kontak yang ingin dicari" \
            "\n :").lower()
            if cari in kontak:
                print()
                print("Kontak ditemukan!")
                print(cari, ":", kontak[cari])
                print()
                return
            else : 
                print()
                print("KONTAK TIDAK DITEMUKAN")

    loop = "y"
    while loop == "y":
        print()
        print("="*38)
        print("="*10,"Manajemen Kontak","="*10)
        print()
        print("apa yang ingin anda lakukan?" \
        "\n 1. Lihat daftar kontak" \
        "\n 2. Mencari Kontak" \
        "\n 3. Menambah Kontak " \
        "\n 4. Menghapus Kontak" \
        "\n 5. Exit")
        print()
        lakukan = input("(1/2/3/4/5):").lower()

        if lakukan == "1":
            clear_screen()
            DaftarKontak()
        elif lakukan == "2":
            clear_screen()
            CariKontak()
        elif lakukan == "3":
            clear_screen()
            TambahKontak()
        elif lakukan == "4":
            clear_screen()
            HapusKontak()
        elif lakukan == "5" or lakukan == "exit":
            clear_screen()
            print("SAMPAI JUMPA")
            loop = "n"
            return
        else :
            print()
            print("TIDAK VALID")


