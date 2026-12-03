import os

from segi_enam.core import hitung_keliling, hitung_luas


def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Segi Enam Beraturan")
        print("-" * 26)
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Kembali")

        pilihan: int = int(input("Masukkan opsi: "))

        match pilihan:
            case 1:
                sisi: float = float(input("Masukkan nilai sisi: "))
                print(f"Keliling Segi Enam Beraturan = {hitung_keliling(sisi)}")
                input("Tekan Enter untuk lanjut...")
            case 2:
                sisi: float = float(input("Masukkan nilai sisi: "))
                print(f"Luas Segi Enam Beraturan = {hitung_luas(sisi)}")
                input("Tekan Enter untuk lanjut...")
            case 0:
                os.system("cls" if os.name == "nt" else "clear")
                break
            case _:
                print("Pilihan tidak sesuai. Silakan ulangi lagi.")
