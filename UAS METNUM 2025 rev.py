import numpy as np

print("="*70)
print("ANALISIS REGRESI LINEAR")
print("Persentase Rumah Tangga Menurut Bahan Bakar - Papua Barat")
print("="*70)

# data
x = np.array([0, 1, 2, 3, 4])
tahun = np.array([2021, 2022, 2023, 2024, 2025])

listrik = np.array([0.89, 0.5, 0.39, 1.05, 4.03])
gas_elpiji = np.array([5.21, 6.01, 4.24, 2.82, 2.92])
minyak_tanah = np.array([65.88, 65.85, 63.79, 62.78, 62.39])
arang_briket = np.array([0, 0, 0.03, 0, 0])
kayu = np.array([27.34, 27.19, 31.04, 33, 30.37])
lainnya = np.array([0.68, 0.45, 0.51, 0.35, 0.28])

def hitung_regresi(x, y, nama):
    print(f"\n{nama}")
    print("-"*50)
    
    n = len(x)
    sum_x = np.sum(x)
    sum_y = np.sum(y)
    sum_xy = np.sum(x * y)
    sum_x2 = np.sum(x ** 2)
    
    # rumus
    m = (n * sum_xy - sum_x * sum_y) / (n * sum_x2 - sum_x ** 2)
    c = (sum_y - m * sum_x) / n
    prediksi = c + m * 5
    
    print(f"m = (n*sum_xy - sum_x*sum_y) / (n*sum_x2 - sum_x^2)")
    print(f"m = ({n}*{sum_xy:.2f} - {sum_x}*{sum_y:.2f}) / ({n}*{sum_x2} - {sum_x}^2)")
    print(f"m = {m:.3f}")
    
    print(f"\nc = (sum_y - m*sum_x) / n")
    print(f"c = ({sum_y:.2f} - {m:.3f}*{sum_x}) / {n}")
    print(f"c = {c:.3f}")
    
    print(f"\ny = {m:.3f}x + {c:.3f}")
    print(f"prediksi 2026 = {c:.3f} + {m:.3f}*5 = {prediksi:.3f}")
    
    return c, m, prediksi

# perhitungan
print("\nPERHITUNGAN:")
c1, m1, p1 = hitung_regresi(x, listrik, "LISTRIK")
c2, m2, p2 = hitung_regresi(x, gas_elpiji, "GAS/ELPIJI")
c3, m3, p3 = hitung_regresi(x, minyak_tanah, "MINYAK TANAH")
c4, m4, p4 = hitung_regresi(x, arang_briket, "ARANG/BRIKET")
c5, m5, p5 = hitung_regresi(x, kayu, "KAYU")
c6, m6, p6 = hitung_regresi(x, lainnya, "LAINNYA")

# hasil
print("\n" + "="*70)
print("HASIL PREDIKSI 2026")
print("="*70)
print(f"{'Bahan Bakar':<15} {'m':<10} {'c':<10} {'Prediksi'}")
print("-"*50)
print(f"{'Listrik':<15} {m1:<10.3f} {c1:<10.3f} {p1:.3f}")
print(f"{'Gas/Elpiji':<15} {m2:<10.3f} {c2:<10.3f} {p2:.3f}")
print(f"{'Minyak Tanah':<15} {m3:<10.3f} {c3:<10.3f} {p3:.3f}")
print(f"{'Arang/Briket':<15} {m4:<10.3f} {c4:<10.3f} {p4:.3f}")
print(f"{'Kayu':<15} {m5:<10.3f} {c5:<10.3f} {p5:.3f}")
print(f"{'Lainnya':<15} {m6:<10.3f} {c6:<10.3f} {p6:.3f}")

print("\n" + "="*70)
print("TABEL PREDIKSI")
print("="*70)
print(f"Tahun  Listrik  Gas    M.Tanah  Arang  Kayu   Lainnya  Total")
print("-"*70)

for i in range(5):
    total = listrik[i] + gas_elpiji[i] + minyak_tanah[i] + arang_briket[i] + kayu[i] + lainnya[i]
    print(f"{tahun[i]}   {listrik[i]:.2f}     {gas_elpiji[i]:.2f}   {minyak_tanah[i]:.2f}   {arang_briket[i]:.2f}   {kayu[i]:.2f}   {lainnya[i]:.2f}     {total:.0f}")

total_2026 = p1 + p2 + p3 + p4 + p5 + p6
print(f"2026   {p1:.3f}    {p2:.3f}  {p3:.3f}   {p4:.3f}   {p5:.3f}  {p6:.3f}     {total_2026:.1f}")

print("\n" + "="*70)