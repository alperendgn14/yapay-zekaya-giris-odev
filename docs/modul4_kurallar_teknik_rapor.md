# Modül 4 - Teknik Rapor (Mantıksal Bilgi Tabanı ve IF-THEN Kuralları)

Ders: ISE 315 - Yapay Zekaya Giriş  
Konu: Akıllı Hastane ve Otonom Acil Müdahale Sistemi (Modül 4: Kural Tabanlı Tıbbi Karar Destek - Bilgi Tabanı)  
Hazırlayan: SAID ABOU ALLAIL (7. Üye - Mantıksal Bilgi Tabanı Mühendisi)  
Öğrenci No: B221200571  
Kod: [modules/modul4_kurallar.py](../modules/modul4_kurallar.py)  
Ortak Modül Entegrasyonu: [modules/modul4_cikarim.py](../modules/modul4_cikarim.py), [models.py](../models.py), [ortak.py](../ortak.py)

## 1. Teknik Rapor - Modül 4 (Bilgi Tabanı)

### 1.1. Modülün Amacı ve Sistem Akışındaki Yeri

Modül 4, hastanın ölçümlerinden ön tanıları ve gönderileceği hedef birimi belirler. İki parçadan oluşur:

1. **Bilgi Tabanı (`modules/modul4_kurallar.py` - 7. Üye):** Tıbbi olguları, 22 IF-THEN kuralını ve çakışma önceliklerini tutar.
2. **Çıkarım Motoru (`modules/modul4_cikarim.py` - 8. Üye):** Kuralları ileri zincirleme ile çalıştırır ve açıklama üretir.

### 1.2. Tıbbi Olgular ve Eşik Değerleri

`olgulari_cikar(hasta)` hastanın ölçümlerini eşik değerleriyle karşılaştırıp olgulara çevirir.

#### Tablo 4.1 - Olgular ve Eşik Değerleri

| Olgu | Anlamı | Koşul |
| :--- | :--- | :--- |
| `ates_var` | Ateş | ateş ≥ 38.0 |
| `tasikardi` / `bradikardi` | Hızlı / Yavaş nabız | nabız > 100 / < 50 |
| `nabiz_anormal` | Nabız normal değil | taşikardi veya bradikardi |
| `hipertansiyon` | Yüksek tansiyon | ≥ 140 / 90 mmHg |
| `hipertansif_kriz` | Çok yüksek tansiyon | ≥ 180 / 120 mmHg |
| `hipotansiyon` | Düşük tansiyon | büyük tansiyon < 90 |
| `siddetli_agri` / `orta_agri` | Şiddetli / Orta ağrı | ağrı ≥ 8 / 5-7 |
| `gogus_agrisi` | Göğüs ağrısı | `gogus_agrisi = True` |
| `ileri_yas` | İleri yaş | yaş ≥ 65 |
| `troponin_yuksek` | Kalp kası hasarı | troponin ≥ 0.04 |
| `ckmb_yuksek` | Kalp kası hasarı | CK-MB > 5 |
| `lokositoz` | Enfeksiyon belirtisi | WBC > 11000 |
| `anormal_tahlil` | Tahlil normal değil | troponin, CK-MB veya WBC yüksek |
| `risk_bulgusu_yok` | Belirti yok | hiçbir belirti olgusu yoksa |

Tahlil değeri yazı (`"normal"`) veya boş olabildiği için önce `type` ile sayı olup olmadığı kontrol edilir. `isinstance` kullanılmadı çünkü `True`/`False` değerlerini de sayı kabul ediyor.

### 1.3. Kural Tabanı

Kurallar `if` blokları olarak değil, sözlük listesi olarak tutulmuştur. Böylece çıkarım motoru kuralları okuyabilir ve açıklayabilir.

Her kuralda `kosullar` IF kısmı (VE bağlacı), `sonuc` THEN kısmıdır. Koşullar doğruysa sonuç yeni olgu olarak eklenir (Modus Ponens).

* **Ara kurallar (K01-K05):** Yeni olgu üretir, birim seçmez. Zincirleme için kullanılır.
* **Karar kuralları (K06-K22):** Ön tanı ve hedef birim üretir.

**Öncelikler:** 100-80 hayati tehlike, 70-50 enfeksiyon, 45-25 gözlem, 0 risksiz.

#### Tablo 4.2 - Kural Tabanı

| ID | IF | THEN | Hedef Birim | Öncelik |
| :--- | :--- | :--- | :--- | :---: |
| K01 | ates_var ∧ lokositoz | enfeksiyon | - | - |
| K02 | enfeksiyon ∧ tasikardi | sirs | - | - |
| K03 | gogus_agrisi ∧ troponin_yuksek | akut_koroner_sendrom | - | - |
| K04 | gogus_agrisi ∧ ckmb_yuksek | akut_koroner_sendrom | - | - |
| K05 | hipertansif_kriz ∧ ileri_yas | inme_riski | - | - |
| K06 | akut_koroner_sendrom | Akut Koroner Sendrom | KARDIYOLOJI_YBU | 100 |
| K07 | bradikardi ∧ hipotansiyon | Hemodinamik İnstabilite | KIRMIZI_ALAN | 98 |
| K08 | sirs ∧ hipotansiyon | Septik Şok Şüphesi | GENEL_YBU | 95 |
| K09 | siddetli_agri ∧ tasikardi ∧ hipotansiyon | İç Kanama Şüphesi | AMELIYATHANE_1 | 90 |
| K10 | inme_riski | İnme Şüphesi | NOROLOJI_INME | 85 |
| K11 | hipotansiyon | Hipotansiyon | KIRMIZI_ALAN | 80 |
| K12 | sirs | SIRS / Sistemik Enfeksiyon | DAHILIYE_SERVISI | 70 |
| K13 | enfeksiyon | Akut Enfeksiyon | DAHILIYE_SERVISI | 50 |
| K14 | gogus_agrisi | Göğüs Ağrısı Takibi | SARI_ALAN | 45 |
| K15 | siddetli_agri | Şiddetli Ağrı | SARI_ALAN | 40 |
| K16 | ates_var | Ateş Takibi | SARI_ALAN | 35 |
| K17 | nabiz_anormal | Nabız Bozukluğu | SARI_ALAN | 30 |
| K18 | orta_agri | Orta Düzey Ağrı | SARI_ALAN | 30 |
| K19 | hipertansiyon | Hipertansiyon Takibi | SARI_ALAN | 25 |
| K20 | risk_bulgusu_yok | Ayaktan Muayene | YESIL_ALAN | 0 |
| K21 | hipertansif_kriz | Hipertansif Kriz | KIRMIZI_ALAN | 75 |
| K22 | anormal_tahlil | Anormal Tahlil Takibi | SARI_ALAN | 42 |

#### Tablo 4.3 - Zincirleme Örneği (H-002 Ayşe Demir)

| Adım | Kural | Kullanılan Olgular | Üretilen Sonuç |
| :---: | :---: | :--- | :--- |
| 1 | K01 | ates_var, lokositoz | enfeksiyon |
| 2 | K02 | enfeksiyon, tasikardi | sirs |
| 3 | K12 | sirs | DAHILIYE_SERVISI |

### 1.4. Çakışma Çözümü

Birden fazla karar kuralı tetiklenirse `cakisma_coz()` kazananı şu sırayla seçer:

1. **Öncelik:** `oncelik` değeri büyük olan kazanır.
2. **Özgüllük:** Öncelik eşitse koşul sayısı fazla olan kazanır.
3. **Kural sırası:** O da eşitse listede önce gelen kazanır.

### 1.5. Test Sonuçları (test_senaryolari.py vakaları ile)

#### Tablo 4.4 - Test Vakaları

| Vaka | Çalışan Kurallar | Kazanan (Öncelik) | Hedef Birim |
| :--- | :--- | :---: | :--- |
| H-001 Ali Veli | K03, K04, K06, K14, K15, K16, K17, K19 | K06 (100) | KARDIYOLOJI_YBU |
| H-002 Ayşe Demir | K01, K02, K12, K13, K16, K17, K18 | K12 (70) | DAHILIYE_SERVISI |
| H-003 Mehmet Kaya | K20 | K20 (0) | YESIL_ALAN |

### 1.6. Kod Yapısı

| Bölüm | Görevi |
| :--- | :--- |
| Eşik sabitleri | Tıbbi sınır değerleri |
| `BELIRTI_OLGULARI` | Hiçbiri yoksa `risk_bulgusu_yok` eklenir |
| `olgulari_cikar(hasta)` | Olguları `set` olarak döndürür |
| `kural_olustur(...)` | Kural kalıbı |
| `kurallari_getir()` | 22 kuralı döndürür |
| `cakisma_coz(...)` | Kazanan kuralı döndürür |
