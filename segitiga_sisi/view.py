import os

from segitiga_sisi.core import hitung_keliling, hitung_luas


def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Segitiga Sama Sisi")
        print("-" * 26)
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Kembali")

        pilihan: int = int(input("Masukkan opsi: "))

        match pilihan:
            case 1:
                sisi: float = float(input("Masukkan nilai sisi: "))
                print(f"Keliling Segitiga Sama Sisi = {hitung_keliling(sisi)}")
                input("Tekan Enter untuk lanjut...")
            case 2:
                sisi: float = float(input("Masukkan nilai sisi: "))
                print(f"Luas Segitiga Sama Sisi = {hitung_luas(sisi)}")
                input("Tekan Enter untuk lanjut...")
            case 0:
                os.system("cls" if os.name == "nt" else "clear")
                break
            case _:
                print("Pilihan tidak sesuai. Silakan ulangi lagi.")
