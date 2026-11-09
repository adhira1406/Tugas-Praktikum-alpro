# interest.py
def compound_interest(principal, rate, time):
    """Menghitung NIlai Akhir dengan Bunga Majemuk """
    return principal * ((1 + rate) ** time)

def simple_interest(principal, rate, time):
    """Menghitung Nilai Akhir dengan Bunga Sederhana"""
    return principal + (principal * rate *time)