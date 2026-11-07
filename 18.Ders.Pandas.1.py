# Veri Bilimi Temelleri -18- Pandas -1- (Seriler, DataFrameler ve Veriyi Tanıma)

# Pandas, veri bilimi dünyasının gelişmiş ve kodlanabilir Excel'idir.
# Tablosal verileri (satırlar ve sütunlar) işlemek, analiz etmek ve temizlemek için
# veri analistlerinin en çok kullandığı, en temel kütüphanedir.

import pandas as pd
import numpy as np

# --------------------------------------------------------
# 1. BÖLÜM: PANDAS SERİLERİ (SERIES)
# --------------------------------------------------------
print("--- 1. PANDAS SERİLERİ (SERIES) ---\n")

# Seri (Series), Pandas'ın tek boyutlu veri yapısıdır. Excel'deki tek bir sütun gibi düşünülebilir.
# NumPy dizilerinden en büyük farkı, verilerin yanında bir "indeks" (satır etiketi) tutmasıdır.

fiyatlar = [150, 200, 250, 300]
urunler = ["Elma", "Armut", "Muz", "Çilek"]

# Listeyi ve özel indeksleri vererek bir Seri oluşturuyoruz:
fiyat_serisi = pd.Series(data=fiyatlar, index=urunler)

print("Ürün Fiyat Serisi:\n")
print(fiyat_serisi)

# İndeks isimleriyle (etiketlerle) veriye doğrudan ulaşabiliriz (Tıpkı sözlükler gibi):
print(f"\nMuzun Fiyatı: {fiyat_serisi['Muz']} TL")

# --------------------------------------------------------
# 2. BÖLÜM: DATAFRAME (VERİ ÇERÇEVESİ) OLUŞTURMA
# --------------------------------------------------------
print("\n--- 2. DATAFRAME (TABLO) OLUŞTURMA ---\n")

# DataFrame, satır ve sütunlardan oluşan iki boyutlu (2D) bir tablo yapısıdır.
# 10. Derste öğrendiğimiz Sözlükleri (Dictionaries) kullanarak çok kolay tablo oluşturabiliriz.

musteri_verisi = {
    "Musteri_ID": [101, 102, 103, 104, 105],
    "Isim": ["Ahmet", "Ayşe", "Mehmet", "Fatma", "Ali"],
    "Yas": [25, 32, 45, 28, 50],
    "Kredi_Skoru": [1100, 1450, 900, 1600, 1250],
    "Aktif_mi": [True, True, False, True, False]
}

# Sözlüğü Pandas DataFrame'ine çeviriyoruz:
df = pd.DataFrame(musteri_verisi)

print("Müşteri Veri Tablosu (DataFrame):\n")
print(df)

# --------------------------------------------------------
# 3. BÖLÜM: VERİYE İLK BAKIŞ VE TANIMA (EXPLORATION)
# --------------------------------------------------------
print("\n--- 3. VERİYİ TANIMA VE ÖZETLEME ---\n")

# Veri analistleri, binlerce satırlık yeni bir veri setini içeri aldıklarında
# tabloyu bütünüyle yazdırmak yerine aşağıdaki metodlarla verinin fotoğrafını çekerler.

# 1. head(n): Tablonun ilk n satırını getirir. (Varsayılan 5 satırdır)
print("1. Tablonun ilk 3 satırı (head):\n")
print(df.head(3))

# 2. tail(n): Tablonun son n satırını getirir.
print("\n2. Tablonun son 2 satırı (tail):\n")
print(df.tail(2))

# 3. shape: Tablonun boyutlarını (Satır, Sütun) Tuple olarak verir. (NumPy'dan hatırlayın)
print(f"\n3. Tablo Boyutu (shape): {df.shape[0]} Satır, {df.shape[1]} Sütun")

# 4. info(): Tablodaki sütunların adlarını, boş (null) olmayan kayıt sayısını ve veri tiplerini gösterir.
print("\n4. Veri Seti Bilgisi (info):\n")
# info() fonksiyonu doğrudan ekrana yazdırdığı için print() içine almaya gerek yoktur.
df.info() 

# 5. describe(): Sayısal sütunların temel istatistiklerini (Ortalama, Standart Sapma, Min, Max, Çeyreklikler) hesaplar.
# Tanımlayıcı istatistik fonksiyonu yazma derdinden bizi kurtaran o sihirli komuttur!
print("\n5. Tanımlayıcı İstatistikler (describe):\n")
print(df.describe())

# --------------------------------------------------------
# 4. BÖLÜM: DIŞARIDAN VERİ OKUMA (CSV VE EXCEL)
# --------------------------------------------------------
print("\n--- 4. DIŞARIDAN VERİ OKUMA (SÖZEL BİLGİ) ---\n")

# Gerçek dünyada verileri elle sözlük içine yazmayız. Veriler genellikle .csv, .xlsx, veya SQL'den gelir.
# Pandas bu dosyaları tek bir satır kodla DataFrame'e çevirir.

# Örnek Kullanımlar (Sistemde dosya olmadığı için çalıştırılamaz, yoruma alınmıştır):

# CSV dosyası okumak için:
# satis_verisi = pd.read_csv("satislar_2026.csv")

# Excel dosyası okumak için:
# musteri_verisi = pd.read_excel("musteriler.xlsx", sheet_name="Sayfa1")

print("Not: 'pd.read_csv()' ve 'pd.read_excel()' komutları, dış veri setlerini sisteme dahil etmek için kullanılır.")