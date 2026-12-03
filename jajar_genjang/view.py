import os

from jajar_genjang.core import hitung_keliling, hitung_luas


def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Jajar Genjang")
        print("-" * 26)
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Kembali")

        pilihan: int = int(input("Masukkan opsi: "))

        match pilihan:
            case 1:
                alas: float = float(input("Masukkan nilai alas: "))
                sisi_miring: float = float(input("Masukkan nilai sisi miring: "))
                print(f"Keliling Jajar Genjang = {hitung_keliling(alas, sisi_miring)}")
                input("Tekan Enter untuk lanjut...")
            case 2:
                alas: float = float(input("Masukkan nilai alas: "))
                tinggi: float = float(input("Masukkan nilai tinggi: "))
                print(f"Luas Jajar Genjang = {hitung_luas(alas, tinggi)}")
                input("Tekan Enter untuk lanjut...")
            case 0:
                os.system("cls" if os.name == "nt" else "clear")
                break
            case _:
                print("Pilihan tidak sesuai. Silakan ulangi lagi.")
