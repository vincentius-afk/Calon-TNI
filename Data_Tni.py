import numpy as np
import pandas as pd

info=pd.read_csv("Data_Calon_TNI.csv")
print("=== Data Calon TNI ===")
print(info)
print("\n=== Statistik Dasar Tinggi Badan ===")
print(info['tinggi'].describe())

rata_rata=info['tinggi'].mean()
paling_tinggi=info['tinggi'].max()
paling_pendek=info['tinggi'].min()
nilai_tengah=info['tinggi'].median()
print("\nRata-rata Tinggi :",rata_rata,"cm")
print("Tertinggi :",paling_tinggi,"cm")
print("Terendah :",paling_pendek,"cm")
print("Median :",nilai_tengah,"cm")

print("\n===Calon di atas rata-rata tinggi ===")
print(info[info['tinggi']>rata_rata][["nama","alamat","tinggi"]])

print("\n=== Urutan dari Tertinggi ke Terendah ===")
df=pd.DataFrame(info)
df_sorted = df.sort_values(by='tinggi', ascending=False)
print(df_sorted)

def kategori_tinggi(t):
    if t >= 180:
        return "Tinggi"
    elif t >= 170:
        return "Sedang"
    else:
        return "Pendek"

df["kategori"] = df["tinggi"].apply(kategori_tinggi)
print("\n=== Data dengan Kategori ===")
print(df)

print("\n=== Jumlah Calon per Kategori ===")
print(df["kategori"].value_counts())

std_tinggi = df['tinggi'].std(ddof=0)
var_tinggi = df['tinggi'].var(ddof=0)

print("\n=== Statistik Lanjutan ===")
print(f"Standar Deviasi : {std_tinggi:.2f}")
print(f"Variansi        : {var_tinggi:.2f}")


tertinggi = df.loc[df['tinggi'].idxmax()]

print("\n=== Calon dengan Tinggi Badan Tertinggi ===")
print(f"Nama   : {tertinggi['nama']}")
print(f"Alamat : {tertinggi['alamat']}")
print(f"Tinggi : {tertinggi['tinggi']} cm")