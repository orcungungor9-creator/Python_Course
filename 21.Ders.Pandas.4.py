# Veri Bilimi Temelleri -21- Pandas -4- (Veri Temizleme 2: İleri Seviye Dönüşümler)

# Temel boşluk silmelerin veya basit eksik veri doldurmaların ötesine geçiyoruz.
# Ekonometrik modeller ve makine öğrenimi algoritmaları için veriyi tam anlamıyla
# istatistiksel ve yapısal olarak hazır hale getireceğimiz ileri seviye temizlik adımlarıdır.

import pandas as pd
import numpy as np

# İçinde hem standart hatalar (eksik veri) hem de ileri seviye hatalar (aykırı değer,
# bozuk tarih, karmaşık metin) barındıran gerçekçi bir senaryo oluşturalım:
karma_veri = {
    "Calisan_ID": [1, 2, 3, 4, 5, 6],
    # Farklı sistemlerden çekildiği için tarih formatları çorba olmuş:
    "Ise_Giris": ["12-05-2026", "2026/05/13", "14 Mayıs 2026", "15-05-2026", "16-05-2026", np.nan],
    # Adres ve Telefon aynı hücreye sıkışmış (Kirli metin):
    "Iletisim": ["Denizli Mah: Merkez Tel: 05551112233", 
                 "Ankara Mah: Kızılay Tel: 05324445566", 
                 "İzmir Mah: Bornova Tel: 05447778899", 
                 "Bursa Mah: Nilüfer", # Telefon yok
                 "Antalya Tel: 05001119999",
                 np.nan],
    # 5. Çalışan yanlışlıkla 5 milyon maaş alıyor! (Aykırı Değer / Outlier)
    "Maas": [45000, 50000, 48000, 52000, 5000000, 47000], 
    # Modeller metin okuyamaz, bunları sayısallaştırmamız gerekecek:
    "Kidem_Seviyesi": ["Junior", "Mid", "Senior", "Junior", "Mid", "Mid"]
}
df = pd.DataFrame(karma_veri)

print("--- 0. HAM VE KİRLİ VERİ SETİ ---\n")
print(df)

# --------------------------------------------------------
# 1. BÖLÜM: TARİH VE ZAMAN (DATETIME) STANDARTLAŞTIRMASI
# --------------------------------------------------------
print("\n--- 1. TARİH FORMATLARINI HİZALAMA ---\n")

# pd.to_datetime() fonksiyonu, ne kadar bozuk olursa olsun tarihleri algılayıp 
# standart 'YYYY-AA-GG' (Yıl-Ay-Gün) formatına çevirmeye çalışır.
# 'coerce' parametresi, anlaşılamayan tarihleri hata vermek yerine 'NaT' (Not a Time) yapar.

df["Ise_Giris"] = pd.to_datetime(df["Ise_Giris"], errors="coerce")
print("Düzeltilmiş Tarih Sütunu:\n", df["Ise_Giris"])

# --------------------------------------------------------
# 2. BÖLÜM: AYKIRI DEĞER (OUTLIER) YÖNETİMİ
# --------------------------------------------------------
print("\n--- 2. AYKIRI DEĞER TESPİTİ VE FİLTRELEME ---\n")

# Maaş sütunundaki 5 Milyonluk değer, hesaplayacağımız ortalamayı tamamen bozar.
# İstatistiksel olarak Çeyreklikler Arası Açıklık (IQR) mantığını kullanırız.

Q1 = df["Maas"].quantile(0.25) # 1. Çeyreklik (Verinin %25'i)
Q3 = df["Maas"].quantile(0.75) # 3. Çeyreklik (Verinin %75'i)
IQR = Q3 - Q1 # Orta kısımdaki yoğunluk

ust_sinir = Q3 + 1.5 * IQR # İstatistikte standart üst sınır formülü
alt_sinir = Q1 - 1.5 * IQR # İstatistikte standart alt sınır formülü

print(f"Hesaplanan Güvenli Maaş Sınırları: {alt_sinir} - {ust_sinir}")

# Aykırı değeri tablodan filtreleyerek (uçurarak) temiz bir veri seti elde ediyoruz:
df_temiz = df[(df["Maas"] >= alt_sinir) & (df["Maas"] <= ust_sinir)].copy()
print("\nAykırı Değer Çıktıktan Sonra Maaşlar:\n", df_temiz["Maas"])

# --------------------------------------------------------
# 3. BÖLÜM: REGEX İLE KARMAŞIK METİN AYIKLAMA
# --------------------------------------------------------
print("\n--- 3. METİN İÇİNDEN VERİ ÇEKME (REGEX) ---\n")

# 'Iletisim' sütunundaki uzun metnin SADECE telefon numarasını alıp yeni sütun yapalım.
# Düzenli İfadeler (Regex) ile "05 ile başlayan ve yanına 9 rakam daha alan kalıbı bul" diyoruz.
# r'(05\d{9})' -> 05 sabit, \d rakam (digit) demek, {9} ise 9 tane rakam ara demek.

df_temiz["Telefon"] = df_temiz["Iletisim"].str.extract(r'(05\d{9})')
print("Metin İçinden Cımbızlanan Telefonlar:\n", df_temiz[["Iletisim", "Telefon"]])

# --------------------------------------------------------
# 4. BÖLÜM: KATEGORİK VERİLERİ SAYISALLAŞTIRMA (ENCODING)
# --------------------------------------------------------
print("\n--- 4. KATEGORİK VERİ ENCODING (SAYISALLAŞTIRMA) ---\n")

# Ekonometrik veya Makine Öğrenimi modelleri 'Junior' kelimesini anlayamaz.
# Hiyerarşik bir sıra (Ordinal) olduğu için onlara manuel bir ağırlık puanı atıyoruz.

kidem_sozlugu = {
    "Junior": 1,
    "Mid": 2,
    "Senior": 3
}

# map() fonksiyonu, Sözlükteki (dict) eşleşmelere bakarak tüm sütunu dönüştürür.
df_temiz["Kidem_Skoru"] = df_temiz["Kidem_Seviyesi"].map(kidem_sozlugu)

print("Kıdem Seviyelerinin Sayısal Karşılıkları:\n", df_temiz[["Kidem_Seviyesi", "Kidem_Skoru"]])

# --------------------------------------------------------
# FİNAL: SON TEMİZLENMİŞ TABLO
# --------------------------------------------------------
print("\n--- SAVAŞTAN ÇIKMIŞ TEMİZ DATAFRAME ---\n")
# Gerekli olmayan veya ayıklaması bitmiş eski ham sütunu düşürebiliriz (Drop)
df_temiz.drop("Iletisim", axis=1, inplace=True)
print(df_temiz)