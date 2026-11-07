# Veri Bilimi Temelleri -19- Pandas -2- (Veri Seçimi, İndeksleme ve Filtreleme)

# Bir veri setini okuduktan sonra tüm tabloya ihtiyacımız olmaz. 
# Sadece belirli satırları, belirli sütunları seçmek veya belirli şartları sağlayan
# verileri filtrelemek analiz sürecinin en kritik adımıdır.

import pandas as pd

# Üzerinde çalışacağımız örnek bir çalışan veri seti oluşturalım:
veri = {
    "Calisan_ID": [1001, 1002, 1003, 1004, 1005],
    "Isim": ["Orçun", "Zeynep", "Ali", "Ayşe", "Mehmet"],
    "Departman": ["Veri Bilimi", "Pazarlama", "IT", "Veri Bilimi", "IT"],
    "Maas": [85000, 45000, 60000, 95000, 55000],
    "Deneyim_Yil": [3, 1, 4, 5, 2]
}
df = pd.DataFrame(veri)

# --------------------------------------------------------
# 1. BÖLÜM: SÜTUN SEÇİMİ VE YENİ SÜTUN OLUŞTURMA
# --------------------------------------------------------
print("--- 1. SÜTUN İŞLEMLERİ ---\n")

# Tek bir sütun seçmek (Sonuç bir Pandas Serisi döner):
isimler = df["Isim"]
print("Sadece İsimler Sütunu:\n", isimler, "\n")

# Birden fazla sütun seçmek (Köşeli parantez İÇİNDE BİR LİSTE vermeliyiz, yani çift [[]] olur):
secili_sutunlar = df[["Isim", "Maas", "Departman"]]
print("Birden Fazla Sütun Seçimi:\n", secili_sutunlar, "\n")

# Yeni Sütun Ekleme (Mevcut sütunlarda matematiksel işlem yaparak):
# Maaşlara %10 zam yapıp yeni bir sütun olarak tabloya ekleyelim.
df["Zamli_Maas"] = df["Maas"] * 1.10
print("Yeni 'Zamli_Maas' sütunu eklendikten sonra:\n", df.head(3), "\n")

# --------------------------------------------------------
# 2. BÖLÜM: LOC VE ILOC İLE SATIR/SÜTUN SEÇİMİ (ÇOK ÖNEMLİ)
# --------------------------------------------------------
print("--- 2. LOC VE ILOC İLE İNDEKSLEME ---\n")

# loc  : ETİKET (İsim) tabanlı seçim yapar. (Satırın indeks ismine ve sütunun ismine bakar)
# iloc : POZİSYON (Sıra numarası) tabanlı seçim yapar. (Tıpkı listelerdeki gibi 0, 1, 2... ile çalışır)

# iloc Örnekleri (Kural: df.iloc[satır_sırası, sütun_sırası])
print("iloc: İlk 2 satır ve ilk 3 sütun:")
print(df.iloc[0:2, 0:3], "\n") # 2. indeks ve 3. indeks dahil değildir!

# loc Örnekleri (Kural: df.loc[satır_etiketi, sütun_etiketi])
# Normalde satır indekslerimiz şu an 0, 1, 2... şeklinde olduğu için etiketleri de bunlardır.
print("loc: 1'den 3'e kadar olan satırlar ve sadece 'Isim' ile 'Departman' sütunları:")
print(df.loc[1:3, ["Isim", "Departman"]], "\n") # loc'ta bitiş değeri DAHİLDİR!

# --------------------------------------------------------
# 3. BÖLÜM: KOŞULLU SEÇİM (FİLTRELEME)
# --------------------------------------------------------
print("--- 3. KOŞULLU VERİ FİLTRELEME ---\n")

# 1. Tek Şartlı Filtreleme: Maaşı 60.000'den büyük olanları bulalım.
# İçeriye yazdığımız df["Maas"] > 60000 kodu bize True/False'lardan oluşan bir yapı döner,
# DataFrame bunu okur ve sadece True olan satırları getirir.
yuksek_maaslilar = df[df["Maas"] > 60000]
print("Maaşı 60.000'den yüksek olanlar:\n", yuksek_maaslilar, "\n")

# 2. Çok Şartlı Filtreleme (Ve / Veya)
# Pandas'ta mantıksal operatörler normal Python'daki 'and' ve 'or' YERİNE, '&' ve '|' sembolleridir!
# Her bir şart mutlaka PARANTEZ () içine alınmalıdır!

# Şart: Departmanı 'Veri Bilimi' OLAN VE Deneyimi 3 yıldan büyük/eşit olanlar
veri_bilimciler = df[(df["Departman"] == "Veri Bilimi") & (df["Deneyim_Yil"] >= 3)]
print("Kıdemli Veri Bilimciler:\n", veri_bilimciler, "\n")

# Şart: Departmanı 'IT' OLAN VEYA Maaşı 50.000'den düşük olanlar
karma_sorgu = df[(df["Departman"] == "IT") | (df["Maas"] < 50000)]
print("IT çalışanları veya düşük maaşlılar:\n", karma_sorgu, "\n")

# --------------------------------------------------------
# 4. BÖLÜM: SÜTUN / SATIR SİLME VE İSİM DEĞİŞTİRME
# --------------------------------------------------------
print("--- 4. SİLME VE İSİM DEĞİŞTİRME İŞLEMLERİ ---\n")

# drop() ile Sütun Silme: axis=1 sütunu temsil eder (axis=0 satırdır).
# ÖNEMLİ: drop işlemi tablonun orijinalini bozmaz, geçici bir kopya döndürür.
# Kalıcı olmasını istiyorsak ya tabloya geri atamalıyız (df = df.drop...) 
# ya da inplace=True parametresini kullanmalıyız.

df.drop("Zamli_Maas", axis=1, inplace=True)
print("'Zamli_Maas' kalıcı olarak silindi:\n", df.head(2), "\n")

# Sütun İsimlerini Değiştirme: rename() fonksiyonu ile sözlük (dict) yapısı kullanılır.
df.rename(columns={"Isim": "Ad_Soyad", "Deneyim_Yil": "Kidem"}, inplace=True)
print("Sütun isimleri güncellendi:\n", df.head(2))