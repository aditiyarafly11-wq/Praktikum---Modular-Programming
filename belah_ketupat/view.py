import os

from belah_ketupat.core import hitung_keliling, hitung_luas


def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Belah Ketupat")
        print("-" * 26)
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Kembali")

        pilihan: int = int(input("Masukkan opsi: "))

        match pilihan:
            case 1:
                sisi: float = float(input("Masukkan nilai sisi: "))
                print(f"Keliling Belah Ketupat = {hitung_keliling(sisi)}")
                input("Tekan Enter untuk lanjut...")
            case 2:
                diagonal_1: float = float(input("Masukkan nilai diagonal 1: "))
                diagonal_2: float = float(input("Masukkan nilai diagonal 2: "))
                print(f"Luas Belah Ketupat = {hitung_luas(diagonal_1, diagonal_2)}")
                input("Tekan Enter untuk lanjut...")
            case 0:
                os.system("cls" if os.name == "nt" else "clear")
                break
            case _:
                print("Pilihan tidak sesuai. Silakan ulangi lagi.")
