# Veri Bilimi Temelleri -24- Pandas -7- (İleri İstatistik, Finansal Metrikler ve Örneklem)

# Bu derste özellikle Ekonometride zaman serisi (Time Series) modelleri kurarken
# (ARIMA, ARCH/GARCH) veriyi durağanlaştırmak için kullanılan metodları ve
# istatistiksel çapraz tablo (crosstab) analizlerini göreceğiz.

import pandas as pd
import numpy as np

# Finansal analiz ve çapraz tablo simülasyonu için özel veri seti:
veri = {
    "Tarih": pd.date_range(start="2026-01-01", periods=6, freq="M"), # Aylık periyot
    "Hisse_Fiyati": [100, 105, 102, 110, 115, 108],
    "Musteri_Segmenti": ["Kurumsal", "Bireysel", "Bireysel", "Kurumsal", "Kurumsal", "Bireysel"],
    "Risk_Seviyesi": ["Dusuk", "Yuksek", "Dusuk", "Dusuk", "Yuksek", "Yuksek"]
}
df = pd.DataFrame(veri)
df.set_index("Tarih", inplace=True)

print("--- 0. İLERİ ANALİZ VERİ SETİ ---\n")
print(df, "\n")


# --------------------------------------------------------
# 1. BÖLÜM: ZAMAN SERİSİ DEĞİŞİM METRİKLERİ (STATIONARITY)
# --------------------------------------------------------
print("--- 1. YÜZDESEL VE MUTLAK DEĞİŞİMLER ---\n")

# A. diff() - Mutlak Fark (Fark Alma İşlemi):
# Seriyi durağanlaştırmak (Trendi yok etmek) için bugünkü değerden dünkü değeri çıkarır (T - T(-1)).
df["Mutlak_Fark_1_Donem"] = df["Hisse_Fiyati"].diff(periods=1)

# B. pct_change() - Yüzdesel Getiri (Percentage Change):
# Finansal varlıkların günlük/aylık getirisini hesaplar. (Bugün - Dün) / Dün formülüdür.
df["Yuzdesel_Getiri"] = df["Hisse_Fiyati"].pct_change() * 100

print("Zaman Serisi Değişimleri ve Finansal Getiriler:\n")
print(df[["Hisse_Fiyati", "Mutlak_Fark_1_Donem", "Yuzdesel_Getiri"]], "\n")
print("* Not: İlk satırlar hesaplanacak bir 'önceki' değer olmadığı için her zaman NaN döner.\n")


# --------------------------------------------------------
# 2. BÖLÜM: GENİŞLEYEN PENCERE (EXPANDING) İSTATİSTİKLERİ
# --------------------------------------------------------
print("--- 2. GENİŞLEYEN (KÜMÜLATİF) İSTATİSTİKLER ---\n")

# Önceki derste gördüğümüz 'rolling' sabit bir pencereye (örn: son 3 gün) bakardı.
# 'expanding' ise baştan başlar ve her adımda içine YENİ BİR VERİ daha katarak hesaplar.
# Örneğin: Başlangıçtan bugüne kadarki "tüm zamanların en yüksek değeri (ATH)" veya ortalaması.

df["TumZamanlar_Ortalamasi"] = df["Hisse_Fiyati"].expanding().mean()
df["TumZamanlar_Maksi"] = df["Hisse_Fiyati"].expanding().max()

print("Genişleyen Pencere Analizi:\n")
print(df[["Hisse_Fiyati", "TumZamanlar_Ortalamasi", "TumZamanlar_Maksi"]], "\n")


# --------------------------------------------------------
# 3. BÖLÜM: SIRALAMA VE DERECELENDİRME (RANKING)
# --------------------------------------------------------
print("--- 3. İSTATİSTİKSEL SIRALAMA (RANK) ---\n")

# Verileri büyüklüklerine göre derecelendirir (SQL'deki RANK() fonksiyonu).
# ascending=False: En yüksek değere 1. sırayı verir.
df["Fiyat_Siralamasi"] = df["Hisse_Fiyati"].rank(ascending=False, method="dense")

print("Fiyatların Büyüklük Sıralaması:\n")
print(df[["Hisse_Fiyati", "Fiyat_Siralamasi"]].sort_values("Fiyat_Siralamasi"), "\n")


# --------------------------------------------------------
# 4. BÖLÜM: ÇAPRAZ TABLOLAR (CROSSTAB) - KATEGORİK ANALİZ
# --------------------------------------------------------
print("--- 4. İSTATİSTİKSEL ÇAPRAZ TABLOLAR (CROSSTAB) ---\n")

# Ki-Kare (Chi-Square) bağımsızlık testine girmeden önce iki kategorik değişkenin
# kesişim frekanslarını (hangi kombinasyondan kaç tane var) görmek için kullanılır.
# Pivot tablonun sadece frekans (sayma) odaklı ve istatistiksel versiyonudur.

capraz_tablo = pd.crosstab(
    index=df["Musteri_Segmenti"],   # Satırlardaki kategori
    columns=df["Risk_Seviyesi"],    # Sütunlardaki kategori
    margins=True,                   # Toplamları göster
    margins_name="Genel Toplam"
)

print("Kategorik Değişkenlerin Çapraz Frekans Tablosu:\n")
print(capraz_tablo, "\n")


# --------------------------------------------------------
# 5. BÖLÜM: İSTATİSTİKSEL RASTGELE ÖRNEKLEM (SAMPLING)
# --------------------------------------------------------
print("--- 5. RASTGELE ÖRNEKLEM ÇEKME (SAMPLE) ---\n")

# Milyonlarca satırlık veride model eğitirken veya A/B testi yaparken, 
# verinin tamamı yerine istatistiksel olarak yansız (unbiased) bir örneklem çekeriz.

# A. Satır sayısına göre örneklem (Örn: Rastgele 2 satır getir)
ornek_n = df.sample(n=2, random_state=42) # random_state kodu her çalıştırmada AYNI rastgeleliği verir

# B. Orana göre örneklem (Örn: Veri setinin %30'unu getir)
ornek_frac = df.sample(frac=0.30, random_state=42)

print("Veri Setinden Rastgele Seçilen %30'luk Örneklem:\n")
print(ornek_frac[["Hisse_Fiyati", "Musteri_Segmenti"]])