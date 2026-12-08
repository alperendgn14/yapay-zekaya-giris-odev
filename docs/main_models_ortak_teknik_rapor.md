# Çekirdek Mimari (`main.py`, `models.py`, `ortak.py`) - Teknik Rapor

Ders: ISE 315 - Yapay Zekaya Giriş  
Konu: Akıllı Hastane ve Otonom Acil Müdahale Sistemi (Çekirdek Sistem Mimarisi, Ortak Veri Modelleri ve Merkezi Orkestrasyon)  
Hazırlayan: Muhammet Alperen Doğan (1. Üye - Proje Koordinatörü ve Sistem Mimarı)  
Öğrenci No: b241200010  
Kod Dosyaları: [main.py](../main.py), [models.py](../models.py), [ortak.py](../ortak.py)  
İlişkili Entegrasyon Dosyaları: [test_senaryolari.py](../test_senaryolari.py), [gui/app.py](../gui/app.py), [modules/modul1_ajan.py](../modules/modul1_ajan.py), [modules/modul2_bilgisiz.py](../modules/modul2_bilgisiz.py), [modules/modul2_bilgili.py](../modules/modul2_bilgili.py), [modules/modul3_alfabeta.py](../modules/modul3_alfabeta.py), [modules/modul4_cikarim.py](../modules/modul4_cikarim.py), [modules/modul5_fuzzy.py](../modules/modul5_fuzzy.py)

---

## 1. Yönetici Özeti ve Katmanlı Çekirdek Mimari

**Akıllı Hastane ve Otonom Acil Müdahale Sistemi**, 10 kişilik proje ekibi tarafından farklı çalışma dallarında (*branch*) geliştirilen beş yapay zeka modülünü (PEAS/graf modelleme, bilgisiz ve bilgili rota arama, Minimax ve Alfa-Beta kaynak tahsisi, kural tabanlı çıkarım motoru, Mamdani bulanık mantık triyajı) ve bir grafik kullanıcı arayüzünü tek bir bütünleşik karar destek platformunda birleştirir.

Bu çoklu geliştirme ortamında birleştirme çakışmalarını önlemek, döngüsel bağımlılıkları engellemek ve tüm modüller arasında tek tip veri akışı sağlamak amacıyla sistemin çekirdek omurgası üç ayrı sorumluluk katmanına bölünmüştür:

| Çekirdek Dosya | Satır | Mimari Desen / Rol | Temel Sorumluluk |
| :--- | :---: | :--- | :--- |
| [models.py](../models.py) | 84 | Veri Sözleşmesi (*DTO / Domain Model*) | Tüm modüllerin paylaştığı 7 temel veri sınıfını ve sıfır bağımlılıklı veri şemalarını tanımlar. |
| [ortak.py](../ortak.py) | 49 | Merkezi Orkestratör (*Facade / Pipeline*) | `SistemOrtak` sınıfı üzerinden 5 yapay zeka modülünü 4 aşamalı deterministik bir analiz akışında birleştirir. |
| [main.py](../main.py) | 17 | Bileşim Kökü (*Composition Root / Entry*) | Graf, başlangıç kaynak kapasitesi ve test vakalarını oluşturup `SistemOrtak` ve GUI katmanına enjekte ederek uygulamayı başlatır. |

```text
+=======================================================================+
|  UYGULAMA GİRİŞİ: main.py (Composition Root)                          |
|   varsayilan_graf_olustur() + test_senaryolari -> SistemOrtak -> GUI  |
+===================================+===================================+
                                    |
                   +----------------+----------------+
                   v                                 v
        +---------------------+           +---------------------+
        |     gui/app.py      |           | test_senaryolari.py |
        |  (Tkinter Arayüzü)  |           |   (CLI Test Akışı)  |
        +----------+----------+           +----------+----------+
                   |                                 |
                   +----------------+----------------+
                                    v
+=======================================================================+
|  MERKEZİ ORKESTRATÖR: ortak.py (SistemOrtak.vaka_analiz_et)           |
|   Modül 4 (Çıkarım) + Modül 5 (Bulanık) -> Modül 3 (AB) -> Modül 2   |
+===================================+===================================+
                                    |
     +--------------+---------------+---------------+--------------+
     v              v               v               v              v
[Modül 1]      [Modül 2]       [Modül 3]       [Modül 4]      [Modül 5]
HastaneGrafi   5 Arama Alg.    Minimax / AB    IF-THEN Motor  Mamdani Fuzzy
     |              |               |               |              |
     +--------------+---------------+---------------+--------------+
                                    v
+=======================================================================+
|  ORTAK VERİ SÖZLEŞMESİ: models.py (Sıfır Dış Bağımlılık)              |
|  Hasta | HastaneDurumu | CikarimSonucu | BulanikSonuc | KaynakKarari  |
|  Dugum | AramaSonucu                                                  |
+=======================================================================+
```

Proje kuralları gereği ana mimari dosyalarına (`models.py`, `ortak.py`, `main.py`) yalnızca sistem mimarı müdahale eder; diğer modüller bu dosyaları salt okunur sözleşme olarak kullanır. Tüm çekirdek katman saf Python ile yazılmış olup hiçbir harici üçüncü parti kütüphane bağımlılığı içermez.

---

## 2. Ortak Veri Modelleri ve Sözleşme Katmanı (`models.py`)

### 2.1. Tasarım İlkeleri

`models.py` bağımlılık grafının en alt (yaprak) katmanında konumlanır ve hiçbir proje modülünü içe aktarmaz. Bu tasarım üç temel kazanım sağlar:

1. **Döngüsel İçe Aktarma (*Circular Import*) Koruması:** Hem tüm yapay zeka modülleri hem de `ortak.py` ve `gui/app.py` aynı anda `models.py` sınıflarını güvenle içe aktarabilir.
2. **Modüller Arası Gevşek Bağlılık (*Loose Coupling*):** Örneğin Modül 3, Modül 5'in bulanıklaştırma ayrıntılarını bilmez; yalnızca `BulanikSonuc.aciliyet_puani` sözleşmesine güvenir. Benzer biçimde GUI, beş farklı arama algoritmasının iç kuyruk yapılarından bağımsız olarak standart `AramaSonucu` nesnelerini tabloya ve haritaya yansıtır.
3. **Sıfırdan Gerçekleme Uyumu:** Harici doğrulama/şema kütüphaneleri kullanılmadan yalın Python sınıfları tercih edilmiştir.

### 2.2. Sınıf Envanteri ve Üretici–Tüketici Matrisi

| # | Sınıf Adı | Kategori | Üretici(ler) | Tüketici(ler) |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `Hasta` | Girdi Alan Modeli | `test_senaryolari.py`, `gui/app.py` | `ortak.py`, Modül 4, Modül 5, `gui/app.py` |
| 2 | `HastaneDurumu` | Ortam / Kaynak Durumu | `test_senaryolari.py`, `gui/app.py`, `kopyala()` | `ortak.py`, Modül 3, `gui/app.py` |
| 3 | `CikarimSonucu` | Modül 4 Çıktı DTO | `modules/modul4_cikarim.py` | `ortak.py`, Modül 3 (`hedef_birim`), `gui/app.py` |
| 4 | `BulanikSonuc` | Modül 5 Çıktı DTO | `modules/modul5_fuzzy.py` | `ortak.py`, Modül 3 (`aciliyet_puani`), `gui/app.py` |
| 5 | `KaynakKarari` | Modül 3 Çıktı DTO | `modules/modul3_minimax.py`, `modul3_alfabeta.py` | `ortak.py`, Modül 2 (`atanan_birim`), `gui/app.py`, `test_senaryolari.py` |
| 6 | `Dugum` | Graf Düğüm Modeli | `modules/modul1_ajan.py` | Modül 1 (`HastaneGrafi`), Modül 2 ($h(n)$), `gui/app.py` |
| 7 | `AramaSonucu` | Modül 2 Çıktı DTO | `modules/modul2_bilgisiz.py`, `modul2_bilgili.py` | `ortak.py`, `gui/app.py` |

### 2.3. Girdi ve Ortam Durumu Modelleri

#### `Hasta` (Satır 1–16)
Acil servise başvuran hastanın demografik verilerini, yaşamsal bulgularını, belirtilerini, laboratuvar tahlillerini ve hastane içi başlangıç konumunu tek bir nesnede toplar:

| Nitelik | Tip | Birim / Aralık | Modüllerdeki Kullanımı |
| :--- | :--- | :--- | :--- |
| `hasta_id`, `ad_soyad` | `str` | Örn. `"H-001"`, `"Ali Veli"` | Vaka kimliği, CLI çıktısı ve GUI başlıkları. |
| `yas` | `int` | Yıl | Modül 4'te `yas >= 65` (`ileri_yas`), Modül 5'te risk ağırlığı. |
| `ates` | `float` | °C | Modül 4'te ateş eşikleri ($\ge 38.0$, $\ge 39.0$), Modül 5'te üyelik fonksiyonları. |
| `nabiz` | `int` | atım/dk | Modül 4'te taşikardi ($>100$) / bradikardi ($<50$), Modül 5'te nabız üyeliği. |
| `buyuk_tansiyon`, `kucuk_tansiyon` | `int` | mmHg (sistolik/diyastolik) | Modül 4'te hipertansiyon, hipertansif kriz ve hipotansiyon olguları; Modül 5'te tansiyon değerlendirmesi. |
| `agri_seviyesi` | `int \| float` | `0`–`10` | Modül 4'te orta (`5–7`) / şiddetli ($\ge 8$) ağrı, Modül 5'te ağrı üyeliği. |
| `gogus_agrisi` | `bool` | `True` / `False` | Modül 4'te akut koroner sendrom zinciri (`K03`, `K04`), Modül 5'te kural güçlendirmesi. |
| `tahlil_sonuclari` | `dict` | Örn. `{"troponin": 0.8, "ckmb": 12, "wbc": 11400}` | Modül 4'te sayısal tahlil eşikleri (`troponin >= 0.04`, `ckmb > 5`, `wbc > 11000`), Modül 5'te troponin analizi. |
| `bulundugu_konum` | `str` | Düğüm ID (örn. `"ACIL_GIRIS"`) | `ortak.py` Adım 4'te 5 arama algoritmasının başlangıç düğümü. |

#### `HastaneDurumu` ve `kopyala()` Metodu (Satır 18–33)
Hastanenin anlık kaynak kısıtlarını 4 tamsayı alanla modeller: `bos_ybu_yatagi`, `bos_ameliyathane`, `musait_cerrahi_ekip` ve `planli_ameliyat_sayisi`.

```python
def kopyala(self):
    """minimax'ta dallanma yaparken mevcut durumu bozmamak için kopya üretimi."""
    return HastaneDurumu(
        self.bos_ybu_yatagi,
        self.bos_ameliyathane,
        self.musait_cerrahi_ekip,
        self.planli_ameliyat_sayisi
    )
```

`kopyala()` metodu **Savunmacı Kopyalama (*Prototype / Defensive Copy*)** desenini uygular ve sistemde iki kritik noktada veri bütünlüğünü korur:
* **Oyun Ağacı Dallanması (Modül 3):** Minimax ve Alfa-Beta algoritmaları derinlik boyunca rakip hamleleri (`MAX` / `MIN`) denerken gerçek hastane durumunun bozulmaması için her dalda yeni bir kopya üretir. `copy.deepcopy` yerine doğrudan 4 tamsayı alanını aktardığından $O(1)$ zaman ve bellek maliyetiyle yüksek performans sunar.
* **Yan Etkisiz GUI Simülasyonu (`gui/app.py`):** Modül 3 tahsis sırasında `hastane_durumu` nesnesini yerinde güncellediği için arayüz her analiz öncesinde `kopyala()` ile izole bir kopya oluşturur.

### 2.4. Çıktı ve Graf Modelleri

| Sınıf | Satır | Temel Nitelikler | Teknik Rolü ve Özel Mantığı |
| :--- | :---: | :--- | :--- |
| `CikarimSonucu` | 35–40 | `on_tanilar`, `hedef_birim`, `aciklama_izleri` | Modül 4'ün tekrarsız ön tanı listesini, öncelik çözümlemesini kazanan hedef birimi (`str \| None`) ve adım adım Modus Ponens gerekçelerini taşır. |
| `BulanikSonuc` | 42–47 | `aciliyet_puani`, `risk_seviyesi`, `uyelik_degerleri` | Modül 5'in `0–100` sürekli aciliyet skorunu, kategorik risk etiketini (`Düşük`, `Orta`, `Yüksek`, `Kritik`) ve girdi/çıktı üyelik dereceleri sözlüğünü taşır. |
| `KaynakKarari` | 49–64 | `tahsis_edildi_mi`, `atanan_birim`, `fayda_puani`, `minimax_dugum_sayisi`, `alfabeta_dugum_sayisi`, `budama_orani` | Modül 3'ün nihai birim atamasını ve Minimax–Alfa-Beta düğüm kıyaslamasını saklar; `budama_orani` değerini kurucu içinde otomatik hesaplar. |
| `Dugum` | 66–73 | `dugum_id`, `ad`, `x`, `y`, `kat` | 30 düğümlü, 3 katlı yerleşke grafının düğüm birimidir. `(x, y, kat)` üçlüsü hem Modül 2 sezgisel fonksiyonlarına ($h_{\text{Manhattan}}, h_{\text{SLD}}$) hem de GUI 3 katlı harita ölçeklemesine kaynaklık eder. |
| `AramaSonucu` | 75–83 | `algoritma_adi`, `rota`, `toplam_maliyet`, `genisletilen_dugum_sayisi`, `islem_suresi_ms` | BFS, DFS, UCS, Greedy ve A\* algoritmalarının kıyaslanabilir ortak çıktısıdır. `modul2_bilgili.py`, `models.py`'yi değiştirmeden dinamik olarak `closed_listesi` niteliğini ekleyerek Açık/Kapalı ilkesiyle genişletme yapar. |

#### `KaynakKarari._hesapla_budama_orani()` Matematiksel Modeli
`KaynakKarari` nesnesi örneklenirken Alfa-Beta budama tasarruf yüzdesi dış katmanlarda tekrar hesaplanmaya gerek kalmadan otomatik türetilir:

$$
\text{Budama Oranı (\%)} =
\begin{cases}
0.0, & N_{\text{MM}} = 0 \\
\operatorname{round}\!\left(\dfrac{N_{\text{MM}} - N_{\text{AB}}}{N_{\text{MM}}} \times 100,\; 2\right), & N_{\text{MM}} > 0
\end{cases}
$$

Burada $N_{\text{MM}}$ standart Minimax'ın, $N_{\text{AB}}$ ise Alfa-Beta budamanın ziyaret ettiği düğüm sayısıdır. $N_{\text{MM}} = 0$ kontrolü sıfıra bölme (`ZeroDivisionError`) hatasına karşı koruma sağlar.

---

## 3. Merkezi Orkestratör ve Modüller Arası Veri Akışı (`ortak.py`)

### 3.1. `SistemOrtak` Sınıfı ve Bağımlılık Enjeksiyonu

`ortak.py`, projedeki beş yapay zeka modülünün tamamını bir araya getiren tek noktadır. `SistemOrtak` sınıfı **Cephe (*Facade*)** ve **Orkestratör (*Orchestrator*)** desenlerini uygular:

```python
class SistemOrtak:
    """tüm yapay zeka modülleri için ortak bir nokta"""
    def __init__(self, hastane_grafi: HastaneGrafi, hastane_durumu: HastaneDurumu):
        self.graf = hastane_grafi
        self.durum = hastane_durumu
```

Graf ve hastane durumu kurucu üzerinden dışarıdan enjekte edilir (*Dependency Injection*). Böylece aynı orkestratör, kod değişikliği olmadan farklı graf senaryoları (ör. karantina/tıkanıklık durumları) veya farklı kaynak kısıtları (ör. sıfır yatak kriz testi) ile çalıştırılabilir.

### 3.2. Dört Aşamalı Karar Destek Boru Hattı (`vaka_analiz_et`)

`vaka_analiz_et(self, hasta: Hasta) -> dict` metodu, tek bir hasta nesnesini alarak tüm yapay zeka modüllerini deterministik bir veri bağımlılığı sırasıyla yürütür:

```text
                        [Girdi: models.Hasta]
                                  |
             +--------------------+--------------------+
             v                                         v
+----------------------------+          +------------------------------+
| ADIM 1: Modül 4 (Çıkarım)  |          | ADIM 2: Modül 5 (Bulanık)    |
| cikarim_yap(hasta)         |          | bulanik_triyaj_hesapla(hasta)|
| -> CikarimSonucu           |          | -> BulanikSonuc              |
|    (hedef_birim, tanılar)  |          |    (aciliyet_puani, risk)    |
+-------------+--------------+          +--------------+---------------+
              | hedef_birim                            | aciliyet_puani
              +-------------------+--------------------+
                                  | + self.durum (HastaneDurumu)
                                  v
+----------------------------------------------------------------------+
| ADIM 3: Modül 3 (Minimax & Alfa-Beta Kaynak Tahsisi)                 |
| kaynak_tahsis_et(self.durum, aciliyet_puani, hedef_birim)            |
| -> KaynakKarari (tahsis_edildi_mi, atanan_birim, budama_orani)       |
+---------------------------------+------------------------------------+
                                  | atanan_birim (+ hasta.bulundugu_konum)
                                  v
+----------------------------------------------------------------------+
| ADIM 4: Modül 2 (5'li Rota Arama & Kıyaslama, self.graf üzerinde)    |
| [bfs_ara, dfs_ara, ucs_ara, greedy_ara, a_star_ara]                  |
| -> list[AramaSonucu]                                                 |
+---------------------------------+------------------------------------+
                                  v
      [Birleşik Sözlük: hasta, cikarim, bulanik, kaynak, arama_sonuclari]
```

1. **Adım 1 — Kural Tabanlı Çıkarım (Modül 4):** `cikarim_yap(hasta)` çalıştırılarak sembolik olgular, ileri zincirleme ön tanıları ve öncelikli `hedef_birim` elde edilir.
2. **Adım 2 — Bulanık Mantık Triyajı (Modül 5):** `bulanik_triyaj_hesapla(hasta)` ile `0–100` arası sürekli `aciliyet_puani` ve risk sınıfı üretilir. Adım 1 ve Adım 2 birbirinden veri bağımsız olup yalnızca `hasta` girdisine bağlıdır.
3. **Adım 3 — Kaynak Tahsisi ve Karar Birleştirme (Modül 3):** Sembolik mantığın önerdiği `hedef_birim` ile bulanık mantığın hesapladığı `aciliyet_puani`, mevcut hastane kapasitesi (`self.durum`) ile birleştirilerek `kaynak_tahsis_et()` fonksiyonuna aktarılır. Burada hem standart Minimax hem de Alfa-Beta budama (varsayılan `derinlik=4`) çalıştırılır.
4. **Adım 4 — Çoklu Rota Arama ve Kıyaslama (Modül 2 & Modül 1):** Başlangıç düğümü `hasta.bulundugu_konum`, hedef düğüm ise Modül 4'ün ham önerisi yerine Modül 3'ün gerçek kapasiteye göre onayladığı `kaynak_karari.atanan_birim` seçilir. Ardından `bfs_ara`, `dfs_ara`, `ucs_ara`, `greedy_ara` ve `a_star_ara` aynı başlangıç–hedef çifti için çalıştırılarak 5 elemanlı karşılaştırma listesi üretilir.

### 3.3. Birleşik Çıktı Sözleşmesi

| Anahtar | Değer Tipi | Açıklama | Tüketici Katmanlar |
| :--- | :--- | :--- | :--- |
| `"hasta"` | `Hasta` | Analiz edilen hasta nesnesi | GUI bağlam bilgisi |
| `"cikarim"` | `CikarimSonucu` | Ön tanılar, önerilen birim, kural gerekçe izleri | GUI *Ön Tanı* kartı |
| `"bulanik"` | `BulanikSonuc` | Aciliyet puanı, risk etiketi, üyelik değerleri | GUI *Triyaj* kartı, `test_senaryolari.py` |
| `"kaynak"` | `KaynakKarari` | Tahsis onayı, atanan birim, fayda ve budama metrikleri | GUI *Kaynak* kartı, `test_senaryolari.py` |
| `"arama_sonuclari"` | `list[AramaSonucu]` | 5 arama algoritmasının maliyet, düğüm, süre ve rota çıktıları | GUI *Tablo* ve *Harita* sekmeleri |

### 3.4. Durum Yönetimi ve Uç Durum Davranışları

* **Yerinde Kapasite Güncellemesi (*In-Place Mutation*):** `kaynak_tahsis_et()` tahsis onaylandığında `self.durum` alanlarını doğrudan eksiltir. Bu davranış `test_senaryolari.py` içerisindeki ardışık çoklu hasta akışında gerçekçi kaynak tüketimini simüle eder. Buna karşılık `gui/app.py`, her tekil analiz öncesinde `self.koordinator.durum = self.hastane_durumu.kopyala()` ataması yaparak kullanıcı sayaçlarının istemsiz değişmesini engeller.
* **Kapasite Tükenmesi (`atanan_birim = None`):** Kapasite tamamen dolduğunda Modül 3 `atanan_birim=None` döndürür. Adım 4'te `hedef=None` beş arama fonksiyonuna geçildiğinde `HastaneGrafi.id_duzenle(None)` metodu `""` döndürür; `dugum_getir("")` sonucu `None` olduğu için tüm arama algoritmaları çökmeden boş rota (`rota=[]`, `toplam_maliyet=float("inf")`, `genisletilen_dugum_sayisi=0`) üretir.
* **Düğüm Kimliği Normalizasyonu:** `test_senaryolari.py`'de `H-001` için `"acil_giris"`, `H-002` ve `H-003` için `"ACIL_GIRIS"` biçimi kullanılmıştır. Arama algoritmaları `graf.id_duzenle()` aracılığıyla büyük/küçük harf ve Türkçe karakter farklarını otomatik standartlaştırır.

---

## 4. Uygulama Giriş Noktası ve Başlatma Mimarisi (`main.py`)

### 4.1. Bileşim Kökü (*Composition Root*) ve Bağımlılık İzolasyonu

`main.py` (17 satır), projenin tek resmi başlatma noktasıdır. Alt yapay zeka modüllerini (Modül 2–5) ve `models.py` dosyasını doğrudan içe aktarmaz; yalnızca dört üst seviye bileşeni (`varsayilan_graf_olustur`, `SistemOrtak`, `ornek_hastane_durumu_getir`/`test_vakalarini_getir`, `arayuzu_baslat`) birleştirir. Bu katman izolasyonu sayesinde alt modüllerdeki algoritma veya veri modeli değişiklikleri başlangıç noktasında kırılmaya yol açmaz.

### 4.2. Beş Adımlı Başlatma Akışı

| Adım | İfade | Üretilen Bileşen | Sistemdeki İşlevi |
| :---: | :--- | :--- | :--- |
| **1** | `graf = varsayilan_graf_olustur()` | `HastaneGrafi` | 3 katlı, 2 bloklu ve 30 düğümlü hastane grafı $G=(V,E)$ nesnesini oluşturur. |
| **2** | `hastane_durumu = ornek_hastane_durumu_getir()` | `HastaneDurumu` | Kısıtlı kaynak rekabeti senaryosunu yükler (`YBÜ=1, Ameliyathane=1, Ekip=2, Planlı=3`). |
| **3** | `test_vakalari = test_vakalarini_getir()` | `list[Hasta]` | Kritik (`H-001`), orta (`H-002`) ve düşük (`H-003`) riskli üç örnek hastayı getirir. |
| **4** | `koordinator = SistemOrtak(graf, hastane_durumu)` | `SistemOrtak` | Grafı ve başlangıç kaynak durumunu merkezi orkestratöre enjekte eder. |
| **5** | `arayuzu_baslat(koordinator, test_vakalari)` | GUI Olay Döngüsü | Tkinter penceresini açar, `H-001` vakası için ilk uçtan uca analizi otomatik çalıştırır ve etkileşimli döngüyü (`mainloop`) başlatır. |

Dosya sonundaki `if __name__ == "__main__": main()` koruması, `main.py` başka bir betik veya test aracı tarafından içe aktarıldığında grafik pencerenin kendiliğinden açılmasını engeller.

### 4.3. Sistem Çalıştırma Modlarının Karşılaştırması

| Komut | Hedef Dosya | Çalışma Biçimi | Kullanım Amacı |
| :--- | :--- | :--- | :--- |
| `python main.py` | [main.py](../main.py) | Tam Sistem (GUI) | Önerilen ana çalıştırma yolu; graf, kaynak durumu ve test vakalarını tek merkezden kurup GUI'ye aktarır. |
| `python gui/app.py` | [gui/app.py](../gui/app.py) | Bağımsız GUI | Parametresiz çağrıda GUI kendi varsayılan graf ve `SistemOrtak` örneğini oluşturur. |
| `python test_senaryolari.py` | [test_senaryolari.py](../test_senaryolari.py) | Komut Satırı (CLI) | Grafik arayüz açmadan 3 referans vaka üzerinde ardışık analiz yapıp konsol özeti üretir. |

> **Çalışma Dizini Notu:** Paket içe aktarmalarının (`modules.*`, `gui.*`) çözümlenebilmesi için komutların proje kök dizininden (`yapay-zekaya-giris-odev`) çalıştırılması gerekir.

---

## 5. Uçtan Uca Entegrasyon ve Referans Senaryo Doğrulaması

Varsayılan başlangıç kapasitesinde (`Boş YBÜ: 1`, `Boş Ameliyathane: 1`, `Cerrahi Ekip: 2`, `Planlı Ameliyat: 3`) `main.py` $\to$ `SistemOrtak` boru hattından geçirilen üç ortak test vakasının uçtan uca sonuçları aşağıda özetlenmiştir:

| Vaka | Klinik Profil Özeti | Modül 4 (Ana Ön Tanı $\to$ Hedef) | Modül 5 (Puan / Risk) | Modül 3 (Atanan Birim, MM$\to$AB, Budama) | Modül 2 (`A*` Maliyeti) |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **H-001 — Ali Veli (64Y)** | Göğüs ağrısı, Ateş `39.1°C`, Nabız `132`, KB `165/100`, Troponin `0.8` | Akut Koroner Sendrom $\to$ `KARDIYOLOJI_YBU` | `74.71` (*Yüksek*) | `KARDIYOLOJI_YBU` (`45 -> 21`, **%53.33**) | `111.0` |
| **H-002 — Ayşe Demir (42Y)** | Ateş `38.0°C`, Nabız `104`, Ağrı `5`, WBC `11400` | SIRS / Sistemik Enfeksiyon $\to$ `DAHILIYE_SERVISI` | `55.46` (*Yüksek*) | `DAHILIYE_SERVISI` (`73 -> 36`, **%50.68**) | `132.0` |
| **H-003 — Mehmet Kaya (24Y)** | Ateş `36.8°C`, Nabız `76`, KB `115/75`, Ağrı `2`, WBC `7200` | Ayaktan Poliklinik Muayenesi $\to$ `YESIL_ALAN` | `14.34` (*Düşük*) | `YESIL_ALAN` (`49 -> 30`, **%38.78**) | `32.0` |

Birinci kritik vaka (`ACIL_GIRIS -> KARDIYOLOJI_YBU`) için `ortak.py` Adım 4'te üretilen 5 arama algoritmasının karşılaştırmalı metrikleri:

| Algoritma | Toplam Maliyet $g(n)$ | Genişletilen Düğüm | Optimalite |
| :--- | :---: | :---: | :---: |
| **BFS** | `167.0` | `24` | Optimal Değil |
| **DFS** | `363.0` | `23` | Optimal Değil |
| **UCS** | `111.0` | `20` | **Optimal** |
| **Greedy (Manhattan)** | `111.0` | `10` | Garanti Yok |
| **A\* (Manhattan)** | `111.0` | `14` | **Optimal** |

Sonuçlar, üç çekirdek dosyanın tüm yapay zeka modüllerini veri kaybı veya tip uyuşmazlığı olmadan uçtan uca bağladığını ve A\* algoritmasının UCS ile aynı optimal maliyeti (`111.0`) daha az düğüm genişleterek (`14` vs `20`) bulduğunu doğrulamaktadır.

---

## 6. Mimari Değerlendirme, Sınırlılıklar ve Geliştirme Önerileri

`main.py`, `models.py` ve `ortak.py` toplam 150 satırlık yalın ve bakımı kolay bir çekirdek omurga sunmaktadır. Kod incelemesi doğrultusunda ileri sürümler için önerilen somut teknik iyileştirmeler şunlardır:

1. **`models.py` — Belge Dizisi ve Tip Güvenliği:**
   * `HastaneDurumu` sınıfının docstring ifadesi (*"hastanedeki acil hastaların durumunu tutar"*) sınıfın gerçek rolünü yansıtacak şekilde *"hastanedeki kaynak kapasitelerinin durumunu tutar"* olarak güncellenmelidir.
   * Python standart kütüphanesindeki `@dataclass` ve tip ek açıklamaları (`Optional[str]`, `dict[str, Any]` vb.) kullanılarak otomatik `__repr__` ve statik tip denetimi kazanılabilir; `Hasta.tahlil_sonuclari` kurucu içinde `dict(tahlil_sonuclari or {})` ile savunmacı kopyalanabilir.
2. **`ortak.py` — Kısa Devre Koruması ve Parametrik Kontrol:**
   * `kaynak_karari.atanan_birim is None` durumunda 5 arama algoritmasını çağırmak yerine doğrudan boş `AramaSonucu` listesi döndürülerek gereksiz çağrılar elenebilir.
   * `vaka_analiz_et(hasta, sezgisel="manhattan", derinlik=4, durumu_guncelle=True)` imzasıyla sezgisel fonksiyon seçimi, Minimax derinliği ve kaynak mutasyonu orkestratör düzeyinde yönetilebilir; dönüş sözlüğü yerine tipli bir `AnalizPaketi` DTO'su tanımlanabilir.
3. **`main.py` — Başsız (*Headless*) Çalışma ve Hata Yönetimi:**
   * `argparse` ile `--cli` / `--headless` seçeneği eklenerek grafik ekranı bulunmayan ortamlarda doğrudan konsol akışı çalıştırılabilir; `arayuzu_baslat` çağrısı `tk.TclError` istisnasına karşı koruma altına alınabilir.
