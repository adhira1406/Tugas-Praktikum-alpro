# display.py

def print_result(principal, rate, years, ci, si):
    """Menampilkan hasil perhitungan tabungan dengan format yang rapi."""
    print("=== Program Kalkulator Bunga Tabungan ===")
    print(f"Saldo Awal\t\t : ¥{principal:,.1f}")
    print(f"Bunga Tahunan\t\t : {rate * 100:.1f}%")
    print(f"Lama Menabung\t\t : {years} tahun")
    print("-" * 45)
    print(f"Nilai Akhir (Bunga Majemuk)  : ¥{ci:,.2f}")
    print(f"Nilai Akhir (Bunga Sederhana): ¥{si:,.2f}")
    print("=" * 45)