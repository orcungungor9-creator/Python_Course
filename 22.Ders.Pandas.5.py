# Veri Bilimi Temelleri -22- Pandas -5- (İleri Manipülasyon: Ustalık Sınıfı)

# Bu script, Pandas'ın en güçlü olduğu "İlişkisel Veritabanı (SQL) Mantığı" ve 
# "Split-Apply-Combine (Böl-Uygula-Birleştir)" mimarisinin eksiksiz rehberidir.

import pandas as pd
import numpy as np

# --------------------------------------------------------
# 1. BÖLÜM: VERİ BİRLEŞTİRME VE SQL JOIN MANTIKLARI (MERGE)
# --------------------------------------------------------
print("--- 1. TABLO BİRLEŞTİRME (MERGE & JOINS) ---\n")

# Şirket veritabanından çekilmiş iki ayrı tablo düşünelim:
df_personel = pd.DataFrame({
    "ID": [1, 2, 3, 4, 5],
    "Isim": ["Orçun", "Ayşe", "Mehmet", "Zeynep", "Ali"],
    "Dept_Kodu": ["D1", "D2", "D1", "D3", "D5"] # Dikkat: D5 departmanı diğer tabloda yok!
})

df_departman = pd.DataFrame({
    "Dept_Kodu": ["D1", "D2", "D3", "D4"], # Dikkat: D4 departmanında hiç personel yok!
    "Departman_Adi": ["Veri Bilimi", "Finans", "Pazarlama", "İK"],
    "Butce": [500000, 300000, 200000, 150000]
})

# A. INNER JOIN (Sadece Kesişim): Her iki tabloda da KARŞILIĞI OLANLARI getirir.
# Ali (D5) ve İK (D4) bu tabloda yer almaz.
inner_join = pd.merge(df_personel, df_departman, on="Dept_Kodu", how="inner")
print("A. INNER JOIN (Sadece tam eşleşenler):\n", inner_join, "\n")

# B. LEFT JOIN (Solu Koru): Soldaki tablonun (personel) TAMAMINI korur.
# Sağda karşılığı yoksa NaN (boş) yazar. Ali listede kalır, departmanı NaN olur.
left_join = pd.merge(df_personel, df_departman, on="Dept_Kodu", how="left")
print("B. LEFT JOIN (Ali'nin departmanı bulunamadı - NaN):\n", left_join, "\n")

# C. OUTER JOIN (Tam Birleşim): İki tablodaki HER ŞEYİ getirir.
# Karşılığı olmayan her yere karşılıklı NaN basar. Hem Ali hem İK listede olur.
outer_join = pd.merge(df_personel, df_departman, on="Dept_Kodu", how="outer")
print("C. OUTER JOIN (Hem Ali hem İK listede, eksikler NaN):\n", outer_join, "\n")


# --------------------------------------------------------
# 2. BÖLÜM: BÖL, UYGULA, BİRLEŞTİR (GROUPBY & AGGREGATION)
# --------------------------------------------------------
print("--- 2. ÇOKLU GRUPLAMA VE NAMED AGGREGATION ---\n")

# Detaylı analiz için mağaza satış verisi:
df_satis = pd.DataFrame({
    "Bolge": ["Marmara", "Marmara", "Marmara", "Ege", "Ege", "Ege"],
    "Sehir": ["Istanbul", "Istanbul", "Bursa", "Izmir", "Izmir", "Mugla"],
    "Satisci": ["Ali", "Ayşe", "Mehmet", "Zeynep", "Can", "Efe"],
    "Ciro": [120, 150, 90, 200, 130, 110],
    "Maliyet": [80, 90, 60, 120, 80, 70]
})
df_satis["Kar"] = df_satis["Ciro"] - df_satis["Maliyet"]

# Çoklu Kırılım (Multi-Index): Önce Bölgeye, sonra Şehre göre grupla.
# Named Aggregation: Oluşacak yeni özet sütunların isimlerini biz atıyoruz.
bolge_ozeti = df_satis.groupby(["Bolge", "Sehir"]).agg(
    Toplam_Ciro=("Ciro", "sum"),
    Ortalama_Kar=("Kar", "mean"),
    En_Iyi_Satisci_Cirosu=("Ciro", "max"),
    Satisci_Sayisi=("Satisci", "count")
)
print("Çoklu Kırılım ve Özel İsimlendirilmiş Özet Tablo:\n", bolge_ozeti, "\n")


# --------------------------------------------------------
# 3. BÖLÜM: İLERİ SEVİYE MANİPÜLASYON (TRANSFORM, FILTER, APPLY)
# --------------------------------------------------------
print("--- 3. TRANSFORM, FILTER VE APPLY BÜYÜSÜ ---\n")

# A. TRANSFORM (Grup bilgisini ham satırlara geri yayınlama)
# Senaryo: Her satışçının, KENDİ BÖLGESİNİN toplam cirosunun yüzde kaçını yaptığını bulalım.
df_satis["Bolge_Toplam_Ciro"] = df_satis.groupby("Bolge")["Ciro"].transform("sum")
df_satis["Bolge_Ici_Pay_Yuzde"] = (df_satis["Ciro"] / df_satis["Bolge_Toplam_Ciro"]) * 100

print("A. Transform (Orijinal tabloya grup hesaplamasını yedirme):\n")
print(df_satis[["Satisci", "Bolge", "Ciro", "Bolge_Toplam_Ciro", "Bolge_Ici_Pay_Yuzde"]], "\n")

# B. FILTER (Grubu tamamen yok etme)
# Senaryo: Toplam karı 100'ün altında olan BÖLGELERİ tüm analizden çıkar. (Marmara: 90 kalır, Ege: 160 geçer)
# Burada sadece o bölgedeki kişiler değil, bölge toptan silinir.
karliligi_yuksek_bolgeler = df_satis.groupby("Bolge").filter(lambda x: x["Kar"].sum() > 100)
print("B. Filter (Toplam karı 100 altı olan Marmara tamamen elendi):\n", karliligi_yuksek_bolgeler[["Bolge", "Satisci", "Kar"]], "\n")

# C. APPLY (Gruba özel fonksiyon uygulama)
# Senaryo: Her bölgedeki ciro makasını (En Yüksek Ciro - En Düşük Ciro) bul.
def makas_hesapla(grup):
    return grup.max() - grup.min()

ciro_makasi = df_satis.groupby("Bolge")["Ciro"].apply(makas_hesapla)
print("C. Apply (Bölgeler arası Ciro Makası):\n", ciro_makasi, "\n")


# --------------------------------------------------------
# 4. BÖLÜM: PİVOT TABLOLARIN TÜM PARAMETRELERİ
# --------------------------------------------------------
print("--- 4. GELİŞMİŞ PİVOT TABLOLAR ---\n")

# Veri setine eksik (NaN) veri simülasyonu için bir satır ekleyelim:
# (Ege bölgesinde Bursa şehri olmadığı için orada boşluk oluşacak)
df_pivot_icin = pd.concat([df_satis, pd.DataFrame({"Bolge":["Ege"], "Sehir":["Istanbul"], "Ciro":[100]})], ignore_index=True)

pivot_rapor = pd.pivot_table(
    data=df_pivot_icin,
    values="Ciro",             # Tablonun içine doldurulacak matematiksel değer
    index="Bolge",             # Y Ekseni (Satırlar)
    columns="Sehir",           # X Ekseni (Sütunlar)
    aggfunc="sum",             # Kesişim noktasındaki işlem (Toplam ciro)
    fill_value=0,              # Eşleşmeyen matris hücrelerine NaN yerine 0 yaz
    margins=True,              # Satır ve sütun sonlarına GENEL TOPLAM ekle
    margins_name="TOPLAM"      # Bu genel toplam satırının/sütununun adı
)

print("Tam Donanımlı Pivot Tablo:\n", pivot_rapor)