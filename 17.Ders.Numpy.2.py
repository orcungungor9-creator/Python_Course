# Veri Bilimi Temelleri -17- NumPy -2- (Matematiksel ve İstatistiksel Operasyonlar)

# Bu derste oluşturduğumuz diziler (array) üzerinde hesaplamalar yapmayı öğreneceğiz.
# Özellikle ekonometrik modellerin (örneğin EKK/OLS tahmincilerinin) arka planında yatan 
# lineer cebir ve matris işlemleri için NumPy'ın bu özellikleri temel yapı taşıdır.

import numpy as np

# --------------------------------------------------------
# 1. BÖLÜM: TEMEL MATEMATİKSEL İŞLEMLER
# --------------------------------------------------------
print("--- 1. TEMEL MATEMATİKSEL OPERASYONLAR ---\n")

a = np.array([1, 2, 3]) #[cite: 3]
b = np.array([4, 5, 6]) #[cite: 3]

print(f"A Dizisi: {a}")
print(f"B Dizisi: {b}\n")

# Klasik artı/eksi operatörleri (+, -) de çalışır ancak NumPy'ın kendi fonksiyonları
# büyük veri setlerinde bellek yönetimi açısından daha profesyoneldir.
print("Toplama (add)      :", np.add(a, b))      #[cite: 3]
print("Çıkarma (subtract) :", np.subtract(a, b)) #[cite: 3]
print("Çarpma (multiply)  :", np.multiply(a, b)) #[cite: 3]

# --------------------------------------------------------
# 2. BÖLÜM: LİNEER CEBİR VE MATRİS İŞLEMLERİ (LINALG)
# --------------------------------------------------------
print("\n--- 2. LİNEER CEBİR (MATRİS) İŞLEMLERİ ---\n")

# Vektörel (Nokta) Çarpım: İki dizinin matris çarpım kuralına göre çarpılıp toplanmasıdır.
print("A ve B'nin Nokta Çarpımı (dot):", np.dot(a, b)) #[cite: 3]

A = np.array([[1, 2], [3, 4]]) #[cite: 3]
print("\nA Matrisi:\n", A)

# Transpoz: Satırları sütun, sütunları satır yapar. Regresyon formüllerinde çok sık kullanılır.
print("\nMatrisin Transpozu (A.T):\n", A.T) #[cite: 3]

# Determinant: Matrisin tersinin alınıp alınamayacağını gösteren skaler değer.
print("\nMatrisin Determinantı (linalg.det):", np.linalg.det(A)) #[cite: 3]

# Matrisin Tersi (Inverse): Bir matrisin kendisiyle çarpıldığında birim matrisi veren matristir.
print("Matrisin Tersi (linalg.inv):\n", np.linalg.inv(A)) #[cite: 3]

# --------------------------------------------------------
# 3. BÖLÜM: İLERİ MATEMATİKSEL DÖNÜŞÜMLER
# --------------------------------------------------------
print("\n--- 3. İLERİ MATEMATİKSEL DÖNÜŞÜMLER ---\n")

# Veri setlerindeki aşırı çarpıklıkları (outliers) düzeltmek veya doğrusal olmayan
# ilişkileri doğrusallaştırmak için uygulanan temel dönüşümlerdir.

print("A'nın Karekökü (sqrt) :", np.sqrt(a)) #[cite: 3]
print("A'nın Üssü (exp)      :", np.exp(a))  #[cite: 3]
print("B'nin Doğal Logaritması (log):", np.log(b)) #[cite: 3]

# --------------------------------------------------------
# 4. BÖLÜM: TOPLULAŞTIRMA (AGGREGATION) VE İSTATİSTİK
# --------------------------------------------------------
print("\n--- 4. İSTATİSTİKSEL VE TOPLULAŞTIRICI METODLAR ---\n")

# Dizinin içindeki tüm elemanları değerlendirip tek bir özet sonuç çıkaran fonksiyonlar.
print(f"A Dizisi İçin; Toplam: {a.sum()}, Min: {a.min()}, Max: {a.max()}") #[cite: 3]

# Veri biliminin temel merkezi eğilim ve yayılım ölçüleri (Kendi notlarımıza ek olarak):
istatistik_dizisi = np.array([10, 20, 30, 40, 50, 60])

print(f"\nİstatistik Dizisi: {istatistik_dizisi}")
print("Aritmetik Ortalama (mean)    :", istatistik_dizisi.mean())
print("Varyans (var)                :", istatistik_dizisi.var())
print("Standart Sapma (std)         :", istatistik_dizisi.std())