# Veri Bilimi Temelleri -20- Pandas -3- (Veri Temizleme ve Düzenleme)

# Gerçek dünyadaki veriler nadiren mükemmeldir. İçinde eksik (null) kısımlar, tekrar eden
# (mükerrer) kayıtlar veya yanlış girilmiş metinler barındırır.
# Bir veri analistinin en önemli yeteneği, analiz öncesi bu "kirli" veriyi temizlemektir.

import pandas as pd
import numpy as np

# İçinde kasten yapılmış yapısal hatalar, eksik veriler (NaN) ve tekrarlar bulunan bir veri seti:
kirli_veri = {
    "Musteri_ID": [101, 102, 103, 104, 104, 106, 107], # 104 ID'si iki kez yazılmış (Kopya)
    "Isim": [" orçun ", "Ayşe", "MEHMET", "Ali", "Ali", "Zeynep", np.nan], # Boşluk hataları, büyük/küçük harf tutarsızlığı ve kayıp (NaN) veri
    "Yas": [20, 25, np.nan, 30, 30, 28, 35], # Yaş sütununda eksik veri var
    "Maas": ["85000", "45000", "60000", "95000", "95000", np.nan, "75000"] # Maaşlar sayı (int) yerine yanlışlıkla metin (str) kaydedilmiş!
}
df = pd.DataFrame(kirli_veri)

print("--- 0. HAM (KİRLİ) VERİ SETİ ---\n")
print(df)

# --------------------------------------------------------
# 1. BÖLÜM: EKSİK VERİLERİ (NaN) TESPİT ETME VE ÇÖZME
# --------------------------------------------------------
print("\n--- 1. EKSİK VERİ (MISSING VALUE) YÖNETİMİ ---\n")

# Hangi sütunda kaç tane boş (eksik) veri olduğunu görmek (Analizin ilk kuralı):
print("Eksik Veri Sayısı:\n", df.isnull().sum(), "\n")

# ÇÖZÜM A: Eksik satırları tamamen silmek (Veri kaybına yol açar, sadece çok büyük veri setlerinde tercih edilir)
temiz_df = df.dropna()
print("A. İçinde eksik olan tüm satırlar silinirse:\n", temiz_df, "\n")

# ÇÖZÜM B: Eksik verileri mantıklı bir değerle doldurmak (Tavsiye edilen)
# Yaş sütunundaki eksik (NaN) veriyi, diğer kişilerin yaş ortalaması ile dolduralım:
yas_ortalamasi = df["Yas"].mean()
df["Yas"].fillna(yas_ortalamasi, inplace=True)
print(f"B. Yaş ortalaması ({yas_ortalamasi}) ile eksikler dolduruldu:\n", df["Yas"], "\n")

# --------------------------------------------------------
# 2. BÖLÜM: TEKRAR EDEN (KOPYA) KAYITLARI SİLME
# --------------------------------------------------------
print("--- 2. KOPYA (DUPLICATE) VERİ TEMİZLİĞİ ---\n")

# Veri setinde tamamen aynı olan satırları bulma:
print("Hangi satırlar kopya? (True olanlar):\n", df.duplicated())

# Kopya olan satırları kalıcı olarak silme:
df.drop_duplicates(inplace=True)
print("\nKopyalar silindikten sonra veri:\n", df)

# --------------------------------------------------------
# 3. BÖLÜM: METİN (STRING) MANİPÜLASYONU VE TEMİZLİĞİ
# --------------------------------------------------------
print("\n--- 3. METİN (STRING) DÜZELTMELERİ ---\n")

# Pandas'ta metin işlemlerini tüm sütuna tek seferde uygulamak için 'str' takısını kullanırız.

# İsimlerdeki baş/son kısımdaki gereksiz boşlukları sil (strip)
# ve hepsinin sadece baş harfini büyük (title) yap:
df["Isim"] = df["Isim"].str.strip().str.title()

print("Düzeltilmiş İsimler:\n", df["Isim"])

# --------------------------------------------------------
# 4. BÖLÜM: VERİ TİPİ DÖNÜŞÜMÜ (TYPE CASTING)
# --------------------------------------------------------
print("\n--- 4. VERİ TİPİ DÖNÜŞÜMÜ (ASTYPE) ---\n")

# Şu an Maaş sütunundaki veriler tırnak içinde metin ("85000") olduğu için matematiksel işlem yapamayız.
# Önce oradaki NaN değerini 0 yapalım (Yoksa metinden sayıya çevirirken hata verir),
# ardından tüm sütunu float (ondalıklı sayı) formatına çevirelim.

df["Maas"].fillna(0, inplace=True) # Eksik maaşı sıfır yaptık
df["Maas"] = df["Maas"].astype(float) # Metinleri sayısal forma dönüştürdük

# Artık maaşların %10 zamlı halini matematiksel olarak hesaplayabiliriz!
df["Zamli_Maas"] = df["Maas"] * 1.10

print("Son Temizlenmiş ve Dönüştürülmüş Veri Seti:\n", df)