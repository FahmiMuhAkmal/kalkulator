# kalkulator.py - Kalkulator sederhana
from utilitas import format_hasil


# Menjumlahkan dua bilangan a dan b
def tambah(a, b):
    return a + b


# Blok utama: hanya berjalan bila file dijalankan langsung
if __name__ == "__main__":
    print("Kalkulator Sederhana")
    print(format_hasil("+", 2, 3, tambah(2, 3)))
