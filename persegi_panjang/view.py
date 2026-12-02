import subprocess

from persegi_panjang.core import hitung_keliling

def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Persegi Panjang")
        print("--------------------------")
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Keluar")

        pilihan: int = ( input("Masukkan opsi: ") )

        if pilihan == 0:
            subprocess.run("clear")
        else:
            panjang: int = int( input("Masukkan nilai panjang: ") )
            lebar: int = int( input("Masukkan nilai lebar: ") )

            match pilihan:
                case 1:
                    hitung_keliling(panjang, lebar)
                case _:
                    print("Pilihan tidak sesuai. Silakan ulangi lagi.")