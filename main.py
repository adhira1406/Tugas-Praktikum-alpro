# main.py

import interest
import display

def main():
    print("=== Program Kalkulator Bunga Tabungan ===")

    try:
        principal = float(input("Masukkan saldo awal (contoh: 80000): "))
        rate = float(input("Masukkan bunga tahunan (misal 5% -> 0.05): "))
        years = int(input("Masukkan lama menabung (tahun): "))
    except ValueError:
        print("Input tidak valid! Harap masukkan angka.")
        return

    ci = interest.compound_interest(principal, rate, years)
    si = interest.simple_interest(principal, rate, years)

    print()
    display.print_result(principal, rate, years, ci, si)

if __name__ == "__main__":
    main()