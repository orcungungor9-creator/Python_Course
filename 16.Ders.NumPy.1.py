# Veri Bilimi Temelleri -16- NumPy -1- (Diziler ve Vektörel İşlemler)

# NumPy (Numerical Python), veri biliminin ve matematiksel hesaplamaların kalbidir.
# Klasik Python listelerine göre çok daha hızlı çalışır ve vektörel işlem yapmamızı sağlar.

import numpy as np # NumPy kütüphanesini sistemimize 'np' kısaltmasıyla dahil ediyoruz[cite: 3].

# --------------------------------------------------------
# 1. BÖLÜM: NEDEN NUMPY? (LİSTE VE ARRAY FARKI)
# --------------------------------------------------------
print("--- 1. NUMPY VE NORMAL LİSTE FARKI ---\n")

a_liste = [1, 2, 3, 4, 5]
b_liste = [6, 7, 8, 9, 10]

# Normal listelerde iki listeyi karşılıklı çarpmak için "for" döngüsü yazmak zorundayız[cite: 3].
carpim_liste = []
for i in range(len(a_liste)):
    carpim_liste.append(a_liste[i] * b_liste[i]) #[cite: 3]
print("For döngüsü ile liste çarpımı :", carpim_liste)

# Aynı işlemi NumPy array (dizi) ile döngüsüz, tek satırda ve çok daha hızlı yaparız[cite: 3].
a_array = np.array([1, 2, 3, 4, 5]) #[cite: 3]
b_array = np.array([6, 7, 8, 9, 10]) #[cite: 3]
print("NumPy vektörel çarpımı        :", a_array * b_array) #[cite: 3]

# --------------------------------------------------------
# 2. BÖLÜM: DİZİ OLUŞTURMA VE ÖZELLİKLERİ (SHAPE, SIZE, NDIM)
# --------------------------------------------------------
print("\n--- 2. ARRAY ÖZELLİKLERİ ---\n")

# Tek boyutlu (Vektör) ve Çok Boyutlu (Matris) diziler oluşturabiliriz.
tek_boyutlu = np.array(['a', '2', '3.5']) # İçinde metin olduğu için hepsini metne (Unicode) çevirir[cite: 3].
cok_boyutlu = np.array([[1, 2, 3], [4, 5, 6]]) # 2 satır, 3 sütunluk bir matris[cite: 3].

print("Matrisimiz:\n", cok_boyutlu) #[cite: 3]

# Array'lerin yapısal özelliklerini inceleyen temel metodlar[cite: 3]:
print("\nMatrisin Şekli (satır, sütun) (shape):", cok_boyutlu.shape) # Çıktı: (2, 3)[cite: 3]
print("Toplam Eleman Sayısı          (size) :", cok_boyutlu.size)  # Çıktı: 6[cite: 3]
print("Kaç Boyutlu Olduğu            (ndim) :", cok_boyutlu.ndim)  # Çıktı: 2[cite: 3]
print("İçindeki Verinin Tipi         (dtype):", cok_boyutlu.dtype) # Çıktı: int64 (tam sayı)[cite: 3]
print("Tek boyutlu metin array tipi  (dtype):", tek_boyutlu.dtype) # Çıktı: <U32 (Unicode String)[cite: 3]

# --------------------------------------------------------
# 3. BÖLÜM: ÖZEL FONKSİYONLARLA HIZLI DİZİ OLUŞTURMA
# --------------------------------------------------------
print("\n--- 3. HAZIR DİZİ OLUŞTURMA KOMUTLARI ---\n")

# Veri bilimi projelerinde boş iskeletler oluşturmak için çok sık kullanılırlar[cite: 3].
print("1. Tamamı sıfırlardan oluşan 3x3 matris (zeros):\n", np.zeros((3, 3)), "\n") #[cite: 3]
print("2. Tamamı birlerden oluşan 2x4 matris (ones):\n", np.ones((2, 4)), "\n") #[cite: 3]
print("3. İstenilen sabit bir sayıdan oluşan matris (full):\n", np.full((3, 3), 7), "\n") #[cite: 3]
print("4. Çaprazı 1, kalanı 0 olan Birim Matris (eye):\n", np.eye(3), "\n") #[cite: 3]

# Aralık belirterek dizi oluşturma[cite: 3]:
print("5. 1'den 10'a kadar ardışık (arange):", np.arange(1, 10)) # Bitiş değeri dahil değil[cite: 3].
print("6. 0 ile 1 aralığını 5 eşit parçaya böl (linspace):", np.linspace(0, 1, 5)) #[cite: 3]

# Hafızadaki rastgele atık verilerle aşırı hızlı boş matris oluşturma[cite: 3].
print("\n7. Boş / Rastgele atık değerli matris (empty):\n", np.empty((2, 3))) #[cite: 3]

# --------------------------------------------------------
# 4. BÖLÜM: RASTGELE SAYI ÜRETİMİ VE BOYUT DEĞİŞTİRME
# --------------------------------------------------------
print("\n--- 4. RANDOM VE RESHAPE İŞLEMLERİ ---\n")

# np.random alt modülü istatistiksel simülasyonlar için kullanılır[cite: 3].

# 5 ile 20 arasında, 2 satır ve 3 sütunluk rastgele tam sayılar üretme[cite: 3].
rastgele_tam_sayilar = np.random.randint(5, 20, (2, 3)) #[cite: 3]
print("Rastgele Tam Sayılar (randint):\n", rastgele_tam_sayilar)

# Ortalaması 10, standart sapması 2 olan normal dağılıma sahip 3x3 rastgele veri seti[cite: 3].
normal_dagilim = np.random.normal(10, 2, (3, 3)) #[cite: 3]
print("\nNormal Dağılımlı Sayılar (normal):\n", normal_dagilim)

# .reshape() Metodu: Mevcut bir dizinin boyutlarını (şeklini) veri kaybetmeden değiştirir[cite: 3].
duz_dizi = np.arange(1, 10) # [1 2 3 4 5 6 7 8 9][cite: 3]
print("\nDüz Dizi (1 Boyutlu):", duz_dizi) #[cite: 3]

# 9 elemanlı bu vektörü 3x3'lük bir matrise çeviriyoruz[cite: 3].
sekillendirilmis_matris = duz_dizi.reshape(3, 3) #[cite: 3]
print("Reshape ile 3x3 Matris Haline Getirilmiş:\n", sekillendirilmis_matris) #[cite: 3]