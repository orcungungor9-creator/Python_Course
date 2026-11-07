# Veri Bilimi Temelleri -23- Pandas -6- (İstatistiksel Komutlar ve Metrikler)

# İstatistiksel analizler, makine öğrenimi modellerinin ve ekonometrik 
# tahminlemelerin temelini oluşturur. Pandas, arka planda NumPy'ı kullanarak
# veri setinin istatistiksel röntgenini saniyeler içinde çeker.

import pandas as pd
import numpy as np

# Analiz için sayısal, kategorik ve zaman serisi (time series) özellikleri taşıyan bir veri seti:
veri = {
    "Tarih": pd.date_range(start="2026-01-01", periods=10),
    "Satis_Miktari": [100, 120, 130, 90, 110, 500, 105, 115, 125, 95], # 500 bir aykırı değer (outlier)
    "Reklam_Harcamasi": [10, 12, 15, 9, 11, 45, 10, 11, 13, 9],
    "Urun_Kategorisi": ["A", "A", "B", "A", "B", "C", "A", "B", "A", "C"]
}
df = pd.DataFrame(veri)
# Zaman serisi analizleri (hareketli ortalama vb.) için Tarih sütununu indeks yapıyoruz:
df.set_index("Tarih", inplace=True)

print("--- 0. ANALİZ EDİLECEK VERİ SETİ ---\n")
print(df, "\n")

# --------------------------------------------------------
# 1. BÖLÜM: MERKEZİ EĞİLİM VE YAYILIM ÖLÇÜLERİ
# --------------------------------------------------------
print("--- 1. MERKEZİ EĞİLİM VE YAYILIM ---\n")

# Klasik istatistiksel metrikler:
print("Ortalama (Mean)          :", df["Satis_Miktari"].mean())
print("Medyan (Median)          :", df["Satis_Miktari"].median()) # Aykırı değerden etkilenmez!
print("Mod (Mode - En sık geçen):", df["Urun_Kategorisi"].mode()[0])

# Yayılım metrikleri (Veri ortalamadan ne kadar sapıyor?):
print("Varyans (Var)            :", df["Satis_Miktari"].var())
print("Standart Sapma (Std)     :", df["Satis_Miktari"].std())

# Özel Çeyreklikler (Quantile) - İstediğimiz yüzdelik dilimi bulma:
print("%90'lık Birlik (Quantile) :", df["Satis_Miktari"].quantile(0.90), "\n")


# --------------------------------------------------------
# 2. BÖLÜM: DAĞILIMIN ŞEKLİ (EKONOMETRİK VARSAYIMLAR İÇİN)
# --------------------------------------------------------
print("--- 2. DAĞILIM ŞEKLİ (ÇARPIKLIK VE BASIKLIK) ---\n")

# Çarpıklık (Skewness): Dağılım sağa mı yoksa sola mı kuyruklu?
# Normal dağılımda 0 olmalıdır. 0'dan büyükse sağa çarpık (pozitif), küçükse sola çarpıktır.
# Verimizde 500 gibi aşırı yüksek bir satış olduğu için sağa ciddi bir çarpıklık bekleriz.
carpiklik = df["Satis_Miktari"].skew()

# Basıklık (Kurtosis): Dağılımın zirvesi ne kadar sivri ve kuyrukları ne kadar kalın?
# Normal dağılımda referans 3'tür (veya Pandas'ın kullandığı Fisher tanımına göre 0'dır).
basiklik = df["Satis_Miktari"].kurt() # veya kurtosis()

print(f"Çarpıklık Skoru (Skew) : {carpiklik:.2f} (Pozitif: Sağa uzun kuyruk var)")
print(f"Basıklık Skoru (Kurt)  : {basiklik:.2f} (Yüksek basıklık: Kalın kuyruklar, aykırı değer uyarısı)\n")


# --------------------------------------------------------
# 3. BÖLÜM: DEĞİŞKENLER ARASI İLİŞKİLER (BIVARIATE STATS)
# --------------------------------------------------------
print("--- 3. KORELASYON VE KOVARYANS ---\n")

# Kovaryans (Covariance): İki değişkenin birlikte nasıl değiştiğinin ham yönünü verir (sayıların bir üst sınırı yoktur).
kovaryans_matrisi = df[["Satis_Miktari", "Reklam_Harcamasi"]].cov()
print("Kovaryans Matrisi:\n", kovaryans_matrisi, "\n")

# Korelasyon (Correlation): Kovaryansın standartlaştırılmış halidir. -1 ile +1 arasında değer alır.
# Makine öğreniminde Hangi değişkenlerin (feature) birbiriyle ilişkili olduğunu bulmak için şarttır.
# method='pearson' (varsayılan doğrusal), 'spearman' (sıra tabanlı doğrusal olmayan)

korelasyon_matrisi = df[["Satis_Miktari", "Reklam_Harcamasi"]].corr(method="pearson")
print("Pearson Korelasyon Matrisi:\n", korelasyon_matrisi, "\n")


# --------------------------------------------------------
# 4. BÖLÜM: ZAMAN SERİSİ / HAREKETLİ İSTATİSTİKLER
# --------------------------------------------------------
print("--- 4. KÜMÜLATİF VE HAREKETLİ (ROLLING) İSTATİSTİKLER ---\n")

# Kümülatif (Birikimli) Toplam: Her satırda kendinden öncekileri toplayarak ilerler (YTD - Year to Date analizleri).
df["Kümülatif_Satis"] = df["Satis_Miktari"].cumsum()

# Hareketli Ortalama (Rolling Mean): Özellikle borsa, finans ve trend analizlerinde gürültüyü azaltmak için kullanılır.
# window=3 : İlgili gün ve ondan önceki 2 günün (toplam 3 gün) ortalamasını alarak ilerler.
df["3_Gunluk_Ort_Trend"] = df["Satis_Miktari"].rolling(window=3).mean()

print("Birikimli Toplam ve Hareketli Trend Analizi:\n")
print(df[["Satis_Miktari", "Kümülatif_Satis", "3_Gunluk_Ort_Trend"]].head(6), "\n")


# --------------------------------------------------------
# 5. BÖLÜM: KATEGORİK (FREKANS) İSTATİSTİKLERİ
# --------------------------------------------------------
print("--- 5. FREKANS VE BENZERSİZLİK (CATEGORICAL) ---\n")

# value_counts(): Kategorik verilerin frekansını (dağılımını) verir.
print("Kategori Frekansları (Hangi kategoriden kaç tane var?):")
print(df["Urun_Kategorisi"].value_counts(), "\n")

# normalize=True yaparsak sayısal adet yerine Yüzdelik (%) dağılım verir:
print("Kategori Yüzdeleri:")
print(df["Urun_Kategorisi"].value_counts(normalize=True) * 100, "\n")

# unique(): Bir sütundaki benzersiz elemanların LİSTESİNİ verir.
# nunique(): Bir sütundaki benzersiz elemanların SAYISINI verir.
print("Benzersiz Kategoriler (Liste) :", df["Urun_Kategorisi"].unique())
print("Benzersiz Kategori Sayısı     :", df["Urun_Kategorisi"].nunique())