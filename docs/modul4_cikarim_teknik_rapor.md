# Modül 4 - Teknik Rapor

Ders: ISE 315 - Yapay Zekaya Giriş  
Konu: Akıllı Hastane ve Otonom Acil Müdahale Sistemi (Modül 4: Kural Tabanlı Çıkarım Motoru)  
Hazırlayan: Agah Faruk Küçük (8. Üye - Çıkarım Motoru ve Açıklama Modülü Sorumlusu)  
Öğrenci No: B241200004
Kod: [modules/modul4_cikarim.py](../modules/modul4_cikarim.py)  
Kural ve Olgu Tabanı: [modules/modul4_kurallar.py](../modules/modul4_kurallar.py)  
Ortak Modül Entegrasyonu: [ortak.py](../ortak.py)

## 1. Teknik Rapor - Modül 4 (Kural Tabanlı Çıkarım)

### 1.1. Modülün Amacı ve Sistem Akışındaki Yeri

Modül 4, hastanın yaşamsal bulgularını, belirtilerini ve laboratuvar sonuçlarını sembolik olgulara dönüştürür. Bu olgular, IF-THEN biçimindeki kurallarla değerlendirilerek ön tanı adayları ve yönlendirilecek hastane birimi belirlenir. Çıkarım sırasında uygulanan kurallar ve seçilen karar, `aciklama_izleri` listesinde açıklanır.

Modül, kural motoru ile bilgi tabanını iki dosyada ayırır:

1. **Çıkarım Motoru (`modules/modul4_cikarim.py`):** `cikarim_yap(hasta)` başlangıç olgularını alır, kuralları ileri zincirleme ile çalıştırır, karar kuralları arasındaki çakışmayı çözer ve `CikarimSonucu` döndürür.
2. **Mantıksal Bilgi Tabanı (`modules/modul4_kurallar.py`):** Ham hasta verilerinden olguları çıkarır, 22 IF-THEN kuralını tanımlar ve öncelik tabanlı çakışma çözümünü sağlar.

`ortak.py` içindeki `SistemOrtak.vaka_analiz_et(hasta)` çıkarım fonksiyonunu çağırır. Dönen `hedef_birim`, kaynak tahsisi ve rota arama aşamalarına aktarılır.

```text
  [models.Hasta: vital bulgular, belirtiler, tahliller]
                         |
                         v
  +-------------------------------------------------------+
  | MODÜL 4 - KURAL TABANLI ÇIKARIM                      |
  | olgulari_cikar() -> başlangıç olguları               |
  | IF-THEN kuralları -> ileri zincirleme / Modus Ponens |
  | cakisma_coz() -> öncelikli hedef birim               |
  +-------------------------------------------------------+
                |                         |
                v                         v
       [on_tanilar, hedef_birim]   [aciklama_izleri]
                |
                v
  [Modül 3: kaynak tahsisi] -> [Modül 2: rota arama]
```

### 1.2. Olgu Çıkarımı ve Hasta Verileri

`olgulari_cikar(hasta)`, `Hasta` nesnesindeki sayısal veya mantıksal değerleri kural motorunun kullanacağı sembolik olgulara çevirir. Örneğin ateş eşiği karşılandığında `ates_var`, yüksek WBC sonucunda `lokositoz`, göğüs ağrısı varsa `gogus_agrisi` oluşturulur. Olgular küme (`set`) içinde tutulduğu için aynı olgu birden fazla kez eklenmez.

#### Tablo 4.1 - Başlıca Olgu Eşikleri

| Hasta verisi | Olgu üretme koşulu |
| :--- | :--- |
| Ateş | `ates >= 38.0`: `ates_var` |
| Nabız | `nabiz > 100`: `tasikardi`; `nabiz < 50`: `bradikardi`; her ikisi de `nabiz_anormal` üretir |
| Tansiyon | Sistolik `>= 140` veya diyastolik `>= 90`: `hipertansiyon` |
| Hipertansif kriz | Sistolik `>= 180` veya diyastolik `>= 120`: `hipertansif_kriz` |
| Hipotansiyon | Sistolik tansiyon `< 90`: `hipotansiyon` |
| Ağrı | `agri_seviyesi >= 8`: `siddetli_agri`; 5–7: `orta_agri` |
| Yaş | `yas >= 65`: `ileri_yas` |
| Troponin | Boolean olmayan sayısal değer `>= 0.04`: `troponin_yuksek` ve `anormal_tahlil` |
| CK-MB | Boolean olmayan sayısal değer `> 5`: `ckmb_yuksek` ve `anormal_tahlil` |
| WBC | Boolean olmayan sayısal değer `> 11000`: `lokositoz` ve `anormal_tahlil` |
| Göğüs ağrısı | `gogus_agrisi` doğruysa `gogus_agrisi` |

Tahliller sözlük biçiminde okunur. Sayısal olmayan değerler eşik karşılaştırmasına alınmaz. Kodda `type(deger) in (int, float)` kontrolü kullanıldığı için `True` ve `False` sayısal tahlil değeri olarak kabul edilmez. Herhangi bir anormal sayısal tahlil `anormal_tahlil` olgusunu üretir. Belirti olgularından hiçbiri bulunmadığında varsayılan poliklinik kuralının kullanılabilmesi için `risk_bulgusu_yok` eklenir.

### 1.3. IF-THEN Kural Yapısı ve Modus Ponens

Kurallar, `kural_olustur()` tarafından standart bir sözlük yapısında tutulur:

| Alan | Görevi |
| :--- | :--- |
| `id` | Kural kimliği (`K01`–`K22`) |
| `kosullar` | IF bölümü; listedeki bütün olgular doğru olmalıdır (VE) |
| `sonuc` | THEN bölümü; koşullar sağlandığında eklenecek olgu |
| `oncelik` | Karar kuralları arasındaki önem sırası |
| `tani` | Kullanıcıya gösterilecek ön tanı |
| `hedef_birim` | Hastane grafındaki hedef düğüm kimliği |
| `aciklama` | Kuralın neden çalıştığını anlatan gerekçe |

Modus Ponens mantığı şu biçimdedir:

$$
(P_1 \land P_2 \land \dots \land P_n) \rightarrow Q,\quad
P_1, P_2, \dots, P_n \text{ doğruysa } Q \text{ çıkarılır.}
$$

Kodda `all(kosul in olgular for kosul in kural["kosullar"])` ifadesi IF koşullarının tamamını denetler. Hepsi doğruysa `olgular.add(kural["sonuc"])` ile THEN sonucu yeni olgu olarak eklenir. Bu, kuralların seçilen Python sözlük yapısıyla uygulanmış Modus Ponens çıkarımıdır; Prolog kütüphanesi kullanılmamaktadır.

### 1.4. İleri Zincirleme Algoritması

PDF isterinde ileri veya geri zincirleme yöntemlerinden en az birinin uygulanması yeterlidir. Bu modül başlangıç olgularından yeni sonuçlara ilerleyen ileri zincirlemeyi kullanır.

`cikarim_yap(hasta)` algoritmasının özeti:

1. `olgulari_cikar(hasta)` ile başlangıç olgularını alır ve ayrı bir çalışma kümesi oluşturur.
2. Henüz çalışmamış ve tüm koşulları mevcut olgularda bulunan kuralları `uygun_kurallar` listesine toplar.
3. Uygun kuralların kimliklerini `calisan_kurallar` kümesine ekleyerek her kuralın aynı çıkarımda bir kez çalışmasını sağlar.
4. Her kuralın `sonuc` olgusunu çalışma kümesine ekler ve açıklama izini üretir.
5. Hedef birimi olan karar kurallarını ayrıca saklar.
6. Yeni olguların yeni kuralları tetikleyip tetiklemediğini yeniden kontrol eder.
7. Çalıştırılabilecek kural kalmadığında döngüyü bitirir ve karar kurallarını değerlendirir.

Bir turun başında uygun kuralların listesi oluşturulur. O turda eklenen olgular, sonraki turda yeni kuralları etkinleştirir. Böylece çıkarım, başlangıç olgularından başlayıp yeni sonuçlar üzerinden ilerler ve uygulanabilir kural kalmadığında sabit noktaya ulaşır.

#### Örnek Zincir

Hastada `ates_var`, `lokositoz` ve `tasikardi` olgularının bulunduğunu varsayalım:

```text
ates_var + lokositoz
        | K01
        v
    enfeksiyon + tasikardi
        | K02
        v
       sirs
```

K01 enfeksiyon olgusunu, K02 ise bu yeni olgu ile taşikardiyi kullanarak SIRS olgusunu üretir. Daha sonraki turda bu olgular K12 ve K13 gibi karar kurallarını tetikleyebilir.

### 1.5. Ara Kurallar ve Karar Kuralları

K01–K05 zincirleme için ara olgular üretir:

| Kural | IF koşulları | THEN sonucu |
| :--- | :--- | :--- |
| K01 | Ateş ve lökositoz | `enfeksiyon` |
| K02 | Enfeksiyon ve taşikardi | `sirs` |
| K03 | Göğüs ağrısı ve yüksek troponin | `akut_koroner_sendrom` |
| K04 | Göğüs ağrısı ve yüksek CK-MB | `akut_koroner_sendrom` |
| K05 | Hipertansif kriz ve ileri yaş | `inme_riski` |

K06–K22 ön tanı ve hedef birim üreten karar kurallarıdır:

| Kural | Karar koşulu | Ön tanı | Hedef birim | Öncelik |
| :--- | :--- | :--- | :--- | :---: |
| K06 | Akut koroner sendrom | Akut Koroner Sendrom | `KARDIYOLOJI_YBU` | 100 |
| K07 | Bradikardi ve hipotansiyon | Hemodinamik İnstabilite | `KIRMIZI_ALAN` | 98 |
| K08 | SIRS ve hipotansiyon | Septik Şok Şüphesi | `GENEL_YBU` | 95 |
| K09 | Şiddetli ağrı, taşikardi ve hipotansiyon | İç Kanama Şüphesi | `AMELIYATHANE_1` | 90 |
| K10 | İnme riski | İnme Şüphesi | `NOROLOJI_INME` | 85 |
| K11 | Hipotansiyon | Hipotansiyon | `KIRMIZI_ALAN` | 80 |
| K12 | SIRS | SIRS / Sistemik Enfeksiyon | `DAHILIYE_SERVISI` | 70 |
| K13 | Enfeksiyon | Akut Enfeksiyon | `DAHILIYE_SERVISI` | 50 |
| K14 | Göğüs ağrısı | EKG/Troponin Takibi | `SARI_ALAN` | 45 |
| K15 | Şiddetli ağrı | Şiddetli Ağrı | `SARI_ALAN` | 40 |
| K16 | Ateş | Ateş Takibi | `SARI_ALAN` | 35 |
| K17 | Anormal nabız | Nabız Bozukluğu | `SARI_ALAN` | 30 |
| K18 | Orta düzey ağrı | Orta Düzey Ağrı | `SARI_ALAN` | 30 |
| K19 | Hipertansiyon | Hipertansiyon Takibi | `SARI_ALAN` | 25 |
| K20 | Risk bulgusu yok | Ayaktan Poliklinik Muayenesi | `YESIL_ALAN` | 0 |
| K21 | Hipertansif kriz | Hipertansif Kriz | `KIRMIZI_ALAN` | 75 |
| K22 | Anormal tahlil | Anormal Tahlil Takibi | `SARI_ALAN` | 42 |

### 1.6. Çakışma Çözümü ve Ön Tanı Seçimi

Aynı hasta için birden fazla karar kuralı tetiklenebilir. Örneğin akut koroner sendromlu bir hastada göğüs ağrısı, ateş ve anormal nabız için de kurallar çalışabilir. [`cakisma_coz()`](../modules/modul4_kurallar.py) hedef birimi belirleyen kuralı şu sırayla seçer:

1. Önceliği yüksek olan kural kazanır.
2. Öncelikler eşitse koşul sayısı fazla olan (daha özel) kural kazanır.
3. Öncelik ve koşul sayısı eşitse kural listesindeki ilk kural korunur.

Motor, tetiklenen bütün karar kurallarının tanılarını tekrarsız olarak `on_tanilar` listesine ekler. Ancak `hedef_birim`, yalnızca kazanan kuraldan alınır. Kazanan kural ve öncelik değeri `aciklama_izleri` içinde belirtilir.

### 1.7. Açıklanabilirlik ve Dönüş Değeri

`_kural_izini_olustur(kural)` bir kuralın hazır `aciklama` metnini kullanır. Bu alan boşsa koşulları ve sonucu birleştirerek gerekçe üretir. `cikarim_yap()` başlangıç olgularını, çalışan her kuralı ve hedef birim seçimini `aciklama_izleri` listesinde toplar.

Fonksiyon, [`models.py`](../models.py) içindeki `CikarimSonucu` nesnesini döndürür:

* `on_tanilar`: Tetiklenen karar kurallarından elde edilen ön tanılar.
* `hedef_birim`: Öncelik çözümlemesi sonunda seçilen hastane birimi. Kazanan yoksa `None`.
* `aciklama_izleri`: Başlangıç olguları, kural gerekçeleri ve son karar.

### 1.8. Test Senaryoları ve Sınırlılıklar

Çıkarım modülü üzerinde yürütülen odaklı çalışma zamanı kontrollerinde:

| Senaryo | Beklenen hedef | Doğrulanan kural akışı |
| :--- | :--- | :--- |
| Akut koroner sendrom | `KARDIYOLOJI_YBU` | K03 → K06 |
| Ateş, lökositoz ve taşikardi | `DAHILIYE_SERVISI` | K01 → K02 → K12/K13 |
| Belirti/risk bulgusu olmayan vaka | `YESIL_ALAN` | K20 |
| Hipertansif kriz | `KIRMIZI_ALAN` | K21 |
| Yüksek troponin, göğüs ağrısı olmadan | `SARI_ALAN` | K22 |
| Boolean tahlil girdisi (`True`) | `YESIL_ALAN` | K22 tetiklenmez; K20 çalışır |

Python sözdizimi kontrolünde hata bulunmamıştır. Önceki odaklı kontrollerde akut koroner sendrom, enfeksiyon/SIRS ve düşük risk senaryolarının hedef birimleri ve kural izleri doğrulanmıştır. Güncel bilgi tabanı sonrası hipertansif kriz, anormal sayısal tahlil ve Boolean tahlil girdisinin reddedilmesi için yapılan kontroller de geçmiştir. Tam proje senaryo çalıştırması ise kontrol sırasında `modules/modul5_fuzzy.py` içinde `bulanik_triyaj_hesapla` fonksiyonu henüz tanımlı olmadığından `ImportError` ile durmuştur. Bu eksik, Modül 4 çıkarım kodundan değil, tamamlanmamış Bulanık Mantık modülünün entegrasyonundan kaynaklanır.

Modül, projedeki kural ve eşiklere dayalı ön tanı/yönlendirme prototipidir; klinik tanı yerine geçmez. Çıktıların doğruluğu bilgi tabanındaki kuralların ve eşiklerin doğruluğuna bağlıdır.
