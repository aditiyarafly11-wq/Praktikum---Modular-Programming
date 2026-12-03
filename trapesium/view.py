import os

from trapesium.core import hitung_keliling, hitung_luas


def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Trapesium")
        print("-" * 26)
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Kembali")

        pilihan: int = int(input("Masukkan opsi: "))

        match pilihan:
            case 1:
                sisi_a: float = float(input("Masukkan nilai sisi a: "))
                sisi_b: float = float(input("Masukkan nilai sisi b: "))
                sisi_c: float = float(input("Masukkan nilai sisi c: "))
                sisi_d: float = float(input("Masukkan nilai sisi d: "))
                print(f"Keliling Trapesium = {hitung_keliling(sisi_a, sisi_b, sisi_c, sisi_d)}")
                input("Tekan Enter untuk lanjut...")
            case 2:
                sisi_a: float = float(input("Masukkan nilai sisi a: "))
                sisi_b: float = float(input("Masukkan nilai sisi b: "))
                tinggi: float = float(input("Masukkan nilai tinggi: "))
                print(f"Luas Trapesium = {hitung_luas(sisi_a, sisi_b, tinggi)}")
                input("Tekan Enter untuk lanjut...")
            case 0:
                os.system("cls" if os.name == "nt" else "clear")
                break
            case _:
                print("Pilihan tidak sesuai. Silakan ulangi lagi.")
