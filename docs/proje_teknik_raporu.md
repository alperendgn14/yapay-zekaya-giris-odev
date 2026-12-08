# ISE 315 - Yapay Zekaya Giriş Ödevi: Akıllı Hastane ve Otonom Acil Müdahale Sistemi — Bütünleşik Teknik Rapor

## Ekip Görev Dağılımı ve Dosya Sorumluluk Tablosu

| No | İsim Soyisim | Öğrenci No | Görev / Rol | Düzenlenecek Dosya | Çalışma Dalı (Branch) | Sorumluluk Kapsamı |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Muhammet Alperen Doğan** | `B241200010` | Proje Koordinatörü ve Sistem Mimarı | `models.py`, `ortak.py`, `main.py`, `test_senaryolari.py` | `main` | Ortak veri sınıfları, modüller arası veri akışı, PR denetimi ve birleştirme |
| **2** | **Metehan Şahin** | `B251200353` | Ajan ve Durum Uzayı Modelleme Uzmanı (PEAS) | `modules/modul1_ajan.py` | `feat/modul1-ajan-graf` | PEAS tablosu, ortam karakterizasyonu ve hastane grafı G=(V,E) |
| **3** | **Hüseyin Sahillioğulları** | `B241200063` | Bilgisiz Arama Algoritmaları | `modules/modul2_bilgisiz.py` | `feat/modul2-bilgisiz` | `OPEN`/`CLOSED` listeleriyle BFS, DFS (veya IDS) ve UCS algoritmaları |
| **4** | **Ahmed Al-shakaa** | `B221200566` | Bilgili Arama Algoritmaları | `modules/modul2_bilgili.py` | `feat/modul2-bilgili` | Manhattan & Kuş Uçuşu sezgisel fonksiyonları h(n), Greedy ve A* |
| **5** | **Eren Utku Çakar** | `B241200056` | Rekabetçi Arama ve Minimax | `modules/modul3_minimax.py` | `feat/modul3-minimax` | Sıfır toplamlı kaynak paylaşım oyun ağacı ve düğüm sayacıyla Minimax |
| **6** | **Yavuz Selim Erim** | `B241200024` | Alfa-Beta Budama ve Performans Analizi | `modules/modul3_alfabeta.py` | `feat/modul3-alfabeta` | Statik değerlendirme fonksiyonu, $\alpha-\beta$ budama ve tasarruf oranı |
| **7** | **Said Abou Allail** | `B221200571` | Mantıksal Bilgi Tabanı ve IF-THEN Kuralları | `modules/modul4_kurallar.py` | `feat/modul4-bilgi-tabani` | Tıbbi olgular, 15–20 IF-THEN kuralı ve çakışma öncelikleri |
| **8** | **Agah Faruk Küçük** | `B241200004` | Çıkarım Motoru ve Açıklama Mekanizması | `modules/modul4_cikarim.py` | `feat/modul4-cikarim` | İleri/Geri zincirleme motoru ve adım adım "Neden-Sonuç" açıklaması |
| **9** | **Yusuf İslam Kaya** | `B241200030` | Bulanık Mantık ve Matematiksel Modelleme | `modules/modul5_fuzzy.py` | `feat/modul5-fuzzy` | Üçgen/yamuk üyelik fonksiyonları, Mamdani çıkarımı ve Centroid hesabı |
| **10** | **Zehra Ebrar Erbağ** | `B241200043` | Grafik Arayüz, Entegrasyon ve Test | `gui/app.py` | `feat/gui-entegrasyon` | Canlı demo arayüzü, karşılaştırma tabloları ve uçtan uca test |

## İçindekiler

1. **Bölüm 1 — Çekirdek Mimari (main.py, models.py, ortak.py)** (Muhammet Alperen Doğan) — Kaynak: `main_models_ortak_teknik_rapor.md`
2. **Bölüm 2 — Modül 1: Ajan Mimarisi, PEAS ve Durum Uzayı Grafı** (Metehan Şahin) — Kaynak: `modul1_teknik_rapor.md`
3. **Bölüm 3 — Modül 2: Bilgisiz Arama Algoritmaları (BFS, DFS, UCS)** (Hüseyin Sahillioğulları) — Kaynak: `modul2_bilgisiz_teknik_rapor.md`
4. **Bölüm 4 — Modül 2: Bilgili Arama Algoritmaları (Greedy ve A*)** (Ahmed Al-shakaa) — Kaynak: `modul2_bilgili_teknik_rapor.md`
5. **Bölüm 5 — Modül 3: Rekabetçi Arama ve Minimax** (Eren Utku Çakar) — Kaynak: `modul3_minimax_teknik_rapor.md`
6. **Bölüm 6 — Modül 3: Alfa-Beta Budama ve Statik Değerlendirme** (Yavuz Selim Erim) — Kaynak: `modul3_alfabeta teknik rapor.md`
7. **Bölüm 7 — Modül 4: Mantıksal Bilgi Tabanı ve IF-THEN Kuralları** (Said Abou Allail) — Kaynak: `modul4_kurallar_teknik_rapor.md`
8. **Bölüm 8 — Modül 4: Çıkarım Motoru ve Açıklama Mekanizması** (Agah Faruk Küçük) — Kaynak: `modul4_cikarim_teknik_rapor.md`
9. **Bölüm 9 — Modül 5: Bulanık Mantık ve Matematiksel Modelleme** (Yusuf İslam Kaya) — Kaynak: `modul5_teknik_rapor.md`
10. **Bölüm 10 — Grafik Arayüz (GUI), Entegrasyon ve Test** (Zehra Ebrar Erbağ) — Kaynak: `gui_entegrasyon_teknik_rapor.md`
11. **Ek A — Modül 1: Ajan Mimarisi (PEAS), Ortam Analizi ve Hastane Grafı** (Metehan Şahin) — Kaynak: `modul1_peas_ve_graf_tasarimi.md`

---

## Bölüm 1: Çekirdek Mimari (`main.py`, `models.py`, `ortak.py`) - Teknik Rapor

Ders: ISE 315 - Yapay Zekaya Giriş  
Konu: Akıllı Hastane ve Otonom Acil Müdahale Sistemi (Çekirdek Sistem Mimarisi, Ortak Veri Modelleri ve Merkezi Orkestrasyon)  
Hazırlayan: Muhammet Alperen Doğan (1. Üye - Proje Koordinatörü ve Sistem Mimarı)  
Öğrenci No: b241200010  
Kod Dosyaları: [main.py](../main.py), [models.py](../models.py), [ortak.py](../ortak.py)  
İlişkili Entegrasyon Dosyaları: [test_senaryolari.py](../test_senaryolari.py), [gui/app.py](../gui/app.py), [modules/modul1_ajan.py](../modules/modul1_ajan.py), [modules/modul2_bilgisiz.py](../modules/modul2_bilgisiz.py), [modules/modul2_bilgili.py](../modules/modul2_bilgili.py), [modules/modul3_alfabeta.py](../modules/modul3_alfabeta.py), [modules/modul4_cikarim.py](../modules/modul4_cikarim.py), [modules/modul5_fuzzy.py](../modules/modul5_fuzzy.py)

---

### 1. Yönetici Özeti ve Katmanlı Çekirdek Mimari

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

### 2. Ortak Veri Modelleri ve Sözleşme Katmanı (`models.py`)

#### 2.1. Tasarım İlkeleri

`models.py` bağımlılık grafının en alt (yaprak) katmanında konumlanır ve hiçbir proje modülünü içe aktarmaz. Bu tasarım üç temel kazanım sağlar:

1. **Döngüsel İçe Aktarma (*Circular Import*) Koruması:** Hem tüm yapay zeka modülleri hem de `ortak.py` ve `gui/app.py` aynı anda `models.py` sınıflarını güvenle içe aktarabilir.
2. **Modüller Arası Gevşek Bağlılık (*Loose Coupling*):** Örneğin Modül 3, Modül 5'in bulanıklaştırma ayrıntılarını bilmez; yalnızca `BulanikSonuc.aciliyet_puani` sözleşmesine güvenir. Benzer biçimde GUI, beş farklı arama algoritmasının iç kuyruk yapılarından bağımsız olarak standart `AramaSonucu` nesnelerini tabloya ve haritaya yansıtır.
3. **Sıfırdan Gerçekleme Uyumu:** Harici doğrulama/şema kütüphaneleri kullanılmadan yalın Python sınıfları tercih edilmiştir.

#### 2.2. Sınıf Envanteri ve Üretici–Tüketici Matrisi

| # | Sınıf Adı | Kategori | Üretici(ler) | Tüketici(ler) |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `Hasta` | Girdi Alan Modeli | `test_senaryolari.py`, `gui/app.py` | `ortak.py`, Modül 4, Modül 5, `gui/app.py` |
| 2 | `HastaneDurumu` | Ortam / Kaynak Durumu | `test_senaryolari.py`, `gui/app.py`, `kopyala()` | `ortak.py`, Modül 3, `gui/app.py` |
| 3 | `CikarimSonucu` | Modül 4 Çıktı DTO | `modules/modul4_cikarim.py` | `ortak.py`, Modül 3 (`hedef_birim`), `gui/app.py` |
| 4 | `BulanikSonuc` | Modül 5 Çıktı DTO | `modules/modul5_fuzzy.py` | `ortak.py`, Modül 3 (`aciliyet_puani`), `gui/app.py` |
| 5 | `KaynakKarari` | Modül 3 Çıktı DTO | `modules/modul3_minimax.py`, `modul3_alfabeta.py` | `ortak.py`, Modül 2 (`atanan_birim`), `gui/app.py`, `test_senaryolari.py` |
| 6 | `Dugum` | Graf Düğüm Modeli | `modules/modul1_ajan.py` | Modül 1 (`HastaneGrafi`), Modül 2 ($h(n)$), `gui/app.py` |
| 7 | `AramaSonucu` | Modül 2 Çıktı DTO | `modules/modul2_bilgisiz.py`, `modul2_bilgili.py` | `ortak.py`, `gui/app.py` |

#### 2.3. Girdi ve Ortam Durumu Modelleri

##### `Hasta` (Satır 1–16)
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

##### `HastaneDurumu` ve `kopyala()` Metodu (Satır 18–33)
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

#### 2.4. Çıktı ve Graf Modelleri

| Sınıf | Satır | Temel Nitelikler | Teknik Rolü ve Özel Mantığı |
| :--- | :---: | :--- | :--- |
| `CikarimSonucu` | 35–40 | `on_tanilar`, `hedef_birim`, `aciklama_izleri` | Modül 4'ün tekrarsız ön tanı listesini, öncelik çözümlemesini kazanan hedef birimi (`str \| None`) ve adım adım Modus Ponens gerekçelerini taşır. |
| `BulanikSonuc` | 42–47 | `aciliyet_puani`, `risk_seviyesi`, `uyelik_degerleri` | Modül 5'in `0–100` sürekli aciliyet skorunu, kategorik risk etiketini (`Düşük`, `Orta`, `Yüksek`, `Kritik`) ve girdi/çıktı üyelik dereceleri sözlüğünü taşır. |
| `KaynakKarari` | 49–64 | `tahsis_edildi_mi`, `atanan_birim`, `fayda_puani`, `minimax_dugum_sayisi`, `alfabeta_dugum_sayisi`, `budama_orani` | Modül 3'ün nihai birim atamasını ve Minimax–Alfa-Beta düğüm kıyaslamasını saklar; `budama_orani` değerini kurucu içinde otomatik hesaplar. |
| `Dugum` | 66–73 | `dugum_id`, `ad`, `x`, `y`, `kat` | 30 düğümlü, 3 katlı yerleşke grafının düğüm birimidir. `(x, y, kat)` üçlüsü hem Modül 2 sezgisel fonksiyonlarına ($h_{\text{Manhattan}}, h_{\text{SLD}}$) hem de GUI 3 katlı harita ölçeklemesine kaynaklık eder. |
| `AramaSonucu` | 75–83 | `algoritma_adi`, `rota`, `toplam_maliyet`, `genisletilen_dugum_sayisi`, `islem_suresi_ms` | BFS, DFS, UCS, Greedy ve A\* algoritmalarının kıyaslanabilir ortak çıktısıdır. `modul2_bilgili.py`, `models.py`'yi değiştirmeden dinamik olarak `closed_listesi` niteliğini ekleyerek Açık/Kapalı ilkesiyle genişletme yapar. |

##### `KaynakKarari._hesapla_budama_orani()` Matematiksel Modeli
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

### 3. Merkezi Orkestratör ve Modüller Arası Veri Akışı (`ortak.py`)

#### 3.1. `SistemOrtak` Sınıfı ve Bağımlılık Enjeksiyonu

`ortak.py`, projedeki beş yapay zeka modülünün tamamını bir araya getiren tek noktadır. `SistemOrtak` sınıfı **Cephe (*Facade*)** ve **Orkestratör (*Orchestrator*)** desenlerini uygular:

```python
class SistemOrtak:
    """tüm yapay zeka modülleri için ortak bir nokta"""
    def __init__(self, hastane_grafi: HastaneGrafi, hastane_durumu: HastaneDurumu):
        self.graf = hastane_grafi
        self.durum = hastane_durumu
```

Graf ve hastane durumu kurucu üzerinden dışarıdan enjekte edilir (*Dependency Injection*). Böylece aynı orkestratör, kod değişikliği olmadan farklı graf senaryoları (ör. karantina/tıkanıklık durumları) veya farklı kaynak kısıtları (ör. sıfır yatak kriz testi) ile çalıştırılabilir.

#### 3.2. Dört Aşamalı Karar Destek Boru Hattı (`vaka_analiz_et`)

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

#### 3.3. Birleşik Çıktı Sözleşmesi

| Anahtar | Değer Tipi | Açıklama | Tüketici Katmanlar |
| :--- | :--- | :--- | :--- |
| `"hasta"` | `Hasta` | Analiz edilen hasta nesnesi | GUI bağlam bilgisi |
| `"cikarim"` | `CikarimSonucu` | Ön tanılar, önerilen birim, kural gerekçe izleri | GUI *Ön Tanı* kartı |
| `"bulanik"` | `BulanikSonuc` | Aciliyet puanı, risk etiketi, üyelik değerleri | GUI *Triyaj* kartı, `test_senaryolari.py` |
| `"kaynak"` | `KaynakKarari` | Tahsis onayı, atanan birim, fayda ve budama metrikleri | GUI *Kaynak* kartı, `test_senaryolari.py` |
| `"arama_sonuclari"` | `list[AramaSonucu]` | 5 arama algoritmasının maliyet, düğüm, süre ve rota çıktıları | GUI *Tablo* ve *Harita* sekmeleri |

#### 3.4. Durum Yönetimi ve Uç Durum Davranışları

* **Yerinde Kapasite Güncellemesi (*In-Place Mutation*):** `kaynak_tahsis_et()` tahsis onaylandığında `self.durum` alanlarını doğrudan eksiltir. Bu davranış `test_senaryolari.py` içerisindeki ardışık çoklu hasta akışında gerçekçi kaynak tüketimini simüle eder. Buna karşılık `gui/app.py`, her tekil analiz öncesinde `self.koordinator.durum = self.hastane_durumu.kopyala()` ataması yaparak kullanıcı sayaçlarının istemsiz değişmesini engeller.
* **Kapasite Tükenmesi (`atanan_birim = None`):** Kapasite tamamen dolduğunda Modül 3 `atanan_birim=None` döndürür. Adım 4'te `hedef=None` beş arama fonksiyonuna geçildiğinde `HastaneGrafi.id_duzenle(None)` metodu `""` döndürür; `dugum_getir("")` sonucu `None` olduğu için tüm arama algoritmaları çökmeden boş rota (`rota=[]`, `toplam_maliyet=float("inf")`, `genisletilen_dugum_sayisi=0`) üretir.
* **Düğüm Kimliği Normalizasyonu:** `test_senaryolari.py`'de `H-001` için `"acil_giris"`, `H-002` ve `H-003` için `"ACIL_GIRIS"` biçimi kullanılmıştır. Arama algoritmaları `graf.id_duzenle()` aracılığıyla büyük/küçük harf ve Türkçe karakter farklarını otomatik standartlaştırır.

---

### 4. Uygulama Giriş Noktası ve Başlatma Mimarisi (`main.py`)

#### 4.1. Bileşim Kökü (*Composition Root*) ve Bağımlılık İzolasyonu

`main.py` (17 satır), projenin tek resmi başlatma noktasıdır. Alt yapay zeka modüllerini (Modül 2–5) ve `models.py` dosyasını doğrudan içe aktarmaz; yalnızca dört üst seviye bileşeni (`varsayilan_graf_olustur`, `SistemOrtak`, `ornek_hastane_durumu_getir`/`test_vakalarini_getir`, `arayuzu_baslat`) birleştirir. Bu katman izolasyonu sayesinde alt modüllerdeki algoritma veya veri modeli değişiklikleri başlangıç noktasında kırılmaya yol açmaz.

#### 4.2. Beş Adımlı Başlatma Akışı

| Adım | İfade | Üretilen Bileşen | Sistemdeki İşlevi |
| :---: | :--- | :--- | :--- |
| **1** | `graf = varsayilan_graf_olustur()` | `HastaneGrafi` | 3 katlı, 2 bloklu ve 30 düğümlü hastane grafı $G=(V,E)$ nesnesini oluşturur. |
| **2** | `hastane_durumu = ornek_hastane_durumu_getir()` | `HastaneDurumu` | Kısıtlı kaynak rekabeti senaryosunu yükler (`YBÜ=1, Ameliyathane=1, Ekip=2, Planlı=3`). |
| **3** | `test_vakalari = test_vakalarini_getir()` | `list[Hasta]` | Kritik (`H-001`), orta (`H-002`) ve düşük (`H-003`) riskli üç örnek hastayı getirir. |
| **4** | `koordinator = SistemOrtak(graf, hastane_durumu)` | `SistemOrtak` | Grafı ve başlangıç kaynak durumunu merkezi orkestratöre enjekte eder. |
| **5** | `arayuzu_baslat(koordinator, test_vakalari)` | GUI Olay Döngüsü | Tkinter penceresini açar, `H-001` vakası için ilk uçtan uca analizi otomatik çalıştırır ve etkileşimli döngüyü (`mainloop`) başlatır. |

Dosya sonundaki `if __name__ == "__main__": main()` koruması, `main.py` başka bir betik veya test aracı tarafından içe aktarıldığında grafik pencerenin kendiliğinden açılmasını engeller.

#### 4.3. Sistem Çalıştırma Modlarının Karşılaştırması

| Komut | Hedef Dosya | Çalışma Biçimi | Kullanım Amacı |
| :--- | :--- | :--- | :--- |
| `python main.py` | [main.py](../main.py) | Tam Sistem (GUI) | Önerilen ana çalıştırma yolu; graf, kaynak durumu ve test vakalarını tek merkezden kurup GUI'ye aktarır. |
| `python gui/app.py` | [gui/app.py](../gui/app.py) | Bağımsız GUI | Parametresiz çağrıda GUI kendi varsayılan graf ve `SistemOrtak` örneğini oluşturur. |
| `python test_senaryolari.py` | [test_senaryolari.py](../test_senaryolari.py) | Komut Satırı (CLI) | Grafik arayüz açmadan 3 referans vaka üzerinde ardışık analiz yapıp konsol özeti üretir. |

> **Çalışma Dizini Notu:** Paket içe aktarmalarının (`modules.*`, `gui.*`) çözümlenebilmesi için komutların proje kök dizininden (`yapay-zekaya-giris-odev`) çalıştırılması gerekir.

---

### 5. Uçtan Uca Entegrasyon ve Referans Senaryo Doğrulaması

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

### 6. Mimari Değerlendirme, Sınırlılıklar ve Geliştirme Önerileri

`main.py`, `models.py` ve `ortak.py` toplam 150 satırlık yalın ve bakımı kolay bir çekirdek omurga sunmaktadır. Kod incelemesi doğrultusunda ileri sürümler için önerilen somut teknik iyileştirmeler şunlardır:

1. **`models.py` — Belge Dizisi ve Tip Güvenliği:**
   * `HastaneDurumu` sınıfının docstring ifadesi (*"hastanedeki acil hastaların durumunu tutar"*) sınıfın gerçek rolünü yansıtacak şekilde *"hastanedeki kaynak kapasitelerinin durumunu tutar"* olarak güncellenmelidir.
   * Python standart kütüphanesindeki `@dataclass` ve tip ek açıklamaları (`Optional[str]`, `dict[str, Any]` vb.) kullanılarak otomatik `__repr__` ve statik tip denetimi kazanılabilir; `Hasta.tahlil_sonuclari` kurucu içinde `dict(tahlil_sonuclari or {})` ile savunmacı kopyalanabilir.
2. **`ortak.py` — Kısa Devre Koruması ve Parametrik Kontrol:**
   * `kaynak_karari.atanan_birim is None` durumunda 5 arama algoritmasını çağırmak yerine doğrudan boş `AramaSonucu` listesi döndürülerek gereksiz çağrılar elenebilir.
   * `vaka_analiz_et(hasta, sezgisel="manhattan", derinlik=4, durumu_guncelle=True)` imzasıyla sezgisel fonksiyon seçimi, Minimax derinliği ve kaynak mutasyonu orkestratör düzeyinde yönetilebilir; dönüş sözlüğü yerine tipli bir `AnalizPaketi` DTO'su tanımlanabilir.
3. **`main.py` — Başsız (*Headless*) Çalışma ve Hata Yönetimi:**
   * `argparse` ile `--cli` / `--headless` seçeneği eklenerek grafik ekranı bulunmayan ortamlarda doğrudan konsol akışı çalıştırılabilir; `arayuzu_baslat` çağrısı `tk.TclError` istisnasına karşı koruma altına alınabilir.

---

## Bölüm 2: Modül 1 - Teknik Rapor

Ders: ISE 315 - Yapay Zekaya Giriş
Konu: Akıllı Hastane ve Otonom Acil Müdahale Sistemi (Modül 1: Ajan Mimarisi, PEAS ve Durum Uzayı)
Hazırlayan: Metehan Şahin (2. Üye - Ajan ve Durum Uzayı Modelleme)
Öğrenci No: B251200353
Kod: [modules/modul1_ajan.py](../modules/modul1_ajan.py)
Ek Şema ve Tablolar: [docs/modul1_peas_ve_graf_tasarimi.md](modul1_peas_ve_graf_tasarimi.md)

### 1. Teknik Rapor - Modül 1

#### 1.1. Sistem Mimarisi ve Alt Ajanlar

Acil servise bir hasta girdiğinde ilk klinik değerlendirmeden boş yatak veya ameliyathane tahsisine, oradan da hastanın ilgili birime taşınmasına kadar olan süreç `SistemOrtak.vaka_analiz_et(hasta)` üzerinden yürür. Bu akış birbirini besleyen üç alt ajana ayrılmıştır:

1. **Akıllı Triyaj ve Klinik Karar Ajanı (Modül 4 ve 5):** `Hasta` nesnesinden yaşamsal bulguları ve tahlil değerlerini alır. Kural tabanlı çıkarım (`cikarim_yap`) ile ön tanıları ve önerilen hedef birimi belirler, bulanık mantık denetleyicisi (`bulanik_triyaj_hesapla`) ile 0-100 arası aciliyet puanı üretir.
2. **Acil Müdahale ve Kaynak Koordinasyon Ajanı (Modül 3):** Triyajdan gelen aciliyet puanını ve hedef birim talebini `HastaneDurumu` içindeki kısıtlı kaynaklarla (boş YBÜ yatağı, boş ameliyathane, müsait cerrahi ekip, planlı ameliyat sayısı) birlikte ele alır. Acil Vaka Triyaj Masası ile Planlı Operasyon Yönetimi arasındaki çatışmayı Minimax ve Alfa-Beta budama ile çözüp nihai `atanan_birim` kararını verir.
3. **Otonom Sedye ve İlaç Transfer Robotu (Modül 1 ve 2):** Hastanın bulunduğu başlangıç noktasından (`ACIL_GIRIS` vb.) atanan hedef birime giden rotayı 3 katlı ve 2 bloklu hastane grafı `G = (V, E)` üzerinde BFS, DFS, UCS, Greedy Best-First ve A* algoritmalarıyla hesaplar.

Tüm sistemi tek bir ajan altında toplamak yerine üç ayrı alt ajan tanımlanmasının sebebi, her aşamanın kullandığı sensörlerin, ürettiği aksiyonların ve ölçtüğü başarının farklı olmasıdır.

```text
  [Hasta Gelisi: models.Hasta]
               |
               v
  +----------------------------------------------------------+
  | 1. AKILLI TRIYAJ VE KLINIK KARAR AJANI (Modul 4 & 5)     |
  |    - Kural tabanli on tani + aciklama izi                |
  |    - Mamdani bulanik mantik ile 0-100 aciliyet puani     |
  +----------------------------------------------------------+
               |  (on_tanilar, hedef_birim, aciliyet_puani)
               v
  +----------------------------------------------------------+
  | 2. ACIL MUDAHALE VE KAYNAK KOORDINASYON AJANI (Modul 3)  |
  |    - Acil Triyaj vs Planli Operasyon (Minimax / A-B)     |
  |    - Bos YBU yatagi, ameliyathane ve ekip tahsisi        |
  +----------------------------------------------------------+
               |  (atanan_birim)
               v
  +----------------------------------------------------------+
  | 3. OTONOM SEDYE VE ILAC TRANSFER ROBOTU (Modul 1 & 2)    |
  |    - 30 dugumlu, 3 katli hastane grafi G = (V, E)        |
  |    - BFS, DFS, UCS, Greedy ve A* rota karsilastirmasi    |
  +----------------------------------------------------------+
```

#### 1.2. PEAS Analizi ve Gerekçeleri

PEAS tablolarında yer alan canlı hasta monitörü, LiDAR, RFID ve fiziksel sedye/robot hareketleri akıllı hastane mimarisinin kavramsal bileşenleridir. Çalışan Python prototipinde ise bu algılayıcılar ve fiziksel hareketler örnek `Hasta` / `HastaneDurumu` verileri ve güncellenen graf maliyetleri üzerinden simüle edilmektedir.

##### Tablo 1.1 - Bütünleşik Sistem Özeti (`sistem_genel_peas_getir`)

| Bileşen | Tanım | Seçim Gerekçesi |
| :--- | :--- | :--- |
| P (Performans Ölçütü) | Kritik hastaları doğru birime en kısa sürede ve yüksek doğrulukla ulaştırmak, kısıtlı yatak/ameliyathane kullanımında faydayı artırmak ve verilen kararları açıklanabilir üretmek. | Acilde vakayı geciktirmek ya da yanlış servise yollamak büyük risk taşır. Başarıyı sadece hızla değil doğruluk ve açıklanabilirlikle birlikte ölçmek gerekir. |
| E (Ortam) | Acil servis, 3 katlı ve 2 bloklu hastane yerleşkesi, anlık boş yatak ve ekip kapasitesi, hastaların vital/tahlil verileri ve koridor trafiği. | Kararları hem tıbbi bulgular hem boş yatak/ekip durumu hem de bina içi fiziksel trafik etkilediği için ortam bu üç katmanı kapsar. |
| A (Eyleyiciler) | Ön tanı ve triyaj etiketi atama, yatak/ameliyathane tahsis kararı verme, planlı operasyonu koruma ya da erteleme, transfer robotu için rota çıkarma. | Sistem dışarıyı sadece uyarı basarak değil, klinik yönlendirme, kaynak ayırma ve robot hareketi başlatarak etkiler. |
| S (Sensörler) | Simülasyonda: `Hasta` ve `HastaneDurumu` nesne alanları, `HastaneGrafi` düğüm/maliyet verileri. (Kavramsal donanım karşılığı: vital monitörler, laboratuvar sistemleri, kaynak doluluk ekranları, konum/engel sensörleri ve asansör durum sinyali.) | Doğru karar verebilmek için hasta cihazlarından, hastane kaynak sisteminden ve koridor algılayıcılarından aynı anda veri gelmelidir. |

##### Tablo 1.2 - Akıllı Triyaj ve Klinik Karar Ajanı (Model + Fayda Tabanlı Hibrit)

| Bileşen | Tanım | Seçim Gerekçesi |
| :--- | :--- | :--- |
| P (Performans Ölçütü) | Kritik vakaları (kırmızı alan) kaçırmadan yakalama, ön tanıların tahlillerle tutarlı olması, 0-100 bulanık puanın gerçek riske uyması ve adım adım gerekçe üretebilme. | Ağır hastayı düşük riskli diye yeşil alana almak en tehlikeli hatadır. Doktorun güvenmesi için kararın gerekçesi de görünmelidir. |
| E (Ortam) | Acil triyaj masası; hastanın vital bulguları, tahlil sonuçları, tıbbi kurallar ve keskin sınırı olmayan semptom aralıkları (`Hasta`, `CikarimSonucu`, `BulanikSonuc`). | 37.9 ile 38.1 derece ateş arasında keskin bir sınır yoktur. Ortam hem kesin IF-THEN kuralları hem bulanık aralıklar içerir. |
| A (Eyleyiciler) | Ön tanı listesi çıkarma, risk seviyesi (`düşük/orta/yüksek/kritik`) belirleme, hedef klinik birim seçme ve neden-sonuç açıklama izi oluşturma. | Bu ajan fiziksel taşıma yapmaz; sonraki adımları tetikleyecek klinik karar ve öncelik etiketi üretir. |
| S (Sensörler) | Simülasyonda: `Hasta` sınıfındaki ateş, nabız, tansiyon, ağrı, göğüs ağrısı ve tahlil alanları. (Kavramsal donanım karşılığı: ateş ölçer, EKG/nabız monitörü, tansiyon cihazı ve laboratuvar analizörleri.) | `models.py` içindeki `Hasta` sınıfında tutulan ateş, nabız, tansiyon ve tahlil alanları doğrudan bu sensörlere karşılık gelir. |

##### Tablo 1.3 - Acil Müdahale ve Kaynak Koordinasyon Ajanı (Fayda Tabanlı ve Rekabetçi)

| Bileşen | Tanım | Seçim Gerekçesi |
| :--- | :--- | :--- |
| P (Performans Ölçütü) | Kısıtlı YBÜ yatağı, ameliyathane ve cerrahi ekip dağıtımında yüksek fayda skoru üretme; kritik hastayı bekletmeden planlı ameliyatları dengede tutma ve Alfa-Beta ile yüksek budama oranı (%) yakalama. | Her talebe onay verilemez; acil hasta ile planlı operasyon arasında denge kurulmalı ve oyun ağacı gereksiz dallardan arınmalıdır. |
| E (Ortam) | Anlık boş YBÜ yatağı, boş ameliyathane, müsait cerrahi ekip sayısı, planlı operasyon yükü ve Acil Triyaj Masası ile Planlı Operasyon Yönetimi arasındaki rekabet (`HastaneDurumu`, `KaynakKarari`). | Modül 3 sıfır toplamlı iki oyunculu problem olduğu için ortamın odağı kısıtlı `HastaneDurumu` kaynakları üzerindeki çatışmadır. |
| A (Eyleyiciler) | Yatak veya ameliyathane tahsisini onaylama ya da reddetme, alternatif uygun birime yönlendirme, gerekirse planlı ameliyatı erteleme. | Kaynak yöneticisinin sahaya etkisi sadece birim atama ve ameliyat takvimini güncelleme kararlarıdır. |
| S (Sensörler) | Simülasyonda: `HastaneDurumu` kaynak sayaçları, `BulanikSonuc.aciliyet_puani` ve `CikarimSonucu.hedef_birim` girdileri. (Kavramsal donanım karşılığı: hastane kaynak yönetim ve ameliyat takvimi sistemi.) | Tahsis yaparken hem eldeki boş yatak sayısını hem de gelen vakanın aciliyet derecesini bilmek zorundadır. |

##### Tablo 1.4 - Otonom Sedye ve İlaç Transfer Robotu (Hedef Tabanlı + Maliyet Duyarlı)

| Bileşen | Tanım | Seçim Gerekçesi |
| :--- | :--- | :--- |
| P (Performans Ölçütü) | Başlangıçtan hedef birime ulaşma başarısı, en düşük toplam geçiş maliyeti g(n) (birim: eşdeğer transfer süresi/puanı = mesafe + yoğunluk + asansör), sıfır sedye/steril kural ihlali ve A* ile daha az düğüm genişletme. | En az düğüm geçen yol kalabalıksa hastayı geciktirir. O yüzden hem eşdeğer transfer süresi/puanı g(n), hem kural uyumu hem genişletilen düğüm sayısı ölçülmelidir. |
| E (Ortam) | 2 bloklu ve 3 katlı akıllı hastane yerleşke grafı G=(V,E); ayrı transfer koridorları, zemin ana holü, 1. kat geçiş köprüsü, 3 ayrı asansör çekirdeği ve 2 personel acil merdiveni. | Hastaneler tek katlı düz bir grid değildir; klinik odalardan ayrı transfer koridorları, bloklar arası köprü, asansörler ve steril hatlar bulunur. |
| A (Eyleyiciler) | Simülasyonda: geçerli komşu düğüm seçimi ve sedye/steril kısıtlı rota üretimi (`sadece_sedye_uygun`, `steril_izin` filtreleriyle). (Kavramsal donanım: robot sürüş/dönüş eyleyicileri ve kartlı kapı geçiş isteği.) | Graf katmanında geçerli geçiş seçimleri `komsulari_getir()` filtreleriyle kısıtlanır; fiziksel motor ve kartlı kapı kontrolü kavramsal katmandadır. |
| S (Sensörler) | Simülasyonda: başlangıç/hedef düğüm ID'si, `HastaneGrafi` koordinatları `(x, y, kat)`, kenar maliyetleri ve kısıt bayrakları. (Kavramsal donanım: RFID/beacon iç konum, koridor LiDAR'ı ve asansör arıza/doluluk sinyali.) | Gerçek binada GPS çekmeyeceği için RFID/LiDAR/asansör sensörleri kavramsal olarak tanımlanmış, yazılımda ise graf verileriyle simüle edilmiştir. |

#### 1.3. Ortam Karakterizasyonu (`ortam_karakterizasyonunu_getir`)

1. **Gözlemlenebilirlik - Kısmi Gözlemlenebilir (Partially Observable | Rota Alt Problemi: Tam Gözlemlenebilir):** Sensörler vital bulguları ve boş yatak sayısını okur; ancak tam tetkik çıkmadan iç patolojiler, hastanenin anlık koridor yoğunluğu veya yoldaki yeni ambulanslar tümüyle görülemez (anlık yoğunluğun tam görülememesi kısmi gözlemlenebilirliğe örnektir). Sabit haritada ise tüm düğümler, geçişler ve maliyetler görülebildiği için rota arama alt problemi tam gözlemlenebilir kabul edilir.
2. **Belirlenebilirlik - Stokastik (Stochastic | Rota Alt Problemi: Deterministik):** Hastanın durumu müdahaleye rağmen kötüleşebilir, asansör arızalanabilir ya da aynı anda birden fazla acil gelebilir. Aynı karar her seferinde aynı sonucu garantilemez. Sabit maliyetli graf araması kendi içinde deterministik bir alt problemdir.
3. **Karar Bağlılığı - Ardışık (Sequential):** Şimdi verilen bir YBÜ yatağı ya da ameliyathane tahsisi sonraki vakaların kullanabileceği kaynağı azaltır, seçilen birim sonraki rota süresini etkiler. Kararlar birbirinden kopuk değildir.
4. **Zaman Değişimi - Dinamik (Rota Alt Problemi: Statik):** Gerçek hastane ajan hesaplama yaparken bile değiştiği için dinamiktir. Ancak yazılımda arama sırasında graf sabit olduğundan Modül 1-2 rota bulma alt problemi statiktir; dinamiklik aramalar arası `koridor_yogunlugu_guncelle()`, `asansor_gecikmesi_uygula()` ve `asansor_arizasi_uygula()` ile simüle edilir.
5. **Ajan Yapısı - Çoklu Ajan (İşbirlikçi + Rekabetçi | Rota Alt Problemi: Tek Ajanlı):** Bütün sistemde Triyaj Ajanı ile Transfer Robotu işbirlikçi, Modül 3'te Acil Triyaj Masası ile Planlı Operasyon Yönetimi rekabetçidir. Yalnızca graf üzerinde rota arama alt problemi ise tek ajanlı (Single-Agent) çözülür.
6. **Durum Uzayı Yapısı (Ek) - Hibrit (Ayrık + Sürekli):** Odalar ve yatak sayıları ayrık; ateş, nabız, tansiyon ve süre süreklidir. Modül 5'te bulanık mantık kurmamızın sebebi de budur.
7. **Ortam Bilgisi (Ek) - Kısmen Bilinen (Partially Known | Rota Alt Problemi: Bilinen):** Sabit haritada kat planı, düğüm geçişleri ve yol maliyetleri baştan tanımlıdır ve tamamen bilinir (rota alt problemi bilinen ortamdır). Hastane genelinde ise klinik müdahale eyleminin hastayı kesin iyileştirme veya kötüleştirme olasılığı, yoğun saatlerde asansör çağırma veya koridor kullanımının gecikme olasılık dağılımı ve acil kaynak tahsisinin planlı ameliyatları erteleme olasılığı baştan tam bilinmediği için genel ortam kısmen bilinen kabul edilir.

#### 1.4. Hastane Yerleşkesi Durum Uzayı Grafı G = (V, E)

Hastane yerleşkesi 2 bloklu (A Blok: Acil, Tanı, Yoğun Bakım, Nöroloji/Dahiliye; B Blok: Laboratuvar, Cerrahi, Merkezi Eczane) ve 3 katlı (Kat 0, 1, 2) bir graf olarak modellenmiştir. Klinik birimlerin koridor gibi kullanılmasını önlemek için 12 klinik/servis odasının tamamı ayrı transfer koridorlarına tek kapıdan (yaprak düğüm olarak) bağlanır; böylece transfer rotaları başka bir klinik birimin içinden geçmez. İki blok birbirine tüm 3 katta toplam 6 geçitle bağlanır: Kat 0'da 3 koridor (`TRIYAJ_MASASI <-> B_SERVIS_KORIDORU_K0`, `ZEMIN_ANA_HOL <-> B_SERVIS_KORIDORU_K0`, `ZEMIN_ANA_HOL <-> B_ASANSOR_K0`), Kat 1'de `GECIS_KOPRUSU_K1` üzerinden 2 bağlantı (`B_ASANSOR_K1` ve `STERIL_KORIDOR_K1`) ve Kat 2'de 1 servis koridoru (`SERVIS_KORIDORU_K2 <-> B_ASANSOR_K2`):

- **Düğümler (30 adet):** Kat 0'da 13, Kat 1'de 10, Kat 2'de 7 düğüm bulunur (12 yaprak klinik birim + 18 koridor/hol/köprü/asansör). Her düğüm `models.Dugum(dugum_id, ad, x, y, kat)` ile tanımlıdır.
- **Kenarlar (39 adet çift yönlü bağlantı):** 37 tanesi sedye ve transfer robotu geçişine uygundur (`sedye_uygun=True`), 2 tanesi ise sadece yaya doktor veya kuryenin çıkabildiği koridordan koridora personel acil merdivenidir (`sedye_uygun=False`).
- **Maliyet modeli:** Kenar ağırlığı `maliyet(u, v) = fiziksel_mesafe(u, v) + ek_maliyet(u, v)` şeklinde kurulmuştur. Ek maliyet kalabalık koridorlardaki insan yoğunluğunu, steril hava kilidi geçişini veya asansör beklemesini temsil eder. Böylece az adımlı ama kalabalık `ZEMIN_ANA_HOL -> GENEL_ASANSOR` hattı pahalı kalırken, UCS ve A* daha düşük maliyetli yolları seçer.
- **A* kabul edilebilirlik şartı ve geçerlilik sınırı:** Hazırlanan üç haritada her kenar maliyeti ortak Manhattan + kat alt sınırından (`|Δx| + |Δy| + 10 * |Δkat| >= Öklid + 10 * |Δkat|`) büyüktür veya eşittir. Kodda `kenar_ekle(..., asgari_maliyet_kontrolu=True)` ve `dugum_ekle(..., uzerine_yaz=True)` bu alt sınırı hem güncel maliyette hem `varsayilan_maliyet` üzerinde denetler; `0.001` tolerans nedeniyle kabul edilen kesirli maliyetleri de alt sınıra yükselterek saklar (`maliyet < alt_sinir` değerinin grafta kalmasını engeller). `koridor_yogunlugu_guncelle()` `asgari_maliyet` altına düşürmez ve `asansor_gecikmesi_uygula()` negatif gecikmeyi reddeder. A* optimumluk garantisi doğrulanan bu haritalar ile korunan alt sınır kuralları üzerinde ve Modül 2'de `kat_carpani <= 10` kullanıldığında geçerlidir.
- **Test haritaları (`test_haritalarini_getir`):**
  - `varsayilan`: Normal işleyiş (30 düğüm, 39 bağlantı; graf bağlı).
  - `alternatif_guzergah`: `ACIL_ASANSOR` tam arıza nedeniyle servis dışı bırakılır (dikey şaft geçişleri kapatılır, 37 bağlantı kalır) ve `ZEMIN_ANA_HOL -> GENEL_ASANSOR_K0` yoğunlaştırılır (+40). Böylece BFS dahil hiçbir algoritma bozuk asansörü kullanamaz; alternatif rotalar kıyaslanır.
  - `baglantisiz_karantina`: A ve B Blok arasındaki 6 geçit kapatılır (`kenar_kaldir`, 33 bağlantı). A Blok içi erişilebilir kalırken B Blok'taki 9 düğüm izole olur ve algoritmaların yol bulunamayan durumu çökmeden yönetmesi test edilir.

##### 5 Bileşenli Durum Uzayı Problem Formülasyonu

| Problem Bileşeni | Hastane Yerleşkesi Tanımı |
| :--- | :--- |
| Başlangıç Durumu (Initial State) | Hastanın acil servise giriş veya bekleme noktasıdır (ör. `ACIL_GIRIS`, `TRIYAJ_MASASI`, `KIRMIZI_ALAN`). |
| Eylemler (Actions) | Bulunulan düğümden komşu düğümlere yapılan geçerli koridor, köprü ve asansör geçişleridir (`komsulari_getir(dugum_id, sadece_sedye_uygun=True, steril_izin=True)`). Yaya personel modunda `sadece_sedye_uygun=False` ile 2 personel merdiveni açılır; `steril_izin=False` ile `steril_koridor` geçişleri filtrelenir. |
| Geçiş Modeli (Transition Model) | Seçilen kenar üzerinden komşu düğüme geçişle yeni duruma ulaşılır; tüm bağlantılar çift yönlü tanımlandığı için geri dönüş mümkündür. |
| Hedef Testi (Goal Test) | Mevcut düğümün Modül 3 (`KaynakKarari.atanan_birim`) tarafından atanan hedef birime (ör. `KARDIYOLOJI_YBU`, `AMELIYATHANE_1`, `NOROLOJI_INME`) eşit olup olmadığının kontrolüdür. |
| Yol Maliyeti (Path Cost) | Geçilen kenarların `maliyet(u, v) = fiziksel_mesafe(u, v) + ek_maliyet(u, v)` toplamıdır (`g(n)`). Doğrulanmış haritalar ve `asgari_maliyet_kontrolu=True` koruması altında tüm kenar ağırlıkları pozitif olup Öklid/Manhattan ve kat alt sınırından (`|kat1 - kat2| * 10`) küçük olmadığı için UCS ve A* en düşük maliyetli rotayı garanti eder. |

Kat planı şemaları ile 30 düğüm ve 39 bağlantının tam listesi [docs/modul1_peas_ve_graf_tasarimi.md](modul1_peas_ve_graf_tasarimi.md) dosyasında ayrıntılı olarak yer almaktadır.

#### 1.5. `modules/modul1_ajan.py` Kod Yapısı ve Fonksiyonların Görevleri

Kod tarafında her parça birbirinden bağımsız ve kolay okunacak şekilde ayrılmıştır:

- **Import ve yol koruması:** Kuyruk işlemlerini hızlandırmak için `deque`, koordinat ve maliyetlerde sonlu sayı (`math.isfinite`) doğrulaması için `math` eklenmiştir. Dosya proje kökünden değil de doğrudan `modules/modul1_ajan.py` olarak çalıştırıldığında `models.Dugum` importunun düşmemesi için `try / except ImportError` içinde proje kök klasörü `sys.path` başına eklenmiştir.
- **PEAS ve ortam verisi (`sistem_genel_peas_getir`, `ajan_peas_tablosunu_getir`, `ortam_karakterizasyonunu_getir`, `peas_ozetini_yazdir`):** İlk üç fonksiyon tabloları ve gerekçeleri Python sözlük/liste yapısında döndürür; `peas_ozetini_yazdir()` ise bunları döngüyle terminalde gösterir.
- **`HastaneGrafi` temel yapısı (`__init__`, `id_duzenle`, `_dugum_kopyala`, `_kenar_asgari_maliyeti`, `_alt_sinirla_dogrula`, `dugum_ekle`, `kenar_ekle`, `kenar_kaldir`):** `dugumler` içinde `Dugum` nesneleri, `komsuluk` içinde sırayı koruyan `(komsu_id, maliyet)` listeleri, `dugum_detaylari` ve `kenar_detaylari` içinde ise ekstra metadata bilgileri tutulmaktadır. `id_duzenle()` küçük harfli, tireli, birden çok alt çizgili, çoklu boşluklu veya Türkçe karakterli düğüm adlarını tek formata çeker ve takma adları yalnızca hedef düğüm grafta varsa çözer. `dugum_ekle(..., uzerine_yaz=False)` `Dugum` tipini ve boş olmayan `ad` alanını doğrular; boş ID, geçersiz koordinat/kat tipi, izinsiz tekrarlanan ID ile konum değiştiğinde bağlı kenarların güncel veya `varsayilan_maliyet` değerinde A* alt sınırını (`|Δx| + |Δy| + 10 * |Δkat|`) bozan güncellemeleri grafa yazmadan `ValueError` ile engeller; güncellemede yalnızca açıkça verilen metadata alanlarını değiştirir (`aciklama=""` ile temizlemeyi destekler). `kenar_ekle()` sıfır/negatif maliyeti reddeder ve `asgari_maliyet_kontrolu=True` iken aynı alt sınır kuralını uygular; `0.001` tolerans içinde kalan kesirli değerleri alt sınıra yükselterek saklar. `kenar_kaldir()` karantina veya kapalı geçit senaryolarında kenarı listeden ve detaylardan temizler.
- **Sorgu ve filtre metotları (`dugum_getir`, `komsulari_getir`, `maliyet_getir`, `tum_dugumleri_getir`, `dugum_idlerini_getir`, `kata_gore_dugumler`, `dugum_detayi_getir`, `kenar_detayi_getir`, `tum_kenarlari_getir`, `kata_gore_kenarlar`, `dikey_kenarlari_getir`):** `dugum_getir()`, `tum_dugumleri_getir()` ve `kata_gore_dugumler()` iç veriyi korumak için `_dugum_kopyala()` ile kopya nesneler döndürür. `komsulari_getir()`, `maliyet_getir()`, `tum_kenarlari_getir()`, `kata_gore_kenarlar()` ve `dikey_kenarlari_getir()` sedye (`sadece_sedye_uygun`) ile steril (`steril_izin`) filtrelerini destekler. `tum_kenarlari_getir()` yalnızca maliyet, `gecis_tipi` ve `sedye_uygun` yönünden birebir simetrik kenarları tek kayıt yapar.
- **Dinamik maliyet ve arıza metotları (`koridor_yogunlugu_guncelle`, `_gecerli_asansor_saftlari`, `asansor_arizasi_uygula`, `asansor_gecikmesi_uygula`, `maliyetleri_sifirla`):** `koridor_yogunlugu_guncelle()` ve `asansor_gecikmesi_uygula()` negatif değerleri reddeder, `varsayilan_maliyet` üzerine ekleme yapar ve `asgari_maliyet` altına inmesine izin vermez. `_gecerli_asansor_saftlari()` yalnızca farklı katlar arasındaki tanımlı şaft adlarını kabul eder; boş veya geçersiz asansör adında graf değiştirilmeden `0` döndürülür. Tam arıza durumunda `asansor_arizasi_uygula()` ilgili şaftın dikey geçişlerini (`kat_kaynak != kat_hedef`) tamamen kapatır ve etkilenen yönlü kenar sayısını döner; `maliyetleri_sifirla()` açık kenarların maliyetini başa döndürür.
- **Erişim ve sezgisel doğrulama (`ulasilabilir_mi`, `ulasilamayan_dugumleri_getir`, `graf_bagli_mi`, `sezgisel_uygunluk_kontrolu`):** `deque` kullanan BFS ile iki düğüm arası yol olup olmadığını ve izole kalan düğümleri bulur. `graf_bagli_mi(baslangic_id=None, ..., guclu_baglilik=True)` geçersiz bir başlangıç ID verilmişse `False` döner, `None` ise ileri ve ters BFS ile güçlü bağlılığı denetler. `sezgisel_uygunluk_kontrolu(kat_carpani=10)` geçersiz/negatif `kat_carpani` için `ValueError` verir; `kenar_ekle` ve koordinat güncellemesiyle aynı ortak alt sınır kuralını kullanarak hem güncel maliyeti hem `varsayilan_maliyet` değerini doğrudan denetler.
- **Özet ve harita kurucular (`graf_ozeti_getir`, `kat_planini_yazdir`, `varsayilan_graf_olustur`, `alternatif_guzergah_grafi_olustur`, `baglantisiz_karantina_grafi_olustur`, `test_haritalarini_getir`, `ornek_kullanim_goster`):** `graf_ozeti_getir()` `tum_kenarlari_getir()` üzerinden düğüm, kenar ve bağlılık özetini çıkarır; personel merdiveni sayımını `gecis_tipi == "personel_merdiveni"` filtresiyle yapar. Harita kurucular normal, `ACIL_ASANSOR` kapalı/yoğun ve B Blok karantinalı 3 test haritasını oluşturur; `ornek_kullanim_goster()` geçersiz düğüm durumunda `None` kontrolüyle güvenli çalışır.

---

## Bölüm 3: Modül 2 - Teknik Rapor (Bilgisiz Arama Algoritmaları)

Ders: ISE 315 - Yapay Zekaya Giriş  
Konu: Akıllı Hastane ve Otonom Acil Müdahale Sistemi (Modül 2: Bilgisiz Arama Algoritmaları - BFS, DFS, UCS)  
Hazırlayan: Hüseyin Sahillioğulları (3. Üye - Bilgisiz Arama Algoritmaları Sorumlusu)  
Öğrenci No: B241200063  
Kod: [modules/modul2_bilgisiz.py](../modules/modul2_bilgisiz.py)  
Ortak Modül Entegrasyonu: [modules/modul1_ajan.py](../modules/modul1_ajan.py), [modules/modul2_bilgili.py](../modules/modul2_bilgili.py), [ortak.py](../ortak.py), [gui/app.py](../gui/app.py)

### 1. Teknik Rapor - Modül 2 (Bilgisiz Arama)

#### 1.1. Modülün Amacı ve Sistem Akışındaki Yeri

Acil servise başvuran bir hasta için ön tanı, bulanık aciliyet puanı ve kaynak tahsis kararı (`KaynakKarari.atanan_birim`) belirlendikten sonra, hastanın bulunduğu konumdan (`hasta.bulundugu_konum`) atanan hedef klinik birime giden rotanın hesaplanması `SistemOrtak.vaka_analiz_et(hasta)` akışı içinde Modül 2 tarafından yürütülür.

Modül 2 iki tamamlayıcı alt görevden oluşur:

1. **Bilgisiz Arama Algoritmaları (`modules/modul2_bilgisiz.py` - 3. Üye):** Modül 1'de kurulan 2 bloklu, 3 katlı ve 30 düğümlü hastane yerleşkesi grafı $G = (V, E)$ üzerinde herhangi bir sezgisel ($h(n)$) kullanmadan **Genişlik Öncelikli Arama (BFS)**, **Derinlik Öncelikli Arama (DFS)** ve **Eşit Maliyetli Arama (UCS)** algoritmalarını `OPEN` ve `CLOSED` listeleriyle sıfırdan işletir.
2. **Bilgili (Sezgisel) Arama Algoritmaları (`modules/modul2_bilgili.py` - 4. Üye):** Aynı hastane grafı üzerinde Manhattan ve Kuş Uçuşu (SLD) sezgisel fonksiyonlarını kullanarak Greedy Best-First ve $A^*$ aramasını yürütür. Bu modül, öncelik kuyruğu veri yapısı olarak `modules/modul2_bilgisiz.py` içinde sıfırdan geliştirilen `OncelikKuyrugu` sınıfını doğrudan kullanmaktadır.

```text
  [Modul 1: HastaneGrafi G=(V,E)]     [Modul 3: KaynakKarari.atanan_birim]
                 |                                      |
                 +------------------+-------------------+
                                    |
                                    v
  +-------------------------------------------------------------------+
  | MODUL 2 - BILGISIZ ARAMA MOTORU (modul2_bilgisiz.py)              |
  |  1. _dugumleri_hazirla()  -> id_duzenle() + gecerlilik kontrolu   |
  |  2. Sifirdan Veri Yapilari -> Kuyruk, Yigin, OncelikKuyrugu       |
  |  3. bfs_ara / dfs_ara / ucs_ara -> OPEN & CLOSED ile rota hesabi  |
  +-------------------------------------------------------------------+
                 |                                      |
                 v                                      v
  [models.AramaSonucu Listesi]          [Modul 2 Bilgili & GUI (app.py)]
   - rota, toplam_maliyet g(n)           - OncelikKuyrugu ortak kullanimi
   - genisletilen_dugum_sayisi           - 5 algoritmanin tablo/harita
   - islem_suresi_ms                       karsilastirmasi
```

#### 1.2. Sıfırdan Geliştirilen Temel Veri Yapıları

Proje isterleri gereği algoritmaların çekirdek veri yapıları hazır kütüphaneler (`collections.deque`, `heapq` vb.) kullanılmadan tamamen standart Python ile sıfırdan implemente edilmiştir. Üç algoritmanın `OPEN` (sınır/frontier) listesi için ayrı veri yapısı sınıfları tanımlanmıştır:

* **`Kuyruk` (FIFO - İlk Giren İlk Çıkar):** BFS algoritmasının katman katman ilerlemesi için kullanılmıştır. `list.pop(0)` işlemi her çıkarmada tüm elemanları kaydırdığı için $O(n)$ maliyet oluşturur; bunun yerine baştan okuma göstergesi (`_bas`) tutularak `ekle()` ve `cikar()` işlemleri amortize $O(1)$ karmaşıklığında çalıştırılır. Kullanılmış önek 64 elemanı ve listenin yarısını aştığında dilimleme ile bellek temizlenir.
* **`Yigin` (LIFO - Son Giren İlk Çıkar):** DFS algoritmasının özyineleme derinliği sınırına takılmadan iteratif biçimde çalışması için kullanılmıştır. `ekle()` ve `cikar()` işlemleri listenin sonundan $O(1)$ sürede yapılır.
* **`OncelikKuyrugu` (İkili Min-Heap):** UCS algoritmasında `OPEN` içinden en düşük toplam maliyetli $g(n)$ düğümü seçmek için sıfırdan ikili min-heap kurulmuştur. Düz listede minimum arama $O(V)$ iken, `_yukari_tasi()` (sift-up) ve `_asagi_tasi()` (sift-down) metotları sayesinde `ekle()` ve `cikar()` işlemleri $O(\log V)$ karmaşıklığında çalışır. Elemanlar `(g_maliyet, sira_no, dugum_id)` demeti olarak saklanır; `sira_no` eşit maliyetli düğümler arasında eklenme sırasını koruyarak deterministik davranış sağlar.

#### 1.3. Bilgisiz Arama Algoritmaları ve OPEN / CLOSED Mekanizması

Her üç algoritma da `OPEN` (keşfedilmiş ancak henüz genişletilmemiş düğümler) ve `CLOSED` (genişletilmiş düğümler) listelerini açıkça tutar. Döngüye girmeyi engellemek için hızlı $O(1)$ üyelik kontrolü `closed_kumesi` üzerinden yapılırken, genişletilen düğümlerin sırası `closed_listesi` içinde saklanır ve `genisletilen_dugum_sayisi = len(closed_listesi)` olarak raporlanır.

1. **Genişlik Öncelikli Arama (`bfs_ara`):**
   * `OPEN` olarak `Kuyruk` (FIFO) kullanır. Komşu düğüm hem `CLOSED` hem `OPEN` dışında ise ebeveyni kaydedilip kuyruğa eklenir.
   * Kenar ağırlıklarını dikkate almaz; dolayısıyla her zaman **en az düğüm/adım sayısına** sahip rotayı bulur. Bulunan rotanın gerçek toplam geçiş maliyeti $g(n)$, `_rota_maliyeti_hesapla()` ile kenar ağırlıkları toplanarak raporlanır.
2. **Derinlik Öncelikli Arama (`dfs_ara`):**
   * `OPEN` olarak `Yigin` (LIFO) kullanır. Yığına `(dugum_id, ebeveyn_id)` ikilileri atılır ve bir düğümün ebeveyni, düğüm yığından çıkarılıp `CLOSED`'a alındığı anda kaydedilir. Böylece aynı düğüm farklı kollardan tekrar yığına girse bile rota bütünlüğü bozulmaz.
   * Yığın son giren ilk çıkar yapısında olduğu için, komşular `reversed(komsular)` ile tersten eklenerek standart soldan sağa derinlik öncelikli ziyaret sırası korunur. En az adımı veya en düşük maliyeti garanti etmez.
3. **Eşit Maliyetli Arama (`ucs_ara`):**
   * `OPEN` olarak `OncelikKuyrugu` (min-heap) kullanır ve her adımda başlangıçtan itibaren birikimli yol maliyeti $g(n)$ en küçük olan düğümü genişletir.
   * **Optimalite Şartı:** Hedef testi düğüm `OPEN`'a eklenirken değil, **`OPEN`'dan çıkarıldığı anda** yapılır. Hastane grafındaki tüm kenar maliyetleri pozitif ($c(u, v) > 0$) olduğundan, hedef düğüm min-heap'ten çıktığında daha ucuz başka bir yol kalmadığı matematiksel olarak garantilenir.
   * Bir komşuya daha düşük bir $g(n)$ maliyetiyle ulaşılırsa `en_iyi_maliyet` ve `ebeveyn` güncellenerek yeni kayıt öncelik kuyruğuna eklenir; eski ve daha pahalı kayıt yığından çıkarsa `closed_kumesi` kontrolüyle atlanır.

##### Tablo 2.1 - Bilgisiz Arama Algoritmalarının Teorik Karşılaştırması

| Özellik | BFS (`bfs_ara`) | DFS (`dfs_ara`) | UCS (`ucs_ara`) |
| :--- | :---: | :---: | :---: |
| **`OPEN` Veri Yapısı** | `Kuyruk` (FIFO) | `Yigin` (LIFO) | `OncelikKuyrugu` (Min-Heap) |
| **Seçim Ölçütü** | En sığ derinlik (adım sayısı) | En derin dal | En küçük birikimli maliyet $g(n)$ |
| **Tamlık (Completeness)** | Evet (sonlu grafta) | Evet (`CLOSED` ile sonlu grafta) | Evet ($c(u, v) > 0$ için) |
| **Optimalite** | Yalnızca birim maliyetli grafta (en az adım) | Hayır | **Evet** (en düşük toplam maliyet) |
| **Zaman Karmaşıklığı** | $O(V + E)$ | $O(V + E)$ | $O((V + E) \log V)$ |
| **Bellek Karmaşıklığı** | $O(V)$ | $O(V + E)$ | $O(V + E)$ |

#### 1.4. Deneysel Test Senaryoları ve Karşılaştırmalı Bulgular

Algoritmalar, Modül 1'de (`test_haritalarini_getir()`) tanımlanan üç senaryo haritası üzerinde, varsayılan sedye kısıtıyla (`sadece_sedye_uygun=True`, `steril_izin=True`) test edilmiştir. Ayrıca varsayılan 30 düğümlü grafın tamamındaki $30 \times 30 = 900$ düğüm çiftinde doğrulama çalıştırılmış; tüm çiftlerde BFS'nin en küçük adım sayısını, UCS'nin ise Modül 2 Bilgili Arama'daki $A^*$ algoritmasıyla birebir aynı optimal maliyeti bulduğu teyit edilmiştir.

##### Tablo 2.2 - Üç Test Haritasında BFS, DFS ve UCS Karşılaştırma Sonuçları

| Test Haritası | Rota (`Başlangıç -> Hedef`) | Algoritma | Toplam Maliyet $g(n)$ | Adım Sayısı | Genişletilen Düğüm | İşlem Süresi (ms) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Varsayılan** | `acil_giris -> KARDIYOLOJI_YBU` | **BFS** | 167 | **5** | 24 | 0.1354 |
| **Varsayılan** | `acil_giris -> KARDIYOLOJI_YBU` | **DFS** | 363 | 16 | 23 | 0.1817 |
| **Varsayılan** | `acil_giris -> KARDIYOLOJI_YBU` | **UCS** | **111** | 6 | 20 | 0.0943 |
| **Varsayılan** | `acil_giris -> AMELIYATHANE_1` | **BFS** | 153 | **5** | 27 | 0.1375 |
| **Varsayılan** | `acil_giris -> AMELIYATHANE_1` | **DFS** | 354 | 16 | 26 | 0.1792 |
| **Varsayılan** | `acil_giris -> AMELIYATHANE_1` | **UCS** | **134** | 6 | 28 | 0.1082 |
| **Varsayılan** | `acil_giris -> DAHILIYE_SERVISI` | **BFS** | 184 | **6** | 30 | 0.1273 |
| **Varsayılan** | `acil_giris -> DAHILIYE_SERVISI` | **DFS** | **132** | 7 | 29 | 0.1278 |
| **Varsayılan** | `acil_giris -> DAHILIYE_SERVISI` | **UCS** | **132** | 7 | 26 | 0.0974 |
| **Alternatif Güzergah** | `acil_giris -> KARDIYOLOJI_YBU` | **BFS** | 207 | **5** | 23 | 0.1019 |
| **Alternatif Güzergah** | `acil_giris -> KARDIYOLOJI_YBU` | **DFS** | 331 | 12 | 24 | 0.1396 |
| **Alternatif Güzergah** | `acil_giris -> KARDIYOLOJI_YBU` | **UCS** | **181** | 7 | 25 | 0.0916 |
| **Alternatif Güzergah** | `acil_giris -> NOROLOJI_INME` | **BFS** | 233 | **6** | 29 | 0.1238 |
| **Alternatif Güzergah** | `acil_giris -> NOROLOJI_INME` | **DFS** | 227 | 8 | 14 | 0.0899 |
| **Alternatif Güzergah** | `acil_giris -> NOROLOJI_INME` | **UCS** | **195** | 7 | 29 | 0.1011 |
| **Karantina (B Blok İzole)** | `acil_giris -> KARDIYOLOJI_YBU` | **BFS / DFS / UCS** | 167 / 191 / **111** | 5 / 10 / 6 | 17 / 16 / 16 | 0.1520 / 0.1725 / 0.1000 |
| **Karantina (B Blok İzole)** | `acil_giris -> AMELIYATHANE_1` | **BFS / DFS / UCS** | `inf` (Yol yok) | 0 | 21 / 21 / 21 | 0.0828 / 0.0774 / 0.0816 |
| **Karantina (B Blok İzole)** | `acil_giris -> ECZANE_ROBOT_USSU` | **BFS / DFS / UCS** | `inf` (Yol yok) | 0 | 21 / 21 / 21 | 0.0693 / 0.0646 / 0.0736 |

* **Adım Sayısı ile Maliyet Arasındaki Fark (Varsayılan Harita):** `ACIL_GIRIS -> KARDIYOLOJI_YBU` rotasında BFS yalnızca adım sayısına baktığı için 5 adımlı ama kalabalık `ZEMIN_ANA_HOL -> GENEL_ASANSOR` hattını seçmiş (maliyet 167), UCS ise 6 adım olmasına rağmen hızlı Kırmızı Kod sedye asansörünü (`ACIL_ASANSOR`) tercih ederek toplam maliyeti 111'e indirmiştir (%33.5 maliyet tasarrufu). DFS ise ilk komşu kolundan 2. kata kadar derinleşip dolaştığı için 16 adım ve 363 maliyet üretmiştir.
* **Kriz ve Arıza Uyumu (Alternatif Güzergah):** `ACIL_ASANSOR` devre dışı bırakılıp `ZEMIN_ANA_HOL -> GENEL_ASANSOR_K0` hattına +40 yoğunluk eklendiğinde BFS yine kalabalık 5 adımlı yolda kalmış (maliyet 207); UCS ise B Blok servis asansörü (`B_ASANSOR`) ve 1. kat geçiş köprüsü (`GECIS_KOPRUSU_K1`) üzerinden yeni optimal rotayı bulmuştur (maliyet 181).
* **Ulaşılamaz Durum ve Kısıt Filtreleri:** B Blok karantina haritasında izole kalan `AMELIYATHANE_1` ve `ECZANE_ROBOT_USSU` hedeflerinde üç algoritma da A Blok'taki 21 erişilebilir düğümü tarayıp çökmeden `rota = []` ve `toplam_maliyet = float("inf")` döndürmüştür (`gui/app.py` bunu tabloda `"Ulaşılamaz"` olarak gösterir). Ayrıca `sadece_sedye_uygun=False` ile yaya personel merdivenleri açıldığında `ACIL_GIRIS -> KARDIYOLOJI_YBU` için UCS maliyeti 111'den 85'e (4 adım), BFS maliyeti 167'den 121'e (3 adım) inmiş; `steril_izin=False` verildiğinde steril koridor arkasındaki `AMELIYATHANE_1` güvenli biçimde ulaşılamaz (`inf`, 25 düğüm) olarak raporlanmıştır.

#### 1.5. `modules/modul2_bilgisiz.py` Kod Yapısı ve Fonksiyonların Görevleri

Kod dosyası ana mimari dosyalarına (`models.py`, `ortak.py`, `main.py`, `test_senaryolari.py`) dokunmadan, hem kök dizinden import edildiğinde hem de doğrudan çalıştırıldığında sorunsuz işleyecek şekilde yapılandırılmıştır:

* **Import ve yol koruması (`try / except ImportError`):** Süre ölçümü için yalnızca standart `time.perf_counter()` kullanılır. Dosya doğrudan `python modules/modul2_bilgisiz.py` şeklinde çalıştırıldığında üst klasördeki `models.AramaSonucu` sınıfını bulabilmek için proje kök dizini `sys.path` listesine eklenir.
* **Sıfırdan veri yapıları (`Kuyruk`, `Yigin`, `OncelikKuyrugu`):** BFS, DFS ve UCS algoritmalarının `OPEN` listelerini harici kütüphane olmadan yönetir. `OncelikKuyrugu` aynı zamanda Modül 2'nin 4. üyesi tarafından Greedy ve $A^*$ aramalarında da ortak kullanılmaktadır.
* **Yardımcı fonksiyonlar (`_dugumleri_hazirla`, `_rota_olustur`, `_rota_maliyeti_hesapla`, `_sonuc_uret`):** `_dugumleri_hazirla()` `graf=None` korumasını yapar, `graf.id_duzenle()` ile küçük/büyük harf ve takma adları (`acil_giris`, `poliklinik`, `ybu` vb.) standart düğüm kimliğine çevirir ve düğümlerin varlığını denetler. `_rota_olustur()` ebeveyn sözlüğünden geriye giderek rotayı üretir; `_rota_maliyeti_hesapla()` bulunan rotanın gerçek $g(n)$ maliyetini toplar; `_sonuc_uret()` milisaniye cinsinden süreyi hesaplayıp standart `AramaSonucu` nesnesi döndürür.
* **Arama fonksiyonları (`bfs_ara`, `dfs_ara`, `ucs_ara`):** `ortak.py` ve `gui/app.py` ile birebir uyumlu `(graf, baslangic_id, hedef_id, sadece_sedye_uygun=True, steril_izin=True)` imzasına sahiptir. Her üç fonksiyon da `graf.komsulari_getir()` üzerinden sedye ve steril geçiş kurallarına uyar, `OPEN`/`CLOSED` listelerini tutar ve geçersiz düğüm veya yol bulunamama durumlarında `rota=[]`, `toplam_maliyet=float("inf")` ile güvenli `AramaSonucu` döner.
* **Karşılaştırma ve test bloğu (`bilgisiz_arama_karsilastir`, `if __name__ == "__main__"`):** Aynı rota üzerinde üç algoritmayı ardışık çalıştırıp sonuç listesi üretir; dosya tek başına çalıştırıldığında Metehan'ın üç test haritasında karşılaştırmalı konsol raporu basar (import edildiğinde çıktı üretmez).

---

## Bölüm 4: Modül 2 - Teknik Rapor (Bilgili Arama Algoritmaları)

Ders: ISE 315 - Yapay Zekaya Giriş  
Konu: Akıllı Hastane ve Otonom Acil Müdahale Sistemi (Modül 2: Bilgili Arama - Greedy ve A*)  
Hazırlayan: Ahmed Al-shakaa (4. Üye - Bilgili Arama Algoritmaları Sorumlusu)  
Öğrenci No: B221200566 
Kod: [modules/modul2_bilgili.py](../modules/modul2_bilgili.py)  
Ortak Modül Entegrasyonu: [modules/modul1_ajan.py](../modules/modul1_ajan.py), [modules/modul2_bilgisiz.py](../modules/modul2_bilgisiz.py), [ortak.py](../ortak.py), [gui/app.py](../gui/app.py)

### 1. Teknik Rapor - Modül 2 (Bilgili Arama)

#### 1.1. Modülün Amacı ve Sistem Akışındaki Yeri

Hasta için ön tanı, aciliyet puanı ve atanacak birim (`KaynakKarari.atanan_birim`) belirlendikten sonra, hastanın bulunduğu yerden bu birime giden rota `SistemOrtak.vaka_analiz_et(hasta)` içinde Modül 2 tarafından hesaplanır.

BFS, DFS ve UCS hedefin nerede olduğunu bilmeden arama yapar. Bu modüldeki algoritmalar ise her düğüm için hedefe olan tahmini uzaklığı veren bir sezgisel fonksiyon $h(n)$ kullanır ve aramayı hedefe doğru yönlendirir.

Modülde yazılanlar:

1. **İki sezgisel fonksiyon:** Manhattan mesafesi ve Kuş Uçuşu (SLD) mesafesi.
2. **İki arama algoritması:** Greedy Best-First Search (`greedy_ara`) ve $A^*$ (`a_star_ara`). İkisi de `OPEN` ve `CLOSED` listeleriyle çalışır. `OPEN` listesi için Hüseyin'in `modules/modul2_bilgisiz.py` içinde sıfırdan yazdığı `OncelikKuyrugu` (min-heap) kullanılmıştır.

```text
  [Modul 1: HastaneGrafi G=(V,E)]     [Modul 3: KaynakKarari.atanan_birim]
     (x, y, kat) koordinatlari                      |
                 |                                  |
                 +-----------------+----------------+
                                   |
                                   v
  +-------------------------------------------------------------------+
  | MODUL 2 - BILGILI ARAMA (modul2_bilgili.py)                       |
  |  1. sezgisel_hesapla()  -> Manhattan / Kus Ucusu + kat maliyeti   |
  |  2. greedy_ara()        -> f(n) = h(n)                            |
  |  3. a_star_ara()        -> f(n) = g(n) + h(n)                     |
  |     OPEN: OncelikKuyrugu      CLOSED: kume + liste                |
  +-------------------------------------------------------------------+
                                   |
                                   v
  [models.AramaSonucu]  ->  ortak.py ve gui/app.py
   - rota, toplam_maliyet g(n)      (GUI haritasinda A* rotasi cizilir)
   - genisletilen_dugum_sayisi
   - islem_suresi_ms
```

#### 1.2. Sezgisel Fonksiyonlar $h(n)$

Modül 1'de her düğümün `(x, y, kat)` koordinatı vardır. Sezgisel değer, düğüm ile hedef arasındaki yatay mesafeye kat farkının eklenmesiyle hesaplanır:

* **Manhattan:** $h_{M}(n) = |x_n - x_h| + |y_n - y_h| + |kat_n - kat_h| \cdot 10$
* **Kuş Uçuşu (SLD):** $h_{SLD}(n) = \sqrt{(x_n - x_h)^2 + (y_n - y_h)^2} + |kat_n - kat_h| \cdot 10$

Hastane koridorları genelde dik açılı olduğu için Manhattan gerçek yürüme mesafesine daha yakındır. Kuş uçuşu mesafesi ise her zaman Manhattan'dan küçük veya ona eşittir.

**Kat çarpanı (`KAT_CARPANI = 10`):** Farklı katlardaki iki düğüm arasında asansör maliyeti olduğu için kat farkı başına bir değer eklenmiştir. Hastanedeki asansörlerin kat başı maliyetleri 10 (`ACIL_ASANSOR`), 14 (`B_ASANSOR`) ve 26 (`GENEL_ASANSOR`)'dır. En ucuz asansörün değeri olan 10 seçilmiştir. Daha büyük bir değer seçilseydi sezgisel, hızlı acil asansörünü kullanan yolları olduğundan pahalı tahmin eder ve $A^*$ en iyi yolu kaçırabilirdi.

**Kabul edilebilirlik (admissibility):** $A^*$'ın en ucuz yolu bulması için sezgisel değerin gerçek maliyeti hiçbir zaman geçmemesi gerekir ($h(n) \le h^*(n)$). Modül 1'de her koridorun maliyeti, iki ucu arasındaki Manhattan mesafesi ile kat maliyetinin toplamından küçük olmayacak şekilde ayarlanmıştır ve bu `HastaneGrafi.sezgisel_uygunluk_kontrolu()` ile kontrol edilir (üç test haritasında da `True`). Her koridorun maliyeti iki ucu arasındaki mesafeden büyük olduğu için, hedefe giden herhangi bir yolun toplam maliyeti de düğüm ile hedef arasındaki düz mesafeden küçük olamaz. Bu yüzden iki sezgisel de kabul edilebilirdir.

##### Tablo 2.3 - Örnek Sezgisel Değerler ve Gerçek Maliyet (Varsayılan Harita)

| Başlangıç -> Hedef | $h_{M}$ (Manhattan) | $h_{SLD}$ (Kuş Uçuşu) | Gerçek En Düşük Maliyet |
| :--- | :---: | :---: | :---: |
| `ACIL_GIRIS -> AMELIYATHANE_1` | 67 | 56.57 | 134 |
| `ACIL_GIRIS -> KARDIYOLOJI_YBU` | 37 | 32.56 | 111 |

İki sezgisel de gerçek maliyetin altında kalmaktadır. Manhattan gerçek maliyete daha yakın olduğu için aramayı daha iyi yönlendirir (bkz. 1.4).

#### 1.3. Greedy ve A* Algoritmaları, OPEN / CLOSED Listeleri

İki algoritmada da `OPEN` listesi `OncelikKuyrugu` ile tutulur, böylece en küçük değerli düğüm hızlıca çıkarılır. `CLOSED` için `closed_kumesi` (hızlı kontrol için set) ve `closed_sirasi` (genişletilen düğümlerin sırası) kullanılır. `OPEN`'dan çıkan düğüm önce `CLOSED`'a eklenir, sonra hedef olup olmadığına bakılır. Genişletilen düğüm sayısı `len(closed_sirasi)` olarak hesaplanır. Bu sayım BFS, DFS ve UCS ile aynı şekilde yapıldığı için karşılaştırma adil olur.

1. **Greedy Best-First Search (`greedy_ara`):**
   * Öncelik değeri sadece $f(n) = h(n)$'dir. `OPEN`'a `(h, sira_no, dugum_id)` eklenir.
   * Bir komşu zaten `OPEN` veya `CLOSED` içindeyse tekrar eklenmez (`open_kumesi` ile kontrol edilir).
   * Şimdiye kadar ödenen maliyet $g(n)$ seçimde kullanılmaz, sadece bulunan rotanın maliyetini yazdırmak için tutulur. Bu yüzden hızlıdır ama en ucuz yolu garanti etmez.
2. **A* Algoritması (`a_star_ara`):**
   * Öncelik değeri $f(n) = g(n) + h(n)$'dir. `OPEN`'a `(f, h, sira_no, dugum_id)` eklenir. $f$ değerleri eşitse $h$'si küçük olan, yani hedefe daha yakın olan önce seçilir.
   * Bir komşuya daha ucuz bir yoldan ulaşılırsa `g_degeri` ve `ebeveyn` güncellenir ve düğüm yeni değeriyle `OPEN`'a tekrar eklenir. Kuyrukta kalan eski kopya çıktığında `CLOSED` kontrolüyle atlanır.
   * Hedef kontrolü düğüm `OPEN`'dan çıkarken yapılır. Sezgisel kabul edilebilir olduğu için hedef kuyruktan çıktığında daha ucuz bir yol kalmamıştır, yani bulunan yol en ucuz yoldur. `CLOSED`'daki bir düğüm tekrar açılmaz; kullandığımız iki sezgisel de tutarlı (consistent) olduğu için bu güvenlidir.
3. **Ortak kısımlar:** `sira_no` sayacı, eşit değerli düğümlerin eklenme sırasına göre çıkmasını sağlar, böylece her çalıştırmada aynı sonuç alınır. Rota, hedeften başlayıp `ebeveyn` sözlüğü geriye takip edilerek `_rotayi_olustur()` ile bulunur.

##### Tablo 2.4 - Greedy ve A* Teorik Karşılaştırması

| Özellik | Greedy (`greedy_ara`) | A* (`a_star_ara`) |
| :--- | :---: | :---: |
| **`OPEN` Veri Yapısı** | `OncelikKuyrugu` (Min-Heap) | `OncelikKuyrugu` (Min-Heap) |
| **Seçim Ölçütü** | En küçük $h(n)$ | En küçük $f(n) = g(n) + h(n)$ |
| **Tamlık (Completeness)** | Evet (sonlu grafta, `CLOSED` ile) | Evet ($c(u, v) > 0$ için) |
| **Optimalite** | Hayır | **Evet** ($h$ kabul edilebilir) |
| **Zaman Karmaşıklığı** | $O((V + E) \log V)$ | $O((V + E) \log V)$ |
| **Bellek Karmaşıklığı** | $O(V)$ | $O(V + E)$ |

#### 1.4. Test Senaryoları ve Karşılaştırmalı Sonuçlar

Algoritmalar Modül 1'deki üç test haritasında (`test_haritalarini_getir()`), sedye kısıtıyla (`sadece_sedye_uygun=True`, `steril_izin=True`) ve iki sezgisel fonksiyonla çalıştırılmıştır. Karşılaştırma için aynı rotalardaki UCS sonuçları da tabloya eklenmiştir, çünkü UCS her zaman en ucuz yolu bulur. Süre değerleri her çalıştırmada biraz değişebilir.

##### Tablo 2.5 - Üç Test Haritasında Greedy ve A* Sonuçları

| Test Haritası | Rota | Algoritma | Toplam Maliyet $g(n)$ | Adım | Genişletilen Düğüm | Süre (ms) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Varsayılan** | `acil_giris -> KARDIYOLOJI_YBU` | UCS (referans) | 111 | 6 | 20 | - |
| | | Greedy (Manhattan / SLD) | 111 / 111 | 6 / 6 | 10 / 10 | 0.1277 / 0.1221 |
| | | **A*** (Manhattan / SLD) | **111** / **111** | 6 / 6 | 14 / 14 | 0.1425 / 0.1573 |
| **Varsayılan** | `acil_giris -> AMELIYATHANE_1` | UCS (referans) | 134 | 6 | 28 | - |
| | | Greedy (Manhattan / SLD) | 153 / 153 | 5 / 5 | 8 / 9 | 0.1535 / 0.1006 |
| | | **A*** (Manhattan / SLD) | **134** / **134** | 6 / 6 | 13 / 18 | 0.1860 / 0.2059 |
| **Varsayılan** | `acil_giris -> DAHILIYE_SERVISI` | UCS (referans) | 132 | 7 | 26 | - |
| | | Greedy (Manhattan / SLD) | 205 / 184 | 6 / 6 | 10 / 9 | 0.1163 / 0.0987 |
| | | **A*** (Manhattan / SLD) | **132** / **132** | 7 / 7 | 16 / 17 | 0.1506 / 0.1632 |
| **Alternatif Güzergah** | `acil_giris -> KARDIYOLOJI_YBU` | UCS (referans) | 181 | 7 | 25 | - |
| | | Greedy (Manhattan / SLD) | 207 / 207 | 5 / 5 | 13 / 13 | 0.1468 / 0.1203 |
| | | **A*** (Manhattan / SLD) | **181** / **181** | 7 / 7 | 17 / 19 | 0.1573 / 0.1641 |
| **Alternatif Güzergah** | `acil_giris -> NOROLOJI_INME` | UCS (referans) | 195 | 7 | 29 | - |
| | | Greedy (Manhattan / SLD) | 233 / 233 | 6 / 6 | 17 / 16 | 0.1514 / 0.1729 |
| | | **A*** (Manhattan / SLD) | **195** / **195** | 7 / 7 | 22 / 24 | 0.2216 / 0.2082 |
| **Karantina (B Blok İzole)** | `acil_giris -> KARDIYOLOJI_YBU` | UCS (referans) | 111 | 6 | 16 | - |
| | | Greedy (Manhattan / SLD) | 111 / 111 | 6 / 6 | 10 / 10 | 0.1061 / 0.1070 |
| | | **A*** (Manhattan / SLD) | **111** / **111** | 6 / 6 | 13 / 13 | 0.1242 / 0.1518 |
| **Karantina (B Blok İzole)** | `acil_giris -> AMELIYATHANE_1` | UCS (referans) | `inf` (Yol yok) | 0 | 21 | - |
| | | Greedy (Manhattan / SLD) | `inf` / `inf` | 0 / 0 | 21 / 21 | 0.1556 / 0.1977 |
| | | **A*** (Manhattan / SLD) | `inf` / `inf` | 0 / 0 | 21 / 21 | 0.1507 / 0.1540 |
| **Karantina (B Blok İzole)** | `acil_giris -> ECZANE_ROBOT_USSU` | UCS (referans) | `inf` (Yol yok) | 0 | 21 | - |
| | | Greedy (Manhattan / SLD) | `inf` / `inf` | 0 / 0 | 21 / 21 | 0.1830 / 0.1490 |
| | | **A*** (Manhattan / SLD) | `inf` / `inf` | 0 / 0 | 21 / 21 | 0.1557 / 0.1550 |

* **Greedy'nin kalabalık yola girmesi:** `ACIL_GIRIS -> AMELIYATHANE_1` rotasında Greedy, hedefe daha yakın görünen `ZEMIN_ANA_HOL` düğümünü ($h = 44$, `TRIYAJ_MASASI` için $h = 55$) seçmiş ve kalabalık zemin holünden geçen 153 maliyetli rotayı bulmuştur. $A^*$ ise `ACIL_GIRIS -> ZEMIN_ANA_HOL` koridorunun yüksek maliyetini (68) $g(n)$ içinde hesaba kattığı için triyaj masası ve B Blok servis koridorundan geçen **134** maliyetli en ucuz rotayı bulmuştur. Bu, Modül 1'de grafı tasarlarken planlanan "az adımlı ama kalabalık yol" durumunun Greedy'de de görüldüğünü gösterir.
* **A* ve UCS:** İki algoritma da her rotada aynı en düşük maliyeti bulmuştur, ama $A^*$ sezgisel sayesinde daha az düğüm genişletmiştir. Örneğin `AMELIYATHANE_1` rotasında UCS 28 düğüm genişletirken $A^*$ (Manhattan) 13 düğüm genişletmiştir.
* **Manhattan ve Kuş Uçuşu:** İki sezgisel de kabul edilebilir olduğu için $A^*$ ikisiyle de en ucuz yolu bulmuştur. Ancak Manhattan gerçek maliyete daha yakın olduğu için $A^*$ çoğu rotada daha az düğüm genişletmiştir (`AMELIYATHANE_1` rotasında 13'e karşı 18).
* **Greedy'de sezgiselin etkisi:** `DAHILIYE_SERVISI` rotasında Greedy, Manhattan ile 205, kuş uçuşu ile 184 maliyetli farklı rotalar bulmuştur. Zemin holünden sonra Manhattan B Blok asansörünü ($h = 49$, genel asansör için 50), kuş uçuşu ise genel asansörü ($h = 42.36$, B Blok asansörü için 45.32) daha yakın görmüştür. Greedy sadece $h(n)$'e baktığı için küçük bir fark bile rotayı değiştirmektedir. $A^*$ ise iki sezgiselle de en ucuz yol olan 132'yi bulmuştur.
* **Hız ve maliyet dengesi:** Greedy yol bulunan her rotada en az düğümü genişleten algoritma olmuştur, fakat yol bulunan 6 rotanın 4'ünde en ucuz yoldan daha pahalı bir yol seçmiştir. Acil hasta transferinde rota maliyeti süreye karşılık geldiği için sistemde GUI haritasında gösterilen rota olarak $A^*$ sonucu kullanılmaktadır.
* **Yol olmayan durumlar ve kısıtlar:** Karantina haritasında B Blok hedeflerine yol olmadığı için iki algoritma da A Blok'taki 21 düğümü tarayıp hata vermeden `rota = []` ve `toplam_maliyet = float("inf")` döndürmüştür. `sadece_sedye_uygun=False` ile personel merdivenleri açıldığında `ACIL_GIRIS -> KARDIYOLOJI_YBU` için $A^*$ maliyeti 111'den 85'e (4 adım) düşmüştür. `steril_izin=False` verildiğinde steril koridorlar kapandığı için `AMELIYATHANE_1` ve `KARDIYOLOJI_YBU` ulaşılamaz (`inf`) olmuştur.

#### 1.5. `modules/modul2_bilgili.py` Kod Yapısı ve Fonksiyonlar

Dosya ana mimari dosyalarına dokunmadan yazılmıştır ve hem import edildiğinde hem de doğrudan çalıştırıldığında çalışır:

* **Import kısmı (`try / except ImportError`):** `models.AramaSonucu` ve `modules.modul2_bilgisiz.OncelikKuyrugu` import edilir. Dosya `python modules/modul2_bilgili.py` ile doğrudan çalıştırılırsa proje ana klasörü `sys.path`'e eklenir. Sezgisel hesap için `math`, süre ölçümü için `time.perf_counter()` kullanılır; hazır `heapq` kütüphanesi kullanılmamıştır.
* **Sezgisel fonksiyonlar (`manhattan_mesafesi`, `kus_ucusu_mesafesi`, `sezgisel_hesapla`, `KAT_CARPANI`):** İki düğüm arasındaki tahmini maliyeti hesaplar. `SEZGISEL_FONKSIYONLAR` sözlüğü `"manhattan"` veya `"kus_ucusu"` isminden doğru fonksiyonu seçer; yanlış bir isim verilirse `ValueError` verir.
* **Yardımcı fonksiyonlar (`_rotayi_olustur`, `_sonuc_olustur`):** `_rotayi_olustur()` ebeveyn sözlüğünü hedeften geriye takip ederek rotayı çıkarır. `_sonuc_olustur()` süreyi milisaniye olarak hesaplar ve `AramaSonucu` nesnesini döndürür.
* **Arama fonksiyonları (`greedy_ara`, `a_star_ara`):** `ortak.py` ve `gui/app.py` ile uyumlu `(graf, baslangic, hedef, sezgisel="manhattan", sadece_sedye_uygun=True, steril_izin=True)` parametrelerini alır. `graf.id_duzenle()` ile `acil_giris` gibi yazımları doğru düğüm adına çevirir, `graf.komsulari_getir()` ile sedye ve steril kurallarına uyar, `OPEN`/`CLOSED` listelerini tutar. Geçersiz düğüm veya yol olmaması durumunda `rota=[]` ve `toplam_maliyet=float("inf")` döner.
* **Karşılaştırma ve test kısmı (`bilgili_aramalari_karsilastir`, `sonuclari_yazdir`, `if __name__ == "__main__"`):** Greedy ve $A^*$'ı iki sezgiselle çalıştırıp dört sonuç üretir. Dosya tek başına çalıştırıldığında Modül 1'in üç test haritasında BFS, DFS ve UCS sonuçlarıyla birlikte beş algoritmanın karşılaştırma tablosunu yazdırır.

---

## Bölüm 5: Modül 3 - minimax_teknik_rapor

Ders: ISE 315 - Yapay Zekaya Giriş  
Konu: Akıllı Hastane ve Otonom Acil Müdahale Sistemi (Modül 3: Kritik Kaynak Dağıtımı ve Minimax Algoritması)  
Hazırlayan: Eren Utku Çakar (5. Üye - Rekabetçi Arama & Minimax Sorumlusu)  
Öğrenci No: B241200056  
Kod: [modules/modul3_minimax.py](../modules/modul3_minimax.py)  
Ortak Modül Entegrasyonu: [modules/modul3_alfabeta.py](../modules/modul3_alfabeta.py)

### 1. Teknik Rapor - Modül 3 (Minimax)

#### 1.1. Modülün Amacı ve Sistem Akışındaki Yeri

Acil servise başvuran bir hastanın klinik triyaj değerlendirmesi tamamlandıktan sonra, kısıtlı hastane kapasitesinin (yoğun bakım yatağı, ameliyathane, cerrahi ekip) acil vakalar ile önceden planlanmış operasyonlar arasında paylaştırılması `SistemOrtak.vaka_analiz_et(hasta)` akışı içinde Modül 3 tarafından yürütülür.

Modül 3 iki aşamalı bir iş bölümüyle yapılandırılmıştır:

1. **Oyun Ağacı ve Minimax Çekirdeği (`modules/modul3_minimax.py` - 5. Üye):** Gelen vakanın hedef birimini ve bulanık aciliyet puanını `HastaneDurumu` kaynak sayaçlarıyla birleştirerek iki oyunculu sıfır toplamlı oyun ağacını (`OyunDurumu`) kurar. Budama yapmadan tüm dalları tarayan saf **Minimax** algoritması (`minimax_hesapla`) ile optimum tahsis kararını ve gezilen toplam düğüm sayısını üretir.
2. **Alfa-Beta Budama ve Statik Değerlendirme (`modules/modul3_alfabeta.py` - 6. Üye):** `OyunDurumu` ağacı üzerinde $\alpha-\beta$ budama prosedürünü ve yaprak düğümler için statik değerlendirme fonksiyonunu işleterek gereksiz dalları eler ve elde edilen budama tasarruf oranını (%) `KaynakKarari` nesnesine yansıtır.

    [Modul 4 & 5: CikarimSonucu.hedef_birim + BulanikSonuc.aciliyet_puani]
                                      |
                                      v
    +-------------------------------------------------------------------+
    | MODUL 3 - REKABETCI KARAR AJANI (modul3_minimax.py)               |
    |  1. birim_id_duzenle()  -> Hedef birimi graf ID standardina ceker |
    |  2. OyunDurumu          -> MAX (Acil) vs MIN (Planli) agaci kurar |
    |  3. minimax_hesapla()   -> Derinlik sinirli Minimax aramasi yapar |
    +-------------------------------------------------------------------+
                   |                                      |
                   v                                      v
    [Modul 3 - modul3_alfabeta.py]         [KaynakKarari: atanan_birim]
     - Ayni agacta Alfa-Beta budama         - Bos YBU / Ameliyathane / Ekip dusumu
     - Dugum tasarruf orani (%)             - Modul 2 rota aramasina hedef

#### 1.2. İki Oyunculu Sıfır Toplamlı Oyun Modellemesi

Hastanede kriz anlarında aynı anda sınırlı kaynaklara erişmek isteyen çatışan birimler, bir tarafın kazancının diğer tarafın kaybına eşit olduğu ($U_{\text{MAX}} + U_{\text{MIN}} = 0$) iki oyunculu sıralı (sequential) ve deterministik bir sıfır toplamlı oyun olarak modellenmiştir:

* **MAX Oyuncusu (Acil Vaka Triyaj Masası):** Hayati tehlikesi veya yüksek aciliyet puanı bulunan acil hastaları bekletmeden uygun klinik birime yerleştirmeyi, ana kaynak havuzu doluysa ayrı bir kaynak havuzuna bağlı alternatif birime yönlendirmeyi veya yalnızca kritik cerrahi vakalarda müsait ekip varsa planlı operasyonu erteleyerek klinik fayda skorunu **maksimize** etmeyi hedefler.
* **MIN Oyuncusu (Planlı Operasyon Yönetimi):** Önceden randevusu verilmiş elektif/planlı ameliyatların iptal edilmesini önlemeyi, boş ameliyathane ve yoğun bakım yataklarını planlı operasyonlara tahsis ederek acil birimin kaynak üzerindeki baskısını (MAX skorunu) **minimize** etmeyi hedefler.

##### Tablo 3.1 - 5 Bileşenli Oyun Ağacı Problem Formülasyonu

| Problem Bileşeni | Kaynak Paylaşımı Oyun Uzayı Tanımı |
| :--- | :--- |
| Başlangıç Durumu (Initial State) | Kök düğümdür (`adim = 0`, `sira = "MAX"`). Hastanedeki anlık boş kapasiteyi (`HastaneDurumu`), hastanın kanonik `hedef_birim` talebini ve `0-100` arası `aciliyet_puani` değerini taşır. |
| Oyuncular ve Eylemler (Players & Actions) | Sırası gelen oyuncunun (`MAX` veya `MIN`) mevcut kapasiteye göre yapabileceği geçerli tahsis, ayrı kaynak havuzuna alternatif yönlendirme, kritik vakada planlı erteleme veya bekleme aksiyonlarıdır (`olasi_hamleleri_getir()`). |
| Geçiş Modeli (Transition Model) | Seçilen hamleye göre `HastaneDurumu.kopyala()` üzerinden bağımsız bir durum kopyası oluşturulur, ilgili kaynak sayacı düşülür ve hamle sırası karşı oyuncuya (`"MAX"` $\leftrightarrow$ `"MIN"`) devredilir. |
| Bitiş Testi (Terminal Test) | Arama ağacında maksimum derinlik sınırına (`derinlik <= 0`) ulaşıldığında veya `oyun_bitti_mi()` metodu tüm kritik kaynakların ve bekleyen planlı ameliyatların tükendiğini doğruladığında yaprak düğüme varılır. |
| Fayda Fonksiyonu (Utility / Eval) | Yaprak düğümdeki klinik fayda skorunu hesaplar (`yedek_statik_degerlendir` veya 6. üyenin `statik_degerlendir` fonksiyonu). Acil tahsis ve ileri derinlikte karşılanan ek acil vakalar pozitif; alternatif yönlendirme, kaçırılan ek acil vaka ve planlı operasyon erteleme maliyetleri negatif ağırlıkla puanlanır. |

#### 1.3. Oyun Ağacı Dallanma Yapısı ve Bağımsız Kaynak Havuzları

`OyunDurumu.olasi_hamleleri_getir()` metodu, oyun ağacının kök katmanı (`adim = 0`) ile ileriye dönük öngörü katmanlarını (`adim >= 1`) klinik gerçekliğe ve bağımsız kaynak havuzlarına uygun biçimde birbirinden ayırır:

* **Bağımsız Kaynak Havuzları ile Alternatif Yönlendirme:** Yoğun bakım birimlerinin tamamı (`KARDIYOLOJI_YBU`, `GENEL_YBU`, `NOROLOJI_INME`) ortak `bos_ybu_yatagi` havuzuna, ameliyathaneler (`AMELIYATHANE_1`, `AMELIYATHANE_2`) ise ortak `bos_ameliyathane` havuzuna bağlıdır. Ana havuz dolduğunda (`not ana_musait`) aynı dolu sayaca bakan bir birime yönlendirme yapılmaz; bunun yerine ayrı bir kaynak havuzuna bağlı yedek birimlere geçiş yapılır (`KARDIYOLOJI_YBU`, `GENEL_YBU`, `AMELIYATHANE_1`, `AMELIYATHANE_2` $\rightarrow$ `KIRMIZI_ALAN` ekip/monitör havuzu; `NOROLOJI_INME` $\rightarrow$ `DAHILIYE_SERVISI` servis yatak havuzu; `DAHILIYE_SERVISI` $\rightarrow$ `SARI_ALAN`).
* **Kritik Eşik ve Cerrahi Ekip Korumalı Planlı Erteleme:** `PLANLI_ERTELE` hamlesi yalnızca ameliyathane taleplerinde, salon doluyken (`bos_ameliyathane <= 0`), **müsait cerrahi ekip varken** (`musait_cerrahi_ekip > 0`), bekleyen planlı ameliyat bulunduğunda (`planli_ameliyat_sayisi > 0`) ve vaka **kritik eşiğin üzerindeyse** (`aciliyet_puani >= 75.0`) aktifleşir. Böylece sıfır cerrahi ekiple ameliyathane onayı verilmesi ve düşük aciliyetli vakaların planlı operasyonları iptal etmesi engellenir.
* **İleriye Dönük Öngörü Katmanları (`adim >= 1`, `MIN` ve `MAX`):** İlk tahsis kararının hastanedeki gelecek operasyon yükünü nasıl etkileyeceğini simüle eden *lookahead* ufkudur. Tek derinliklerde (`adim = 1, 3`) Planlı Operasyon Yönetimi (`MIN`) eldeki boş ameliyathane veya YBÜ yatağını planlı ameliyatlara kapatmaya çalışırken; çift derinliklerde (`adim = 2, 4`) Acil Triyaj Masası (`MAX`) gelecek olası kritik vakaları karşılama (`ek_acil_karsilanan`) veya kapasite yetersizliğinden kaçırma (`ek_acil_kacirilan`) durumlarını simüle eder.

##### Tablo 3.2 - Oyun Katmanlarına Göre Üretilen Hamleler ve Kaynak Etkisi

| Katman / Sıra | Hamle Etiketi (`son_hamle`) | Tetiklenme Koşulu | `HastaneDurumu` Üzerindeki Etkisi |
| :--- | :--- | :--- | :--- |
| `adim = 0` (`MAX`) | `DOGRUDAN_TAHSIS:<BIRIM>` | İstenen birimin kaynak havuzunda yeterli kapasite varsa. | `tahsis_edildi_mi = True`; ilgili havuzun kaynağı $1$ azaltılır. |
| `adim = 0` (`MAX`) | `ALTERNATIF_TAHSIS:<ALT>` | Ana birim doluysa (`not ana_musait`) ve ayrı yedek havuzda kapasite varsa. | `alternatif_mi = True`; yedek birimin kaynağı $1$ azaltılır. |
| `adim = 0` (`MAX`) | `PLANLI_ERTELE:<BIRIM>` | Ameliyathane talebi varsa, salon doluysa, `musait_cerrahi_ekip > 0`, `planli_ameliyat_sayisi > 0` ve `aciliyet_puani >= 75.0` ise. | `ertelenen_planli += 1`, `planli_ameliyat_sayisi -= 1`, `musait_cerrahi_ekip -= 1`; acil ameliyat onaylanır. |
| `adim = 0` (`MAX`) | `REDDET_BEKLET` | Her durumda geçerli pasif seçenek (ekip/kapasite yetersiz veya aciliyet düşükse). | `tahsis_edildi_mi = False`, `atanan_birim = None`; kaynak tüketilmez. |
| `adim = 1, 3` (`MIN`) | `PLANLI_AMELIYAT_BASLAT` | `planli_ameliyat_sayisi > 0`, `bos_ameliyathane > 0`, `musait_cerrahi_ekip > 0`. | `planli_ameliyat_sayisi`, `bos_ameliyathane` ve `musait_cerrahi_ekip` $1$ azalır. |
| `adim = 1, 3` (`MIN`) | `PLANLI_YBU_REZERVE` | `planli_ameliyat_sayisi > 0` ve `bos_ybu_yatagi > 0`. | `planli_ameliyat_sayisi` ve `bos_ybu_yatagi` $1$ azalır. |
| `adim = 1, 3` (`MIN`) | `MIN_BEKLE` | Her `MIN` turunda geçerli bekleme hamlesi. | Kapasite değişmeden sıra `MAX` oyuncusuna geçer. |
| `adim = 2, 4` (`MAX`) | `EK_ACIL_YBU` / `EK_ACIL_CERRAHI` / `MAX_BEKLE` | Kalan YBÜ veya ameliyathane + cerrahi ekip kapasitesine göre. | Ek vaka karşılanırsa `ek_acil_karsilanan += 1` ve kaynak düşer; beklenirse `ek_acil_kacirilan += 1`. |

#### 1.4. Minimax Algoritması, Statik Değerlendirme ve Karmaşıklık Analizi

`minimax_hesapla()` fonksiyonu, `derinlik <= 0` sınır kontrolü ve `durum.sira` tutarlılık doğrulamasıyla derinlik öncelikli (DFS) özyinelemeli aramayı yürütür:

$$\text{Minimax}(s, d) = \begin{cases} \text{Eval}(s), & \text{eğer } d \le 0 \text{ veya } \text{OyunBittiMi}(s) \\ \max_{a \in \text{Hamleler}(s)} \text{Minimax}(\text{Sonuc}(s, a), d - 1), & \text{eğer } \text{Sira}(s) = \text{MAX} \\ \min_{a \in \text{Hamleler}(s)} \text{Minimax}(\text{Sonuc}(s, a), d - 1), & \text{eğer } \text{Sira}(s) = \text{MIN} \end{cases}$$

* **Klinik Ağırlıklı Statik Değerlendirme (`yedek_statik_degerlendir`):** Yaprak düğümlerdeki puanlama; hastanın `0-100` arası bulanık aciliyet puanına göre belirlenen klinik risk katsayısı ($w = 1.8$ için $\ge 75$, $w = 1.3$ için $\ge 50$, $w = 1.0$ için $\ge 25$, $w = 0.7$ için $< 25$) üzerinden hesaplanır. Tahsis onaylandığında $+(\text{aciliyet} \times w)$ eklenirken, reddedildiğinde $-(\text{aciliyet} \times w \times 1.3)$ ceza uygulanır. Alternatif havuza yönlendirme $-12.0$, ertelenen her planlı ameliyat $-65.0$, bekleyen her planlı ameliyat $-6.0$ puan düşürür. İleri derinliklerde (`adim >= 2`) gelecek kritik vakaların karşılanması $+28.0 \times \text{ek\_acil\_karsilanan}$ ile ödüllendirilirken, kapasite yetersizliğinden kaçırılan vakalar $-12.0 \times \text{ek\_acil\_kacirilan}$ ile cezalandırılır. Kalan serbest YBÜ yatağı ($+10.0$), boş ameliyathane ($+12.0$) ve cerrahi ekip ($+8.0$) güvenlik tamponu olarak skora eklenir.
* **6. Üye ($\alpha-\beta$ Budama) Entegrasyonu:** `minimax_hesapla` fonksiyonu dışarıdan değerlendirme fonksiyonu (`degerlendir_fonk`) alacak biçimde parametrik tasarlanmıştır ve ziyaret edilen her düğümde `sayac["dugum_sayisi"]` değerini $1$ artırır. Böylece `modul3_alfabeta.py` dosyası aynı `OyunDurumu` ağacı ve aynı değerlendirme fonksiyonu üzerinde çalışarak `KaynakKarari._hesapla_budama_orani()` metoduyla kesin budama tasarrufunu hesaplayabilir.
* **Zaman ve Bellek Karmaşıklığı:** Ortalama dallanma faktörü $b$ (mevcut hamle uzayında $1 \le b \le 4$) ve arama derinliği $d$ (`derinlik = 4`) olmak üzere; saf Minimax budama yapmadığı için tüm yapraklara inerek $O(b^d)$ zaman karmaşıklığı ve özyineleme yığınında yalnızca aktif yolu tuttuğu için $O(b \cdot d)$ bellek karmaşıklığı sergiler.

#### 1.5. Deneysel Test Senaryoları ve Sınır Durum Doğrulamaları

Modülün ardışık vaka yükü, ayrı yedek havuz kullanımı, sıfır ekip sınır durumu ve derinlik duyarlılığı `derinlik = 4` parametresiyle doğrulanmıştır:

##### Tablo 3.3 - Ardışık Kriz Senaryosu Minimax Test Sonuçları (`HastaneDurumu(1, 1, 2, 3)`, `derinlik = 4`)

| Vaka Kodu ve Profili | İstenen Birim | Aciliyet Puanı | Tahsis (`tahsis_edildi_mi`) | Atanan Birim (`atanan_birim`) | Fayda Puanı | Gezilen Düğüm | İşlem Süresi (ms) | Kalan Kapasite (YBÜ / Amel. / Ekip / Planlı) |
| :--- | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: |
| `H-001` (Kritik - Ali Veli) | `kardiyoloji_ybu` | 92.0 | `True` | `KARDIYOLOJI_YBU` | 149.60 | 35 | ~0.21 | 0 / 1 / 2 / 3 |
| `H-002` (Orta - Ayşe Demir) | `DAHILIYE_SERVISI` | 54.0 | `True` | `DAHILIYE_SERVISI` | 54.20 | 21 | ~0.11 | 0 / 1 / 2 / 3 |
| `H-003` (Düşük - Mehmet Kaya) | `YESIL_ALAN` | 18.0 | `True` | `YESIL_ALAN` | -3.40 | 21 | ~0.10 | 0 / 1 / 2 / 3 |
| `H-004` (YBÜ Dolu $\rightarrow$ Yedek Havuz) | `GENEL_YBU` | 88.0 | `True` | `KIRMIZI_ALAN` | 122.40 | 21 | ~0.10 | 0 / 1 / 1 / 3 |

* **Kanonik ID Dönüşümü ve Kritik Tahsis (`H-001`):** Küçük harfle gelen `kardiyoloji_ybu` girdisi `birim_id_duzenle()` ile `KARDIYOLOJI_YBU` biçimine çevrilmiş, hastanedeki tek YBÜ yatağı kritik hastaya tahsis edilmiş (`YBÜ: 0`) ve 35 düğüm taranarak `149.60` fayda puanı hesaplanmıştır.
* **Ayrı Kaynak Havuzu ile Alternatif Yönlendirme (`H-004`):** Yoğun bakım havuzu tamamen doluyken (`YBÜ: 0`) gelen 88.0 aciliyet puanlı `GENEL_YBU` talebi için sistem aynı dolu sayaca bakmak yerine cerrahi/müdahale ekibi havuzunu kullanan `KIRMIZI_ALAN` birimine `ALTERNATIF_TAHSIS` yapmış ve müsait ekip sayısını `2`'den `1`'e düşürerek hastayı bekletmeden müdahaleye almıştır.
* **Ek Sınır Durum ve Derinlik Duyarlılığı Testleri:**
  * **Sıfır Ekip Kontrolü (`HastaneDurumu(0, 0, 0, 2)`, Aciliyet `95.0`, `AMELIYATHANE_1`):** Salon ve cerrahi ekip sıfırken planlı ameliyat ertelenmemiş, ekip olmadan ameliyat açılamayacağı için talep güvenli biçimde reddedilmiştir (`Tahsis: False`, `Atanan: None`).
  * **Düşük Aciliyet Erteleme Koruması (`HastaneDurumu(0, 0, 2, 2)`, Aciliyet `20.0`, `AMELIYATHANE_1`):** Cerrahi ekip müsait olmasına rağmen aciliyet puanı `KRITIK_ACILIYET_ESIGI` (`75.0`) altında olduğu için planlı operasyon iptal edilmemiş (`Planlı: 2`), vaka beklemeye alınmıştır (`Tahsis: False`).
  * **Derinlik Duyarlılığı (`d = 2` ve `d = 4`):** İleri derinliklerde (`adim >= 2`) gelecek acil vakaları karşılama ödülü (`ek_acil_karsilanan`) tanımlandığı için arama derinliği artırıldığında ağaçtaki düğüm sayısı genişlemekte ve ileri katmanlardaki kapasite rezerv kararları anlamlı biçimde değerlendirilmektedir.

#### 1.6. `modules/modul3_minimax.py` Kod Yapısı ve Fonksiyonların Görevleri

Kod dosyası herhangi bir harici yapay zeka kütüphanesi kullanılmadan, modüler ve test edilebilir biçimde yapılandırılmıştır:

* **Import ve yol koruması:** İşlem süresini mikrosaniye hassasiyetinde ölçmek için `time` modülü kullanılmıştır. Dosya hem proje kök dizininden (`main.py`, `test_senaryolari.py`) hem de doğrudan `modules/modul3_minimax.py` üzerinden tek başına çalıştırıldığında `models.HastaneDurumu` ve `models.KaynakKarari` sınıflarına erişebilsin diye `try / except ImportError` bloğu içinde proje kök klasörü `sys.path` başına eklenmiştir.
* **Birim eşleştirme sabitleri ve `birim_id_duzenle(birim_id)`:** `BIRIM_TAKMA_ADLARI`, `ALTERNATIF_BIRIMLER`, `AMELIYATHANE_BIRIMLERI`, `YBU_BIRIMLERI` ve `KRITIK_ACILIYET_ESIGI = 75.0` sabitleriyle klinik birimlerin kaynak tüketim kuralları, ayrı yedek havuzları ve kritik erteleme sınırı tanımlanmıştır. `birim_id_duzenle()` fonksiyonu Türkçe karakterleri (`ç, ğ, ı, İ, ö, ş, ü`) ASCII karşılıklarına dönüştürerek ve takma adları çözümleyerek Modül 1'deki `HastaneGrafi` düğüm kimlikleriyle tam uyum sağlar.
* **`OyunDurumu` sınıfı (`__init__`, `oyun_bitti_mi`, `_kaynak_musait_mi`, `_kaynak_dus`, `olasi_hamleleri_getir`):** Oyun ağacındaki her bir düğümün durum bilgisini ve ileri derinlik sayaçlarını (`ek_acil_karsilanan`, `ek_acil_kacirilan`) saklar. `__init__` içinde `sira` geçerliliği denetlenir, `_kaynak_musait_mi()` ameliyathaneler için hem salon hem cerrahi ekip varlığını, YBÜ birimleri için yatak varlığını, `KIRMIZI_ALAN` için ekip varlığını kontrol ederken; poliklinik ve gözlem birimlerinin kritik kaynak kilitlememesini sağlar. `olasi_hamleleri_getir()` her yeni çocuk düğümde `HastaneDurumu.kopyala()` çağırarak kardeş dallar arasında referans bozulmasını önler.
* **`yedek_statik_degerlendir(durum)`:** Modül tek başına test edildiğinde veya 6. üyenin fonksiyonu henüz bağlanmadığında yaprak düğümleri klinik aciliyet ağırlığı, alternatif havuz maliyeti (`-12.0`), planlı operasyon erteleme cezası (`-65.0`), ileri derinlik acil vaka karşılama ödülü (`+28.0`) ve serbest kapasite tamponu üzerinden puanlar.
* **`minimax_hesapla(durum, derinlik, maximizing_mi=None, degerlendir_fonk=None, sayac=None)`:** `derinlik <= 0` ve `durum.sira` tutarlılık kontrolleriyle saf Minimax özyinelemesini yürütür; `maximizing_mi=True` iken en yüksek puanlı çocuk düğümü, `False` iken en düşük puanlı çocuk düğümü seçer ve `sayac["dugum_sayisi"]` üzerinden toplam ziyaret edilen düğüm sayısını kaydeder.
* **`kaynak_tahsis_et(hastane_durumu, aciliyet_puani, hedef_birim, derinlik=4)`:** `SistemOrtak.vaka_analiz_et()` çağrı imzasıyla uyumlu giriş noktasıdır. Kök `OyunDurumu` nesnesini oluşturup `minimax_hesapla()` sonucuna göre onaylanan vakalarda gerçek `HastaneDurumu` sayaçlarını günceller ve standart `KaynakKarari` nesnesi döndürür.

---

## Bölüm 6: Modül 3 - Teknik Rapor (Alfa-Beta Budama & Statik Değerlendirme)

Ders: ISE 315 - Yapay Zekaya Giriş  
Konu: Akıllı Hastane ve Otonom Acil Müdahale Sistemi (Modül 3: Alfa-Beta Budama, Statik Değerlendirme ve Performans Analizi)  
Hazırlayan: Yavuz Selim Erim (6. Üye - Alfa-Beta Budama & Statik Değerlendirme Sorumlusu)  
Öğrenci No: B241200024  
Kod: modul3_alfabeta.py  
Çekirdek Ağaç Entegrasyonu: modul3_minimax.py

### 2. Teknik Rapor - Modül 3 (Alfa-Beta Budama)

#### 2.1. Modülün Amacı ve Sistem Akışındaki Yeri

Acil servise başvuran hastalar için 5. üye tarafından kurulan iki oyunculu sıfır toplamlı oyun ağacı (`OyunDurumu`),
derinlik sınırına ($d=4$) kadar budamasız tarandığında dallanma faktörüne bağlı olarak yüksek düğüm ziyaret maliyetine yol açmaktadır.
`modules/modul3_alfabeta.py` modülü, aynı oyun ağacı ve aynı kaynak kısıtları üzerinde **Alfa-Beta Budama ($\alpha-\beta$ Pruning)** 
ve nihai **Statik Değerlendirme Fonksiyonunu** (`statik_degerlendir`) çalıştırarak optimal karar kalitesinden ödün vermeden arama uzayını daraltır.


Sistem akışında `SistemOrtak.vaka_analiz_et(hasta)` çağrısıyla tetiklenen nihai `kaynak_tahsis_et()` giriş noktası bu modül üzerinden çalışır; 
hem standart Minimax hem de Alfa-Beta düğüm sayılarını hesaplayarak budama tasarruf oranını (%) `KaynakKarari` veri modeline aktarır.

- **Girdi (`modul3_minimax.py`):** `OyunDurumu` kök ağacı ve kıyaslama için `minimax_hesapla()` düğüm sayısı.
- **Adım 1 (`statik_degerlendir()`):** Yaprak düğümlerde klinik fayda skorlaması hesaplanır.
- **Adım 2 (`alfabeta_hesapla()`):** $\beta \le \alpha$ kesmesi ile gereksiz dallar budanır.
- **Adım 3 (`kaynak_tahsis_et()`):** Gerçek `HastaneDurumu` kapasitesi güncellenir ve `KaynakKarari` nesnesi Modül 2 rota aramasına aktarılır.
- **Çıktı Analizi (`performans_analizi_yap()`):** Düğüm tasarruf oranı (%) ve milisaniye (ms) cinsinden süre kıyaslaması üretilir.

#### 2.2. Statik Değerlendirme Fonksiyonu (`statik_degerlendir`)

Oyun ağacında derinlik sınırına ($d=0$) veya kaynakların tamamen tükendiği yaprak düğümlere (`oyun_bitti_mi() == True`) ulaşıldığında mevcut hastane durumunun sıfır toplamlı klinik fayda skorunu hesaplamak için 4 bileşenli sezgisel (heuristic) değerlendirme fonksiyonu tasarlanmıştır:

$$\text{Eval}(s) = S_{\text{tahsis}}(s) - C_{\text{alternatif}}(s) - C_{\text{planlı}}(s) + R_{\text{rezerv}}(s)$$

1. **Acil Vaka Öncelik Katsayısı ve Tahsis Puanı ($S_{\text{tahsis}}$):** Hastanın `0-100` arası bulanık aciliyet puanına göre klinik risk ağırlığı ($w = 2.0$ için $\ge 80$, $w = 1.4$ için $\ge 55$, $w = 1.0$ için $\ge 30$, $w = 0.6$ için $< 30$) atanır. 
Vaka doğrudan hedef birime yerleştirilirse $+(\text{aciliyet} \times w)$ puan eklenir; yedek/alternatif birime yönlendirilirse birim transfer ve uyum maliyeti olarak `-12.0` puan düşülür. Tahsis reddedilirse aciliyetle orantılı $-(\text{aciliyet} \times w \times 1.35)$ ceza uygulanır.

2. **Planlı Operasyon Koruma Cezası ($C_{\text{planlı}}$):** `MIN` oyuncusunun çıkarlarını korumak amacıyla, acil müdahale uğruna iptal edilen her planlı ameliyat için `-40.0` puan; sistemde bekleyen her planlı ameliyat yükü için ise `-6.0` puan ceza uygulanır. Böylece sistem yalnızca kritik risk bedeli bu cezayı aştığında planlı ameliyat erteleme hamlesini seçer.

3. **Kritik Kaynak Rezervi Bonusu ($R_{\text{rezerv}}$):** Gelecekteki olası kritik başvurulara yanıt verebilmek amacıyla hastanede elde tutulan her serbest YBÜ yatağı `+10.0`, boş ameliyathane `+12.0` ve müsait cerrahi ekip `+8.0` puan güvenlik tamponu olarak skora eklenir.


##### Statik Değerlendirme Bileşenleri ve Ağırlık Tablosu

| Değerlendirme Bileşeni | Durum / Koşul | Skor Etkisi | Klinik ve Oyun Kuramsal Gerekçe |
| :--- | :--- | :---: | :--- |
| Doğrudan Tahsis Kazancı | `tahsis_edildi_mi == True` ve `alternatif_mi == False` | $+\text{aciliyet} \times w$ | Acil hastanın kendi uzmanlık birimine bekletilmeden yerleştirilmesi (`MAX` hedefi). |
| Alternatif Birim Cezası | `tahsis_edildi_mi == True` ve `alternatif_mi == True` | $-12.0$ | Ana birim boşken yedek birimin gereksiz işgal edilmesini önleme. |
| Vaka Reddetme Cezası | `tahsis_edildi_mi == False` | $-\text{aciliyet} \times w \times 1.35$ | Yüksek aciliyetli hastanın reddedilmesini ağır biçimde cezalandırma. |
| Planlı Ameliyat İptali | `ertelenen_planli > 0` | $-40.0 \times \text{ertelenen}$ | Elektif/planlı operasyonların gereksiz iptalini önleme (`MIN` hedefi). |
| Bekleyen Planlı Yük | `planli_ameliyat_sayisi > 0` | $-6.0 \times \text{bekleyen}$ | Hastane üzerindeki birikmiş operasyon yükünü dengeleme. |
| Kritik Kapasite Rezervi | Kalan YBÜ / Ameliyathane / Cerrahi Ekip | $+10.0$ / $+12.0$ / $+8.0$ | Sonraki acil vakalar için güvenlik rezervi bırakma. |

#### 2.3. Alfa-Beta Budama Prosedürü ve Karmaşıklık Analizi

`alfabeta_hesapla()` fonksiyonu, Minimax araması sırasında iki sınır parametresi tutarak sonucu etkilemeyeceği matematiksel olarak kesinleşen dalları taramadan eler:

- **$\alpha$ (Alfa):** `MAX` oyuncusunun kök düğümden itibaren şu ana kadar garanti altına aldığı **en yüksek** puan alt sınırıdır (başlangıçta $-\infty$).
- **$\beta$ (Beta):** `MIN` oyuncusunun kök düğümden itibaren şu ana kadar kabul etmeye razı olduğu **en düşük** puan üst sınırıdır (başlangıçta $+\infty$).

$$\text{AlphaBeta}(s, d, \alpha, \beta) = \begin{cases} \text{Eval}(s), & \text{eğer } d = 0 \text{ veya } \text{OyunBittiMi}(s) \\ \max_{a} \text{AlphaBeta}(\text{Sonuc}(s, a), d-1, \alpha, \beta) \quad (\beta \le \alpha \text{ ise kes}), & \text{eğer } \text{Sira}(s) = \text{MAX} \\ \min_{a} \text{AlphaBeta}(\text{Sonuc}(s, a), d-1, \alpha, \beta) \quad (\beta \le \alpha \text{ ise kes}), & \text{eğer } \text{Sira}(s) = \text{MIN} \end{cases}$$

- **Beta Kesmesi (`MAX` Düğümünde):** `MAX` oyuncusu bir çocuk düğümde $\alpha \ge \beta$ değerine ulaştığında, bir üst katmandaki `MIN` oyuncusu zaten daha düşük puanlı başka bir dala sahip olduğu için bu düğüme asla izin vermeyecektir. Kalan kardeş dallar `break` ile budanır.
- **Alfa Kesmesi (`MIN` Düğümünde):** `MIN` oyuncusu bir çocuk düğümde $\beta \le \alpha$ değerine ulaştığında, bir üst katmandaki `MAX` oyuncusu zaten daha yüksek puanlı bir yolu garantilemiş durumdadır. Kalan kardeş dallar `break` ile budanır.
- **Zaman ve Bellek Karmaşıklığı:** Dallanma faktörü $b$ ve derinlik sınırı $d$ (`derinlik = 4`) olmak üzere; en kötü durumda (hamleler en kötü sırayla gelirse) $O(b^d)$, optimal hamle sıralamasında ise arama derinliğini etkin olarak yarıya indirerek $O(b^{d/2})$ zaman karmaşıklığına ulaşır. Bellek karmaşıklığı özyineleme yığınında yalnızca aktif dalı tuttuğu için $O(b \cdot d)$ seviyesindedir.

#### 2.4. Deneysel Test Senaryoları ve Minimax vs. Alfa-Beta Karşılaştırması

Aynı başlangıç hastane kapasitesi (`bos_ybu_yatagi = 2`, `bos_ameliyathane = 1`, `musait_cerrahi_ekip = 2`, `planli_ameliyat_sayisi = 3`) ve derinlik sınırı (`derinlik = 4`) altında dört farklı klinik profil için saf Minimax ve Alfa-Beta budama algoritmaları karşılaştırılmıştır:

##### Tablo 3.2 - Tekil Vaka Profillerinde Minimax ve Alfa-Beta Performans Kıyaslaması (`derinlik = 4`)

| Test Vakası | Aciliyet Puanı | Hedef Birim | Minimax / Alfa-Beta Skoru | Minimax Düğüm | Alfa-Beta Düğüm | Budanan Düğüm | Düğüm Tasarrufu |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `Vaka-1` (Akut Miyokard İnfarktüsü) | 92.0 | `KARDIYOLOJI_YBU` | `186.0 / 186.0` | 80 | 36 | 44 | **%55.00** |
| `Vaka-2` (Acil İç Kanama - Cerrahi) | 96.0 | `AMELIYATHANE_1` | `194.0 / 194.0` | 60 | 27 | 33 | **%55.00** |
| `Vaka-3` (Orta Riskli Enfeksiyon) | 58.0 | `DAHILIYE_SERVISI` | `93.2 / 93.2` | 94 | 42 | 52 | **%55.32** |
| `Vaka-4` (Düşük Riskli Poliklinik) | 20.0 | `YESIL_ALAN` | `24.0 / 24.0` | 63 | 36 | 27 | **%42.86** |

##### Tablo 3.3 - Ardışık Kriz Simülasyonu (`kaynak_tahsis_et` Entegrasyon Testi)

Başlangıç kapasitesi `bos_ybu_yatagi = 1`, `bos_ameliyathane = 1`, `musait_cerrahi_ekip = 2`, `planli_ameliyat_sayisi = 3` iken ardışık gelen 4 kritik vaka test edilmiştir:

| Vaka Kodu ve Profili | İstenen Birim | Aciliyet Puanı | Tahsis (`tahsis_edildi_mi`) | Atanan Birim (`atanan_birim`) | Düğüm (MM $\rightarrow$ AB) | Budama Tasarrufu |
| :--- | :--- | :---: | :---: | :--- | :---: | :---: |
| `H-001` (Kritik - Kardiyoloji) | `kardiyoloji_ybu` | 92.0 | `True` | `KARDIYOLOJI_YBU` | $45 \rightarrow 21$ | **%53.33** |
| `H-002` (Kritik - İkinci YBÜ Talebi) | `KARDIYOLOJI_YBU` | 89.0 | `False` | `None` | $11 \rightarrow 11$ | **%0.00** |
| `H-003` (Kritik - Üçüncü YBÜ Talebi) | `GENEL_YBU` | 85.0 | `False` | `None` | $11 \rightarrow 11$ | **%0.00** |
| `H-004` (Kritik - Acil Ameliyat) | `AMELIYATHANE_1` | 95.0 | `True` | `AMELIYATHANE_1` | $19 \rightarrow 13$ | **%31.58** |

- **Optimalite Garantisi:** Tablo 3.2'deki tüm vakalarda Minimax ve Alfa-Beta algoritmaları **birebir aynı fayda skorunu** (`186.0`, `194.0`, `93.2`, `24.0`) üretmiştir. Bu sonuç, Alfa-Beta budamanın karar kalitesini bozmayan tam (exact) bir optimizasyon olduğunu doğrulamaktadır.
- **Arama Uzayı Tasarrufu:** Tekil vaka senaryolarında ziyaret edilen düğüm sayısı **%42.86 ile %55.32** arasında azalmış, ortalama **%52.05** düğüm tasarrufu elde edilmiştir.
- **Kapasite Daralması ve Budama Davranışı:** Ardışık kriz testinde `H-001` sonrasında `bos_ybu_yatagi = 0` olduğu için `H-002` ve `H-003` vakalarında oyun ağacı yalnızca 11 düğümlük dar bir uzaya inmiş, budanacak ek dal kalmadığından tasarruf oranı `%0.00` olarak ölçülmüştür. Boş ameliyathane kapasitesi bulunan `H-004` vakasında ise ağaç yeniden dallanarak **%31.58** budama tasarrufu ile tahsis onaylanmıştır.

#### 2.5. `modules/modul3_alfabeta.py` Kod Yapısı ve Fonksiyonların Görevleri

Modül harici yapay zeka kütüphanesi kullanmadan, `modul3_minimax.py` ve `models.py` bileşenleriyle tam uyumlu biçimde yapılandırılmıştır:

- **Import ve Yol Koruması:** Süre ölçümleri için `time` modülü kullanılmıştır. Hem proje kök dizininden (`main.py`, `ortak.py`, `test_senaryolari.py`) hem de `modules/` alt klasöründen tek başına çalıştırıldığında `models` ve `modules.modul3_minimax` modüllerine erişebilmesi için `try / except ImportError` bloğu ile proje kök dizini `sys.path` listesine eklenmiştir.
- **`statik_degerlendir(durum)`:** `OyunDurumu` yaprak düğümlerinde aciliyet katsayısı, doğrudan/alternatif tahsis durumu, ertelenen/bekleyen planlı ameliyat yükü ve kalan kritik kaynak rezervlerini birleştirerek sıfır toplamlı klinik fayda puanını döndürür.
- **`alfabeta_hesapla(durum, derinlik, alfa, beta, maximizing_mi, degerlendir_fonk=None, sayac=None)`:** `OyunDurumu` üzerinde $\alpha$ ve $\beta$ sınırlarını güncelleyerek özyinelemeli arama yapar; `beta <= alfa` koşulunda erken kesme uygulayarak `sayac["dugum_sayisi"]` ve `sayac["budanan_dal"]` istatistiklerini kaydeder.
- **`kaynak_tahsis_et(hastane_durumu, aciliyet_puani, hedef_birim, derinlik=4)`:** `SistemOrtak.vaka_analiz_et()` entegrasyon arayüzüdür. Aynı kök düğüm üzerinde hem `minimax_hesapla()` hem `alfabeta_hesapla()` çalıştırır; onaylanan vakalarda gerçek `HastaneDurumu` sayaçlarını günceller ve Minimax/Alfa-Beta düğüm sayılarını içeren `KaynakKarari` nesnesini döndürür.
- **`performans_analizi_yap(hastane_durumu, aciliyet_puani, hedef_birim, derinlik=4)`:** Teknik rapor ve sunum kıyaslamaları için her iki algoritmanın fayda skorunu, gezilen düğüm sayısını, budanan dal adedini, tasarruf yüzdesini ve milisaniye cinsinden çalışma sürelerini sözlük (`dict`) yapısında üretir.

---

## Bölüm 7: Modül 4 - Teknik Rapor (Mantıksal Bilgi Tabanı ve IF-THEN Kuralları)

Ders: ISE 315 - Yapay Zekaya Giriş  
Konu: Akıllı Hastane ve Otonom Acil Müdahale Sistemi (Modül 4: Kural Tabanlı Tıbbi Karar Destek - Bilgi Tabanı)  
Hazırlayan: SAID ABOU ALLAIL (7. Üye - Mantıksal Bilgi Tabanı Mühendisi)  
Öğrenci No: B221200571  
Kod: [modules/modul4_kurallar.py](../modules/modul4_kurallar.py)  
Ortak Modül Entegrasyonu: [modules/modul4_cikarim.py](../modules/modul4_cikarim.py), [models.py](../models.py), [ortak.py](../ortak.py)

### 1. Teknik Rapor - Modül 4 (Bilgi Tabanı)

#### 1.1. Modülün Amacı ve Sistem Akışındaki Yeri

Modül 4, hastanın ölçümlerinden ön tanıları ve gönderileceği hedef birimi belirler. İki parçadan oluşur:

1. **Bilgi Tabanı (`modules/modul4_kurallar.py` - 7. Üye):** Tıbbi olguları, 22 IF-THEN kuralını ve çakışma önceliklerini tutar.
2. **Çıkarım Motoru (`modules/modul4_cikarim.py` - 8. Üye):** Kuralları ileri zincirleme ile çalıştırır ve açıklama üretir.

#### 1.2. Tıbbi Olgular ve Eşik Değerleri

`olgulari_cikar(hasta)` hastanın ölçümlerini eşik değerleriyle karşılaştırıp olgulara çevirir.

##### Tablo 4.1 - Olgular ve Eşik Değerleri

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

#### 1.3. Kural Tabanı

Kurallar `if` blokları olarak değil, sözlük listesi olarak tutulmuştur. Böylece çıkarım motoru kuralları okuyabilir ve açıklayabilir.

Her kuralda `kosullar` IF kısmı (VE bağlacı), `sonuc` THEN kısmıdır. Koşullar doğruysa sonuç yeni olgu olarak eklenir (Modus Ponens).

* **Ara kurallar (K01-K05):** Yeni olgu üretir, birim seçmez. Zincirleme için kullanılır.
* **Karar kuralları (K06-K22):** Ön tanı ve hedef birim üretir.

**Öncelikler:** 100-80 hayati tehlike, 70-50 enfeksiyon, 45-25 gözlem, 0 risksiz.

##### Tablo 4.2 - Kural Tabanı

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

##### Tablo 4.3 - Zincirleme Örneği (H-002 Ayşe Demir)

| Adım | Kural | Kullanılan Olgular | Üretilen Sonuç |
| :---: | :---: | :--- | :--- |
| 1 | K01 | ates_var, lokositoz | enfeksiyon |
| 2 | K02 | enfeksiyon, tasikardi | sirs |
| 3 | K12 | sirs | DAHILIYE_SERVISI |

#### 1.4. Çakışma Çözümü

Birden fazla karar kuralı tetiklenirse `cakisma_coz()` kazananı şu sırayla seçer:

1. **Öncelik:** `oncelik` değeri büyük olan kazanır.
2. **Özgüllük:** Öncelik eşitse koşul sayısı fazla olan kazanır.
3. **Kural sırası:** O da eşitse listede önce gelen kazanır.

#### 1.5. Test Sonuçları (test_senaryolari.py vakaları ile)

##### Tablo 4.4 - Test Vakaları

| Vaka | Çalışan Kurallar | Kazanan (Öncelik) | Hedef Birim |
| :--- | :--- | :---: | :--- |
| H-001 Ali Veli | K03, K04, K06, K14, K15, K16, K17, K19 | K06 (100) | KARDIYOLOJI_YBU |
| H-002 Ayşe Demir | K01, K02, K12, K13, K16, K17, K18 | K12 (70) | DAHILIYE_SERVISI |
| H-003 Mehmet Kaya | K20 | K20 (0) | YESIL_ALAN |

#### 1.6. Kod Yapısı

| Bölüm | Görevi |
| :--- | :--- |
| Eşik sabitleri | Tıbbi sınır değerleri |
| `BELIRTI_OLGULARI` | Hiçbiri yoksa `risk_bulgusu_yok` eklenir |
| `olgulari_cikar(hasta)` | Olguları `set` olarak döndürür |
| `kural_olustur(...)` | Kural kalıbı |
| `kurallari_getir()` | 22 kuralı döndürür |
| `cakisma_coz(...)` | Kazanan kuralı döndürür |

---

## Bölüm 8: Modül 4 - Teknik Rapor

Ders: ISE 315 - Yapay Zekaya Giriş  
Konu: Akıllı Hastane ve Otonom Acil Müdahale Sistemi (Modül 4: Kural Tabanlı Çıkarım Motoru)  
Hazırlayan: Agah Faruk Küçük (8. Üye - Çıkarım Motoru ve Açıklama Modülü Sorumlusu)  
Öğrenci No: B241200004
Kod: [modules/modul4_cikarim.py](../modules/modul4_cikarim.py)  
Kural ve Olgu Tabanı: [modules/modul4_kurallar.py](../modules/modul4_kurallar.py)  
Ortak Modül Entegrasyonu: [ortak.py](../ortak.py)

### 1. Teknik Rapor - Modül 4 (Kural Tabanlı Çıkarım)

#### 1.1. Modülün Amacı ve Sistem Akışındaki Yeri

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

#### 1.2. Olgu Çıkarımı ve Hasta Verileri

`olgulari_cikar(hasta)`, `Hasta` nesnesindeki sayısal veya mantıksal değerleri kural motorunun kullanacağı sembolik olgulara çevirir. Örneğin ateş eşiği karşılandığında `ates_var`, yüksek WBC sonucunda `lokositoz`, göğüs ağrısı varsa `gogus_agrisi` oluşturulur. Olgular küme (`set`) içinde tutulduğu için aynı olgu birden fazla kez eklenmez.

##### Tablo 4.1 - Başlıca Olgu Eşikleri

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

#### 1.3. IF-THEN Kural Yapısı ve Modus Ponens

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

#### 1.4. İleri Zincirleme Algoritması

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

##### Örnek Zincir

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

#### 1.5. Ara Kurallar ve Karar Kuralları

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

#### 1.6. Çakışma Çözümü ve Ön Tanı Seçimi

Aynı hasta için birden fazla karar kuralı tetiklenebilir. Örneğin akut koroner sendromlu bir hastada göğüs ağrısı, ateş ve anormal nabız için de kurallar çalışabilir. [`cakisma_coz()`](../modules/modul4_kurallar.py) hedef birimi belirleyen kuralı şu sırayla seçer:

1. Önceliği yüksek olan kural kazanır.
2. Öncelikler eşitse koşul sayısı fazla olan (daha özel) kural kazanır.
3. Öncelik ve koşul sayısı eşitse kural listesindeki ilk kural korunur.

Motor, tetiklenen bütün karar kurallarının tanılarını tekrarsız olarak `on_tanilar` listesine ekler. Ancak `hedef_birim`, yalnızca kazanan kuraldan alınır. Kazanan kural ve öncelik değeri `aciklama_izleri` içinde belirtilir.

#### 1.7. Açıklanabilirlik ve Dönüş Değeri

`_kural_izini_olustur(kural)` bir kuralın hazır `aciklama` metnini kullanır. Bu alan boşsa koşulları ve sonucu birleştirerek gerekçe üretir. `cikarim_yap()` başlangıç olgularını, çalışan her kuralı ve hedef birim seçimini `aciklama_izleri` listesinde toplar.

Fonksiyon, [`models.py`](../models.py) içindeki `CikarimSonucu` nesnesini döndürür:

* `on_tanilar`: Tetiklenen karar kurallarından elde edilen ön tanılar.
* `hedef_birim`: Öncelik çözümlemesi sonunda seçilen hastane birimi. Kazanan yoksa `None`.
* `aciklama_izleri`: Başlangıç olguları, kural gerekçeleri ve son karar.

#### 1.8. Test Senaryoları ve Sınırlılıklar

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

---

## Bölüm 9: Modül 5 - Teknik Rapor

Ders: ISE 315 - Yapay Zekaya Giriş

Konu: Akıllı Hastane ve Otonom Acil Müdahale Sistemi (Modül 5: Bulanık Mantık ve Matematiksel Modelleme)

Hazırlayan: Yusuf İslam Kaya (9. Üye - Bulanık Mantık ve Matematiksel Modelleme Sorumlusu)

Öğrenci No: b241200030

Kod: [modules/modul5_fuzzy.py](../modules/modul5_fuzzy.py)

### 1. Teknik Rapor - Modül 5 (Bulanık Mantık)

#### 1.1. Modülün Amacı ve Sistem Akışındaki Yeri

Acil servise başvuran hastaların klinik değerlendirmesi yapılırken ateş, nabız, tansiyon ve ağrı gibi hayati bulguların kesin eşik değerlerle (`if-else` sınırlarıyla) ayrılması sınır vakalarda yanlış önceliklendirmeye yol açmaktadır. Örneğin ateş eşiği $38.0^\circ\text{C}$ kabul edildiğinde $37.9^\circ\text{C}$ normal, $38.1^\circ\text{C}$ yüksek kabul edilir; oysa klinik açıdan iki değer arasında keskin bir geçiş yoktur.

`SistemOrtak.vaka_analiz_et(hasta)` akışının ikinci adımında yer alan **Modül 5**, hastanın sayısal bulgularındaki bu belirsizliği modelleyerek $0\text{--}100$ aralığında sürekli bir **Aciliyet Puanı** ve kategorik **Risk Seviyesi** üretir:

1. **Girdi Alımı (`models.Hasta`):** Hastanın yaş, ateş, nabız, büyük/küçük tansiyon, ağrı seviyesi, göğüs ağrısı durumu ve laboratuvar tahlil sonuçlarını (`troponin`) alır.

2. **Mamdani Bulanık Çıkarım Süreci (`bulanik_triyaj_hesapla`):** Üçgen ve yamuk üyelik fonksiyonları ile bulguları bulanıklaştırır, kural tabanında `min-max` operatörleriyle işler ve **Centroid (Ağırlık Merkezi)** yöntemiyle durulaştırır.

3. **Çıktı Üretimi (`models.BulanikSonuc`):** Hesaplanan `aciliyet_puani`, `risk_seviyesi` ve grafik arayüzde gösterilecek `uyelik_degerleri` sözlüğünü **Modül 3 (Minimax / Alfa-Beta Kaynak Tahsisi)** ve **GUI (`gui/app.py`)** katmanlarına aktarır.

```
  [Hasta Verisi: models.Hasta (ates, nabiz, tansiyon, agri, troponin)]
                                    |
                                    v
  +-------------------------------------------------------------------+
  | MODUL 5 - BULANIK MANTIK TRIYAJ SISTEMI (modul5_fuzzy.py)         |
  |  1. girdileri_bulaniklastir() -> Ucgen & Yamuk uyelik dereceleri  |
  |  2. mamdani_cikarim()         -> IF-THEN kurallari (Min / Max)    |
  |  3. centroid_hesapla()        -> Agirlik merkezi ile 0-100 skor   |
  +-------------------------------------------------------------------+
                 |                                      |
                 v                                      v
  [Modul 3 - Kaynak Tahsisi]             [GUI - gui/app.py]
   - aciliyet_puani (0-100)               - Risk etiketi (Dusuk..Kritik)
   - Kritik hasta onceligi                - Uyelik dereceleri grafigi

```

#### 1.2. Matematiksel Modelleme ve Üyelik Fonksiyonları

Sisteme harici bir kütüphane bağımlılığı olmadan saf Python ile geliştirilen iki temel üyelik fonksiyonu entegre edilmiştir:

* **Üçgen Üyelik Fonksiyonu (`ucgen_uyelik`):** Orta ve geçiş bölgelerindeki dilsel kümeleri (`normal`, `yuksek`, `orta`) modellemek için kullanılmıştır:

$$
\mu_{\text{üçgen}}(x; a, b, c) = \begin{cases} 0, & x \le a \text{ veya } x \ge c \\ \frac{x - a}{b - a}, & a < x \le b \\ \frac{c - x}{c - b}, & b < x < c \end{cases}
$$

* **Yamuk Üyelik Fonksiyonu (`yamuk_uyelik`):** Alt ve üst uç değerlerde (`dusuk`, `kritik`, `hafif`, `siddetli`) belirli bir aralıktan sonra üyelik derecesinin $1.0$ olarak sabit kalmasını sağlamak amacıyla kullanılmıştır:

$$
\mu_{\text{yamuk}}(x; a, b, c, d) = \begin{cases} 0, & x \le a \text{ veya } x \ge d \\ 1, & b \le x \le c \\ \frac{x - a}{b - a}, & a < x < b \\ \frac{d - x}{d - c}, & c < x < d \end{cases}
$$

##### Girdi ve Çıktı Değişkenlerinin Dilsel Kümeleri ve Parametreleri

| Değişken | Birim | Dilsel Kümeler ve Köşe Noktaları | Fonksiyon Tipi | 
| ----- | ----- | ----- | ----- | 
| **Vücut Ateşi (`ates`)** | $^\circ\text{C}$ | Düşük $[30.0, 30.0, 35.5, 36.2]$, Normal $[36.0, 36.8, 37.6]$, Yüksek $[37.3, 38.3, 39.3]$, Kritik $[38.8, 39.5, 43.0, 43.0]$ | Yamuk & Üçgen | 
| **Nabız (`nabiz`)** | atım/dk | Düşük $[20, 20, 50, 60]$, Normal $[55, 75, 100]$, Yüksek $[90, 115, 135]$, Kritik $[125, 145, 220, 220]$ | Yamuk & Üçgen | 
| **Büyük Tansiyon** | mmHg | Düşük $[40, 40, 85, 95]$, Normal $[90, 115, 135]$, Yüksek $[130, 150, 175]$, Kritik $[165, 185, 260, 260]$ | Yamuk & Üçgen | 
| **Küçük Tansiyon** | mmHg | Düşük $[20, 20, 55, 65]$, Normal $[60, 75, 88]$, Yüksek $[85, 95, 110]$, Kritik $[105, 115, 160, 160]$ | Yamuk & Üçgen | 
| **Ağrı Seviyesi (`agri`)** | $0\text{--}10$ | Hafif $[0, 0, 2, 4]$, Orta $[3, 5, 7]$, Şiddetli $[6, 8, 10, 10]$ | Yamuk & Üçgen | 
| **Troponin Tahlili** | ng/mL | Yüksek/Kritik $[0.04, 0.1, 5.0, 5.0]$ | Yamuk | 
| **Aciliyet Puanı (Çıktı)** | $0\text{--}100$ | Düşük $[0, 0, 20, 35]$, Orta $[25, 45, 65]$, Yüksek $[55, 72, 88]$, Kritik $[80, 90, 100, 100]$ | Yamuk & Üçgen | 

#### 1.3. Mamdani Çıkarım Kural Tabanı ve Birleştirme

`mamdani_cikarim()` fonksiyonu, bulanıklaştırılmış üyelik derecelerini klinik önceliklendirme kurallarına göre işler. Koşulların birlikte sağlanması gereken durumlarda **Min (**$\land$**)** operatörü, alternatif risk durumlarında **Max (**$\lor$**)** operatörü kullanılmıştır:

| Kural No | Koşul (IF) | Sonuç (THEN) | Operatör / Ağırlık | 
| ----- | ----- | ----- | ----- | 
| **K1** | Ateş Normal **VE** Nabız Normal **VE** Büyük Tansiyon Normal **VE** Ağrı Hafif | Aciliyet `dusuk` | `min(...)` | 
| **K2** | Ateş Yüksek **VEYA** Ağrı Orta | Aciliyet `orta` | `max(...)` | 
| **K3** | Nabız Yüksek **VE** Büyük Tansiyon Yüksek | Aciliyet `yuksek` | `min(...)` | 
| **K4** | Ağrı Şiddetli | Aciliyet `yuksek` | Doğrudan üyelik | 
| **K5** | Ateş Yüksek **VE** Nabız Yüksek | Aciliyet `yuksek` | `min(...)` | 
| **K6** | Küçük Tansiyon Yüksek | Aciliyet `yuksek` | Doğrudan üyelik | 
| **K7** | Ateş Kritik **VEYA** Nabız Kritik **VEYA** Büyük/Küçük Tansiyon Kritik | Aciliyet `kritik` | `max(...)` | 
| **K8** | Büyük/Küçük Tansiyon Düşük (Hipotansiyon) **VEYA** Nabız Düşük (Bradikardi) | Aciliyet `kritik` | `max(...)` | 
| **K9** | Göğüs Ağrısı Var **VE** (Nabız Yüksek/Kritik **VEYA** Ağrı Orta/Şiddetli) | Aciliyet `kritik` | `max(...)` + `0.5` yüksek taban | 
| **K10** | Yaş $\ge 65$ **VE** (Ateş Yüksek $> 0.4$ **VEYA** Büyük Tansiyon Yüksek $> 0.4$) | Aciliyet `yuksek` | Sabit ağırlık (`0.75`) | 
| **K11** | Tahlil sonuçlarında `troponin > 0.04` ng/mL | Aciliyet `kritik` | Yamuk üyelik derecesi | 

Aynı çıktı kümesini tetikleyen birden fazla kural olduğunda, ilgili kümenin nihai ateşleme gücü ($\alpha_k$) tüm tetiklenmelerin maksimumu alınarak belirlenir ($\alpha_k = \max_i(\mu_{\text{kural}_i})$).

#### 1.4. Durulaştırma (Centroid) ve Karmaşıklık Analizi

Mamdani çıkarımından elde edilen kesilmiş (alpha-cut) çıktı kümeleri birleştirilerek tek bir bulanık çıktı alanı oluşturulur:

$$
\mu_{\text{birleşik}}(x) = \max_{k \in \{\text{dusuk, orta, yuksek, kritik}\}} \min\left(\alpha_k, \mu_{\text{çıktı}, k}(x)\right)
$$

Bu alanın ağırlık merkezi (**Centroid**), $[0, 100]$ evren kümesi üzerinde $\Delta x = 0.5$ adım aralığıyla ($N = 201$ örnekleme noktası) sayısal integral alınarak hesaplanır:

$$
z^* = \frac{\sum_{x=0}^{100} x \cdot \mu_{\text{birleşik}}(x)}{\sum_{x=0}^{100} \mu_{\text{birleşik}}(x)}
$$

* **Risk Sınıflandırma Eşikleri (`risk_seviyesi_bul`):** Hesaplanan $z^*$ değeri $z^* < 30$ ise `"Düşük"`, $30 \le z^* < 55$ ise `"Orta"`, $55 \le z^* < 80$ ise `"Yüksek"`, $z^* \ge 80$ ise `"Kritik"` etiketine dönüştürülür.

* **Zaman ve Bellek Karmaşıklığı:** Girdi değişken sayısı ($V = 6$), kural sayısı ($R = 11$) ve durulaştırma örnekleme noktası ($N = 201$) sabit olduğundan algoritma girdiden bağımsız olarak $O(N \cdot K) \approx O(1)$ sabit zaman ve $O(1)$ bellek karmaşıklığı ile milisaniye altında çalışır.

#### 1.5. Deneysel Test Senaryoları ve Bulgular

Modülün farklı klinik profillerdeki karar tutarlılığını doğrulamak amacıyla sistemdeki örnek vakalar üzerinde testler gerçekleştirilmiştir:

##### Tablo 5.1 - Farklı Klinik Profiller İçin Bulanık Triyaj Test Sonuçları

| Test Vakası | Vital Bulgular (Ateş / Nabız / Tansiyon / Ağrı) | Ek Klinik Bulgu | Hesaplanan Puan ($z^*$) | Risk Seviyesi | Baskın Aktif Kümeler ($\alpha$) | 
| ----- | ----- | ----- | ----- | ----- | ----- | 
| **Vaka 1 (Ali Veli - 64 Yaş)** | $39.1^\circ\text{C}$ / $132$ / $165\text{--}100$ / $9$ | Göğüs Ağrısı: Var, Troponin: $0.8$ | **86.42** | `Kritik` | `kritik: 1.00`, `yuksek: 1.00` | 
| **Vaka 2 (Orta Ateş/Ağrı)** | $38.2^\circ\text{C}$ / $92$ / $125\text{--}80$ / $5$ | Göğüs Ağrısı: Yok | **45.00** | `Orta` | `orta: 1.00`, `yuksek: 0.10` | 
| **Vaka 3 (Hipotansiyon/Şok)** | $35.6^\circ\text{C}$ / $48$ / $80\text{--}50$ / $3$ | Göğüs Ağrısı: Yok | **91.85** | `Kritik` | `kritik: 1.00` | 
| **Vaka 4 (Stabil / Yeşil Alan)** | $36.7^\circ\text{C}$ / $74$ / $118\text{--}76$ / $1$ | Göğüs Ağrısı: Yok | **14.38** | `Düşük` | `dusuk: 0.88` | 

* **Sınır Değer Geçişliliği:** Vaka 2'de ateş $38.2^\circ\text{C}$ ve nabız $92\text{ atım/dk}$ iken nabız hem `normal` ($0.32$) hem `yuksek` ($0.08$) kümesine kısmi üyelik vererek keskin sıçramaları önlemiş ve skoru `45.00` (`Orta`) noktasında dengelemiştir.

* **Çoklu Kritik Bulgu Doğruluğu:** Vaka 1'de göğüs ağrısı ve yüksek troponin ($0.8\text{ ng/mL}$) birlikte değerlendirilerek skor `Kritik` bölgeye taşınmış, böylece **Modül 3** kaynağın doğrudan `KARDIYOLOJI_YBU` birimine tahsis edilmesini onaylamıştır.

#### 1.6. `modules/modul5_fuzzy.py` Kod Yapısı ve Fonksiyonların Görevleri

Kod dosyası herhangi bir harici bulanık mantık kütüphanesine ihtiyaç duymadan, sade ve okunabilir biçimde yapılandırılmıştır:

* **`ucgen_uyelik(x, a, b, c)` ve `yamuk_uyelik(x, a, b, c, d)`:** Matematiksel üyelik fonksiyonlarını sıfıra bölme hatalarına karşı korumalı şekilde hesaplar.

* **`girdileri_bulaniklastir(hasta)`:** `Hasta` nesnesindeki ateş, nabız, büyük tansiyon, küçük tansiyon ve ağrı değerlerini iç içe sözlük yapısında üyelik derecelerine dönüştürür.

* **`mamdani_cikarim(uyelikler, gogus_agrisi, yas=35, tahliller=None)`:** 11 adet klinik `IF-THEN` kuralını işletir, göğüs ağrısı, 65 yaş üstü risk faktörü ve laboratuvar `troponin` değerini çıkarıma dahil eder.

* **`cikti_uyeligi(x, etiket)` ve `centroid_hesapla(kesilmis_kumeler)`:** Çıktı kümelerini $\alpha$ değerleriyle kırparak birleştirir ve $[0, 100]$ aralığında ağırlık merkezi hesabı yapar; sıfır bölünme veya taşma durumlarına karşı `[0.0, 100.0]` sınır koruması uygular.

* **`risk_seviyesi_bul(puan)` ve `bulanik_triyaj_hesapla(hasta)`:** `SistemOrtak.vaka_analiz_et()` tarafından çağrılan giriş fonksiyonudur. Tüm ara üyelik değerlerini ve `cikti_aktivasyonlari` bilgisini `BulanikSonuc` nesnesi içinde paketleyerek döndürür.

---

## Bölüm 10: Grafik Arayüz (GUI), Entegrasyon ve Test - Teknik Rapor

Ders: ISE 315 - Yapay Zekaya Giriş  
Konu: Akıllı Hastane ve Otonom Acil Müdahale Sistemi (Grafik Arayüz, Sistem Entegrasyonu ve Uçtan Uca Test)  
Hazırlayan: Zehra Ebrar Erbağ (10. Üye - Arayüz (GUI) & Entegrasyon / Test Sorumlusu)  
Öğrenci No: B241200043  
Kod: [gui/app.py](../gui/app.py)  
Ortak Modül Entegrasyonu: [main.py](../main.py), [ortak.py](../ortak.py), [test_senaryolari.py](../test_senaryolari.py)

### 1. Teknik Rapor - Görsel Arayüz ve Sistem Entegrasyonu

#### 1.1. Modülün Amacı ve Sistem Akışındaki Yeri

Bu modülün amacı; proje kapsamında geliştirilen beş temel yapay zeka modülünü (PEAS ve durum uzayı grafı, bilgisiz/bilgili arama algoritmaları, Minimax ve Alfa-Beta kaynak tahsisi, kural tabanlı çıkarım motoru ve bulanık mantık triyaj denetleyicisi) son kullanıcı etkileşimine açık, gerçek zamanlı ve görsel bir karar destek ekranında birleştirmektir.

Uygulama `main.py` içerisindeki `arayuzu_baslat(koordinator, test_vakalari)` çağrısıyla başlatılır ve `SistemOrtak.vaka_analiz_et(hasta)` orkestratörü üzerinden tüm modüllerin ürettiği sonuç nesnelerini tek bir bütünleşik akışta görselleştirir:

```text
  [Sol Komuta Paneli: Canlı Hasta Bulguları + Hastane Kaynak Kısıtları]
                                    |
                                    v
              _formu_oku() -> Hasta & HastaneDurumu.kopyala()
                                    |
                                    v
  +-------------------------------------------------------------------+
  | ORTAK ORKESTRATÖR: SistemOrtak.vaka_analiz_et(hasta)              |
  |  1. Modül 4 (cikarim_yap)            -> CikarimSonucu             |
  |  2. Modül 5 (bulanik_triyaj_hesapla) -> BulanikSonuc              |
  |  3. Modül 3 (kaynak_tahsis_et)       -> KaynakKarari              |
  |  4. Modül 2 (bfs, dfs, ucs, greedy, a_star) -> list[AramaSonucu]  |
  +-------------------------------------------------------------------+
                 |                                      |
                 v                                      v
  [Üst Karar Özet Kartları]              [Alt Sekmeli Görünüm (Notebook)]
   - Bulanık aciliyet puanı & risk        - Sekme 1: 5'li algoritma tablosu
   - Atanan birim, fayda ve % budama      - Sekme 2: 3 katlı sevk haritası
   - Ön tanı ve Modus Ponens izleri
```

#### 1.2. Sıfırdan Arayüz Mimarisi ve Bileşen Tasarımı

Projenin sıfırdan gerçekleme kuralına uygun olarak hiçbir harici görselleştirme veya graf çizim kütüphanesi (`networkx`, `matplotlib` vb.) kullanılmamış; tüm arayüz bileşenleri ve harita çizimleri Python standart kütüphanesindeki `tkinter` ve `tkinter.ttk` kullanılarak `HastaneArayuzu` sınıfı altında yapılandırılmıştır:

1. **Sol Veri Giriş ve Kontrol Paneli (`_sol_formu_kur`):**
   * **Hazır ve Rastgele Vaka Seçimi:** `Combobox` ile örnek vakaların yüklenmesi veya canlı demo esnasında rastgele acil vaka üretimi (`rastgele_vaka_getir`).
   * **Klinik ve Laboratuvar Parametreleri:** Ad soyad, yaş, vücut sıcaklığı (°C), nabız (/dk), büyük/küçük tansiyon (mmHg), ağrı seviyesi (0–10), troponin, lökosit (WBC), göğüs ağrısı (`Checkbutton`) ve başlangıç konumu (`Combobox`).
   * **Hastane Kaynak Sayaçları (`Spinbox`):** Boş yoğun bakım yatağı, boş ameliyathane, müsait cerrahi ekip ve bekleyen planlı ameliyat sayılarının anlık değiştirilebilmesi.
2. **Sağ Üst Karar Destek Kartları (`_sag_ekrani_kur`):**
   * **Triyaj Önceliği Kartı:** Modül 5'ten dönen `BulanikSonuc.aciliyet_puani` (0–100) ve risk sınıfına (*Düşük, Orta, Yüksek, Kritik*) göre dinamik renk kodlaması.
   * **Kaynak ve Birim Ataması Kartı:** Modül 3'ten dönen `KaynakKarari` üzerinden doğrudan onay, alternatif birime yönlendirme veya kapasite doluluğu nedeniyle tahsis reddi durumlarının gösterimi; statik değerlendirme skoru, Minimax ve Alfa-Beta düğüm sayıları, budanan düğüm adedi ve `%` tasarruf oranı.
   * **Ön Tanı ve Karar Gerekçesi Kartı:** Modül 4'ten dönen `CikarimSonucu.on_tanilar` arasından en yüksek kural önceliğine sahip ana tanının öne çıkarılması ve `aciklama_izleri` adımlarının kaydırılabilir (`Scrollbar`) metin alanında sunulması.
3. **Sekmeli Karşılaştırma Tablosu ve Sevk Haritası (`ttk.Notebook`):**
   * **Sekme 1 (`Rota Algoritmaları Karşılaştırması`):** `Treeview` bileşeninde BFS, DFS, UCS, Greedy ve A\* algoritmalarının toplam maliyet $g(n)$, genişletilen düğüm sayısı, çalışma süresi (ms) ve okunaklı rota adımlarının listelenmesi. `<<TreeviewSelect>>` olayı ile seçilen satırın rotası anlık olarak haritaya aktarılır.
   * **Sekme 2 (`Hastane Sevk Haritası`):** `Canvas` bileşeni üzerinde 3 katlı ve 30 düğümlü hastane yerleşkesinin ölçekli çizimi.

#### 1.3. Üç Katlı Yerleşke Grafının Matematiksel Ölçeklenmesi

Modül 1'deki 30 düğümlü `HastaneGrafi` modelinde dikey asansör şaftları her katta aynı düzlem koordinatlarını paylaşmaktadır (örneğin `ACIL_ASANSOR_K0`, `K1` ve `K2` düğümlerinin tamamı $(15, 42)$ koordinatındadır). Farklı katlardaki düğümlerin üst üste binmesini önlemek amacıyla `Canvas` yatayda üç kat bölgesine ($k \in \{0, 1, 2\}$) ayrılmış ve her kattaki düğüm koordinatları ilgili bölmenin piksel sınırlarına doğrusal min-maks normalizasyonu ile dönüştürülmüştür:

$$
X_{\text{ekran}} = x_{1}^{(k)} + p_x + \frac{x - x_{\min}^{(k)}}{\max\!\left(1,\; x_{\max}^{(k)} - x_{\min}^{(k)}\right)} \cdot \left(x_{2}^{(k)} - x_{1}^{(k)} - 2p_x\right)
$$

$$
Y_{\text{ekran}} = y_{1} + \left(1 - \frac{y - y_{\min}^{(k)}}{\max\!\left(1,\; y_{\max}^{(k)} - y_{\min}^{(k)}\right)}\right) \cdot \left(y_{2} - y_{1}\right)
$$

`Canvas` piksel ekseninde $y$ değeri yukarıdan aşağıya doğru arttığı için $1 - \text{oran}_y$ dönüşümü uygulanmış; böylece $y=0$ noktasındaki *Acil Giriş* alt cephede, $y=42$ noktasındaki asansör çekirdekleri ise üst cephede doğru mimari yönelimle konumlandırılmıştır. Kat içi koridor geçişleri düz mavi oklarla, katlar arası asansör geçişleri ise kesikli turuncu oklarla görselleştirilmiştir.

#### 1.4. Savunmacı Veri Doğrulama ve Uç Durum Yönetimi

Modüller arası entegrasyonda çalışma zamanı hatalarını önlemek için aşağıdaki kontroller uygulanmıştır:

* **Tip Güvenliği ve Giriş Doğrulama:** `_formu_oku()` metodunda sayısal alanlardaki olası biçim hataları yakalanarak kullanıcıya uyarı verilir; `troponin` alanı hem sayısal (`float`) hem de metin (`"normal"`) formatlarını destekler.
* **Yan Etkisiz Kaynak Simülasyonu:** Her analiz çağrısında `self.hastane_durumu.kopyala()` kullanılarak arayüzdeki kapasite sayaçlarının kullanıcı değiştirmeden istemsiz sıfırlanması engellenmiştir.
* **Kapasite Tükenmesi (`atanan_birim = None`) ve Karantina (`inf`) Durumları:** Tüm yatak/ameliyathane kapasitesi `0` yapıldığında ve Modül 3 tahsisi reddettiğinde tablo ve harita hata üretmeden *"Kapasite yetersiz olduğu için sevk rotası oluşturulmadı"* bilgisini sunar; ulaşılamayan izole düğümlerde `math.isfinite` kontrolü ile sonsuz maliyetler `"Ulaşılamaz"` olarak raporlanır.

### 2. Uçtan Uca Entegrasyon ve Kıyaslama Senaryoları Test Sonuçları

#### 2.1. Ortak Test Senaryolarında (`test_senaryolari.py`) 5 Modül Uçtan Uca Test Özeti

Varsayılan hastane kapasitesinde (`Boş YBÜ: 1`, `Boş Ameliyathane: 1`, `Cerrahi Ekip: 2`, `Planlı Ameliyat: 3`) ortak `test_senaryolari.py` içerisindeki üç referans vaka `SistemOrtak` üzerinden uçtan uca koşturulmuş ve aşağıdaki sonuçlar elde edilmiştir:

| Vaka | Klinik Bulgular Özeti | Modül 5: Aciliyet & Risk | Modül 4: Ana Ön Tanı & Hedef | Modül 3: MM $\to$ AB Düğüm (Tasarruf) | Modül 2: Optimal A\* Maliyeti |
| :--- | :--- | :---: | :--- | :---: | :---: |
| **H-001 — Ali Veli (64Y)** | Göğüs ağrısı, Ateş `39.1°C`, Nabız `132`, KB `165/100`, Troponin `0.8` | `74.71` (*Yüksek*) | Akut Koroner Sendrom $\to$ `KARDIYOLOJI_YBU` | `45 -> 21` (**%53.33**) | `111.0` |
| **H-002 — Ayşe Demir (42Y)** | Ateş `38.0°C`, Nabız `104`, Ağrı `5`, WBC `11400` | `55.46` (*Yüksek*) | SIRS / Sistemik Enfeksiyon $\to$ `DAHILIYE_SERVISI` | `73 -> 36` (**%50.68**) | `132.0` |
| **H-003 — Mehmet Kaya (24Y)** | Ateş `36.8°C`, Nabız `76`, KB `115/75`, Ağrı `2`, WBC `7200` | `14.34` (*Düşük*) | Ayaktan Poliklinik Muayenesi $\to$ `YESIL_ALAN` | `49 -> 30` (**%38.78**) | `32.0` |

#### 2.2. Arama Algoritmaları Karşılaştırma Tablosu Örneği (`ACIL_GIRIS -> KARDIYOLOJI_YBU`)

Birinci senaryo için arayüz tablosunda üretilen beş arama algoritmasının karşılaştırmalı metrikleri aşağıda verilmiştir:

| Algoritma | Toplam Maliyet $g(n)$ | Genişletilen Düğüm | Optimalite | İzlenen Güzergah Özeti |
| :--- | :---: | :---: | :---: | :--- |
| **BFS** | `167.0` | `24` | Optimal Değil | Acil Giriş $\to$ Ana Hol $\to$ Genel Asansör (K0$\to$K1) $\to$ YBÜ Holü $\to$ Koroner YBÜ |
| **DFS** | `363.0` | `23` | Optimal Değil | Dolaylı koridor ve kat geçişlerini takip eden uzun rota |
| **UCS** | `111.0` | `20` | **Optimal** | Acil Giriş $\to$ Triyaj $\to$ Transfer Kor. $\to$ Acil Asansör (K0$\to$K1) $\to$ YBÜ Holü $\to$ Koroner YBÜ |
| **Greedy (Manhattan)** | `111.0` | `10` | Garanti Yok | Acil Giriş $\to$ Triyaj $\to$ Transfer Kor. $\to$ Acil Asansör (K0$\to$K1) $\to$ YBÜ Holü $\to$ Koroner YBÜ |
| **A\* (Manhattan)** | `111.0` | `14` | **Optimal** | Acil Giriş $\to$ Triyaj $\to$ Transfer Kor. $\to$ Acil Asansör (K0$\to$K1) $\to$ YBÜ Holü $\to$ Koroner YBÜ |

---

## Ek A: Modül 1: Ajan Mimarisi (PEAS), Ortam Analizi ve Hastane Grafı

Hazırlayan: Metehan Şahin (Ajan ve Durum Uzayı Modelleme)
Öğrenci No: B251200353
Kod dosyası: [modules/modul1_ajan.py](../modules/modul1_ajan.py)
Teknik rapor: [docs/modul1_teknik_rapor.md](modul1_teknik_rapor.md)
Dal: `feat/modul1-ajan-graf`

Bu doküman Modül 1 kapsamında hazırlanan PEAS tablolarını, ortam analizini, 30 düğüm ve 39 bağlantılı hastane yerleşke grafını ve modül entegrasyon arayüzünü özetlemektedir.

### 1. Sistem Mimarisi ve Alt Ajanlar

Projede beş modül var ve hepsini tek bir ajanın içine tıkmak yerine hastanedeki gerçek akışa göre 3 alt ajana böldüm:

```text
  [Hasta Gelisi: models.Hasta]
               |
               v
  +----------------------------------------------------------+
  | 1. AKILLI TRIYAJ VE KLINIK KARAR AJANI (Modul 4 & 5)     |
  |    - Kural tabanli on tani + aciklama izi                |
  |    - Mamdani bulanik mantik ile 0-100 aciliyet puani     |
  +----------------------------------------------------------+
               |  (on_tanilar, hedef_birim, aciliyet_puani)
               v
  +----------------------------------------------------------+
  | 2. ACIL MUDAHALE VE KAYNAK KOORDINASYON AJANI (Modul 3)  |
  |    - Acil Triyaj vs Planli Operasyon (Minimax / A-B)     |
  |    - Bos YBU yatagi, ameliyathane ve ekip tahsisi        |
  +----------------------------------------------------------+
               |  (atanan_birim)
               v
  +----------------------------------------------------------+
  | 3. OTONOM SEDYE VE ILAC TRANSFER ROBOTU (Modul 1 & 2)    |
  |    - 30 dugumlu, 3 katli hastane grafi G = (V, E)        |
  |    - BFS, DFS, UCS, Greedy ve A* rota karsilastirmasi    |
  +----------------------------------------------------------+
```

### 2. PEAS Tabloları

Aşağıdaki tablolarda geçen canlı hasta monitörü, LiDAR/RFID algılayıcıları ve fiziksel robot hareketleri kavramsal akıllı hastane tasarımını ifade eder. Çalışan Python prototipinde ise bu algılayıcılar ve fiziksel hareketler örnek `Hasta` / `HastaneDurumu` verileri ve güncellenen graf kenar maliyetleri üzerinden simüle edilmektedir.

#### 2.0. Sistem Geneli Özet (`sistem_genel_peas_getir`)
Ajan Tipi: Çoklu Ajan Mimarisi (`SistemOrtak.vaka_analiz_et`)

| Bileşen | Tanım (Hastane Karşılığı) | Seçim Gerekçesi |
| :--- | :--- | :--- |
| P (Performans Ölçütü) | Kritik hastaları doğru birime en kısa sürede ve yüksek doğrulukla ulaştırmak, kısıtlı yatak/ameliyathane kullanımında faydayı artırmak ve verilen kararları açıklanabilir üretmek. | Acilde vakayı geciktirmek ya da yanlış servise yollamak büyük risk taşır. Başarıyı sadece hızla değil doğruluk ve açıklanabilirlikle birlikte ölçmek gerekir. |
| E (Ortam) | Acil servis, 3 katlı ve 2 bloklu hastane yerleşkesi, anlık boş yatak ve ekip kapasitesi, hastaların vital/tahlil verileri ve koridor trafiği. | Kararları hem tıbbi bulgular hem boş yatak/ekip durumu hem de bina içi fiziksel trafik etkilediği için ortam bu üç katmanı kapsar. |
| A (Eyleyiciler) | Ön tanı ve triyaj etiketi atama, yatak/ameliyathane tahsis kararı verme, planlı operasyonu koruma ya da erteleme, transfer robotu için rota çıkarma. | Sistem dışarıyı sadece uyarı basarak değil, klinik yönlendirme, kaynak ayırma ve robot hareketi başlatarak etkiler. |
| S (Sensörler) | Simülasyonda: `Hasta` ve `HastaneDurumu` nesne alanları, `HastaneGrafi` düğüm/maliyet verileri. (Kavramsal donanım karşılığı: vital monitörler, laboratuvar sistemleri, kaynak doluluk ekranları, konum/engel sensörleri ve asansör durum sinyali.) | Doğru karar verebilmek için hasta cihazlarından, hastane kaynak sisteminden ve koridor algılayıcılarından aynı anda veri gelmelidir. |

#### 2.1. Akıllı Triyaj ve Klinik Karar Ajanı
Ajan Tipi: Model Tabanlı + Fayda Tabanlı Hibrit Ajan (`cikarim_yap`, `bulanik_triyaj_hesapla`)

| Bileşen | Tanım (Hastane Karşılığı) | Seçim Gerekçesi |
| :--- | :--- | :--- |
| P (Performans Ölçütü) | Kritik vakaları (kırmızı alan) kaçırmadan yakalama, ön tanıların tahlillerle tutarlı olması, 0-100 bulanık puanın gerçek riske uyması ve adım adım gerekçe üretebilme. | Ağır hastayı düşük riskli diye yeşil alana almak en tehlikeli hatadır. Doktorun güvenmesi için kararın gerekçesi de görünmelidir. |
| E (Ortam) | Acil triyaj masası; hastanın vital bulguları, tahlil sonuçları, tıbbi kurallar ve keskin sınırı olmayan semptom aralıkları (`Hasta`, `CikarimSonucu`, `BulanikSonuc`). | 37.9 ile 38.1 derece ateş arasında keskin bir sınır yoktur. Ortam hem kesin IF-THEN kuralları hem bulanık aralıklar içerir. |
| A (Eyleyiciler) | Ön tanı listesi çıkarma, risk seviyesi (`düşük/orta/yüksek/kritik`) belirleme, hedef klinik birim seçme ve neden-sonuç açıklama izi oluşturma. | Bu ajan fiziksel taşıma yapmaz; sonraki adımları tetikleyecek klinik karar ve öncelik etiketi üretir. |
| S (Sensörler) | Simülasyonda: `Hasta` sınıfındaki ateş, nabız, tansiyon, ağrı, göğüs ağrısı ve tahlil alanları. (Kavramsal donanım karşılığı: ateş ölçer, EKG/nabız monitörü, tansiyon cihazı ve laboratuvar analizörleri.) | `models.py` içindeki `Hasta` sınıfında tutulan ateş, nabız, tansiyon ve tahlil alanları doğrudan bu sensörlere karşılık gelir. |

#### 2.2. Acil Müdahale ve Kaynak Koordinasyon Ajanı
Ajan Tipi: Fayda Tabanlı ve Rekabetçi Ajan (`minimax_hesapla`, `kaynak_tahsis_et`)

| Bileşen | Tanım (Hastane Karşılığı) | Seçim Gerekçesi |
| :--- | :--- | :--- |
| P (Performans Ölçütü) | Kısıtlı YBÜ yatağı, ameliyathane ve cerrahi ekip dağıtımında yüksek fayda skoru üretme; kritik hastayı bekletmeden planlı ameliyatları dengede tutma ve Alfa-Beta ile yüksek budama oranı (%) yakalama. | Her talebe onay verilemez; acil hasta ile planlı operasyon arasında denge kurulmalı ve oyun ağacı gereksiz dallardan arınmalıdır. |
| E (Ortam) | Anlık boş YBÜ yatağı, boş ameliyathane, müsait cerrahi ekip sayısı, planlı operasyon yükü ve Acil Triyaj Masası ile Planlı Operasyon Yönetimi arasındaki rekabet (`HastaneDurumu`, `KaynakKarari`). | Modül 3 sıfır toplamlı iki oyunculu problem olduğu için ortamın odağı kısıtlı `HastaneDurumu` kaynakları üzerindeki çatışmadır. |
| A (Eyleyiciler) | Yatak veya ameliyathane tahsisini onaylama ya da reddetme, alternatif uygun birime yönlendirme, gerekirse planlı ameliyatı erteleme. | Kaynak yöneticisinin sahaya etkisi sadece birim atama ve ameliyat takvimini güncelleme kararlarıdır. |
| S (Sensörler) | Simülasyonda: `HastaneDurumu` kaynak sayaçları, `BulanikSonuc.aciliyet_puani` ve `CikarimSonucu.hedef_birim` girdileri. (Kavramsal donanım karşılığı: hastane kaynak yönetim ve ameliyat takvimi sistemi.) | Tahsis yaparken hem eldeki boş yatak sayısını hem de gelen vakanın aciliyet derecesini bilmek zorundadır. |

#### 2.3. Otonom Sedye ve İlaç Transfer Robotu
Ajan Tipi: Hedef Tabanlı + Maliyet Duyarlı Ajan (`HastaneGrafi`, Modül 2 arama fonksiyonları)

| Bileşen | Tanım (Hastane Karşılığı) | Seçim Gerekçesi |
| :--- | :--- | :--- |
| P (Performans Ölçütü) | Başlangıçtan hedef birime ulaşma başarısı, en düşük toplam geçiş maliyeti g(n) (birim: eşdeğer transfer süresi/puanı = mesafe + yoğunluk + asansör), sıfır sedye/steril kural ihlali ve A* ile daha az düğüm genişletme. | En az düğüm geçen yol kalabalıksa hastayı geciktirir. O yüzden hem eşdeğer transfer süresi/puanı g(n), hem kural uyumu hem genişletilen düğüm sayısı ölçülmelidir. |
| E (Ortam) | 2 bloklu ve 3 katlı akıllı hastane yerleşke grafı G=(V,E); ayrı transfer koridorları, zemin ana holü, 1. kat geçiş köprüsü, 3 ayrı asansör çekirdeği ve 2 personel acil merdiveni. | Hastaneler tek katlı düz bir grid değildir; klinik odalardan ayrı transfer koridorları, bloklar arası köprü, asansörler ve steril hatlar bulunur. |
| A (Eyleyiciler) | Simülasyonda: geçerli komşu düğüm seçimi ve sedye/steril kısıtlı rota üretimi (`sadece_sedye_uygun`, `steril_izin` filtreleriyle). (Kavramsal donanım: robot sürüş/dönüş eyleyicileri ve kartlı kapı geçiş isteği.) | Graf katmanında geçerli geçiş seçimleri `komsulari_getir()` filtreleriyle kısıtlanır; fiziksel motor ve kartlı kapı kontrolü kavramsal katmandadır. |
| S (Sensörler) | Simülasyonda: başlangıç/hedef düğüm ID'si, `HastaneGrafi` koordinatları `(x, y, kat)`, kenar maliyetleri ve kısıt bayrakları. (Kavramsal donanım: RFID/beacon iç konum, koridor LiDAR'ı ve asansör arıza/doluluk sinyali.) | Gerçek binada GPS çekmeyeceği için RFID/LiDAR/asansör sensörleri kavramsal olarak tanımlanmış, yazılımda ise graf verileriyle simüle edilmiştir. |

### 3. Ortam Özellikleri

| Ortam Özelliği | Değerlendirme | Gerekçe |
| :--- | :--- | :--- |
| Gözlemlenebilirlik | Kısmi Gözlemlenebilir (Partially Observable \| Rota Alt Problemi: Tam Gözlemlenebilir) | Sensörler vital bulguları ve boş yatak sayısını okur; ancak tam tetkik çıkmadan iç patolojiler, hastanenin anlık koridor yoğunluğu veya yoldaki yeni ambulanslar tümüyle görülemez (anlık yoğunluğun tam görülememesi kısmi gözlemlenebilirliğe örnektir). Sabit haritada ise tüm düğümler, geçişler ve maliyetler görülebildiği için rota arama alt problemi tam gözlemlenebilir kabul edilir. |
| Belirlenebilirlik | Stokastik (Stochastic \| Rota Alt Problemi: Deterministik) | Hastanın durumu müdahaleye rağmen kötüleşebilir, asansör arızalanabilir ya da aynı anda birden fazla acil gelebilir. Aynı karar her seferinde aynı sonucu garantilemez. Sabit maliyetli graf araması kendi içinde deterministik bir alt problemdir. |
| Karar Bağlılığı | Ardışık (Sequential) | Şimdi verilen bir YBÜ yatağı ya da ameliyathane tahsisi sonraki vakaların kullanabileceği kaynağı azaltır, seçilen birim sonraki rota süresini etkiler. Kararlar birbirinden kopuk değildir. |
| Zaman Değişimi | Dinamik (Rota Alt Problemi: Statik) | Gerçek hastane ajan hesaplama yaparken bile değiştiği için dinamiktir. Ancak yazılımda arama sırasında graf sabit olduğundan Modül 1-2 rota bulma alt problemi statiktir; dinamiklik aramalar arası `koridor_yogunlugu_guncelle()`, `asansor_gecikmesi_uygula()` ve `asansor_arizasi_uygula()` ile simüle edilir. |
| Ajan Yapısı | Çoklu Ajan (İşbirlikçi + Rekabetçi \| Rota Alt Problemi: Tek Ajanlı) | Bütün sistemde Triyaj Ajanı ile Transfer Robotu işbirlikçi, Modül 3'te Acil Triyaj Masası ile Planlı Operasyon Yönetimi rekabetçidir. Yalnızca graf üzerinde rota arama alt problemi ise tek ajanlı (Single-Agent) çözülür. |
| Durum Uzayı Yapısı (Ek) | Hibrit (Ayrık + Sürekli) | Odalar ve yatak sayıları ayrık; ateş, nabız, tansiyon ve süre süreklidir. Modül 5'te bulanık mantık kurmamızın sebebi de budur. |
| Ortam Bilgisi (Ek) | Kısmen Bilinen (Partially Known \| Rota Alt Problemi: Bilinen) | Sabit haritada kat planı, düğüm geçişleri ve yol maliyetleri baştan tanımlıdır ve tamamen bilinir (rota alt problemi bilinen ortamdır). Hastane genelinde ise klinik müdahale eyleminin hastayı kesin iyileştirme veya kötüleştirme olasılığı, yoğun saatlerde asansör çağırma veya koridor kullanımının gecikme olasılık dağılımı ve acil kaynak tahsisinin planlı ameliyatları erteleme olasılığı baştan tam bilinmediği için genel ortam kısmen bilinen kabul edilir. |

### 4. Hastane Graf Tasarımı ve Kat Planları (2 Blok, 3 Kat, 30 Düğüm, 39 Bağlantı)

Grafı kurarken hastane birimlerini gerçekçi bir yerleşke düzenine oturttum. A Blok acil, yoğun bakım ve klinik servisleri; B Blok ise laboratuvar, ameliyathaneler ve eczane robot üssünü tutuyor. Klinik ve servis odaları transfer koridoru gibi kullanılmasın diye 12 klinik birimin tamamı (`KIRMIZI_ALAN`, `SARI_ALAN`, `YESIL_ALAN`, `RADYOLOJI`, `LABORATUVAR`, `KARDIYOLOJI_YBU`, `GENEL_YBU`, `AMELIYATHANE_1`, `AMELIYATHANE_2`, `NOROLOJI_INME`, `DAHILIYE_SERVISI`, `ECZANE_ROBOT_USSU`) ayrı koridor/hol düğümlerine tek kapıdan bağlanır.

İki blok birbirine tüm 3 katta toplam 6 geçitle bağlanır: Kat 0'da 3 koridor (`TRIYAJ_MASASI <-> B_SERVIS_KORIDORU_K0`, `ZEMIN_ANA_HOL <-> B_SERVIS_KORIDORU_K0`, `ZEMIN_ANA_HOL <-> B_ASANSOR_K0`), Kat 1'de `GECIS_KOPRUSU_K1` üzerinden 2 bağlantı (`B_ASANSOR_K1` ve `STERIL_KORIDOR_K1`) ve Kat 2'de 1 servis koridoru (`SERVIS_KORIDORU_K2 <-> B_ASANSOR_K2`).

#### 4.1. Bina ve Blok İskeleti

```text
+----------------------------------+             +---------------------------+
|             A BLOK               |             |          B BLOK           |
+----------------------------------+             +---------------------------+
| KAT 2: Noroloji/Inme, Dahiliye   |<--- (45) -->| KAT 2: Eczane Robot Ussu  |
|   | (Acil 10)    | (Genel 26)    |             |   | (B Asansor 14)        |
+----------------------------------+             +---------------------------+
| KAT 1: Kardiyoloji & Genel YBU   |<== KOPRU ==>| KAT 1: Ameliyathane 1 & 2 |
|   | (Acil 10)    | (Genel 26)    |  (19 / 34)  |   | (B Asansor 14)        |
+----------------------------------+             +---------------------------+
| KAT 0: Acil Giris, Triyaj, Tani  |<-(42/36/40)>| KAT 0: Laboratuvar        |
+----------------------------------+             +---------------------------+
```

#### 4.2. Kat 0 - Zemin Kat (Acil Servis, Triyaj ve Tanı | 13 Düğüm, 15 Koridor)

```text
  ========================= A BLOK =========================      ======= B BLOK =======

                        [RADYOLOJI]  [ACIL_ASANSOR_K0]     [GENEL_ASANSOR_K0]
                             |               |                     |
                            28              22                    28
                             |               |                     |
  [KIRMIZI_ALAN] --20-- [ACIL_TRANSFER_KORIDORU] --35-- [ZEMIN_ANA_HOL] --40-- [B_ASANSOR_K0]
                             |        |                  |           |                |
                            17       15                  |          36               35
                             |        |                  |           |                |
                        [SARI_ALAN]   |                  |   [B_SERVIS_KORIDORU_K0] --+
                                      |                  |          |          |
                               [TRIYAJ_MASASI]           |         10          |
                                 |    |     |            |          |          |
                                20    |    12           68    [LABORATUVAR]    |
                                 |    |     |            |                     |
                        [YESIL_ALAN]  |  [ACIL_GIRIS] ---+                     |
                                      |                                        |
                                      +-------------------42-------------------+
```

| Kaynak Düğüm | Hedef Düğüm | Toplam Maliyet | Mesafe + Ek | Geçiş Tipi |
| :--- | :--- | :---: | :---: | :--- |
| `ACIL_GIRIS` | `TRIYAJ_MASASI` | 12 | 12 + 0 | koridor |
| `ACIL_GIRIS` | `ZEMIN_ANA_HOL` | 68 | 51 + 17 | kalabalik_koridor |
| `TRIYAJ_MASASI` | `ACIL_TRANSFER_KORIDORU` | 15 | 14 + 1 | acil_koridor |
| `TRIYAJ_MASASI` | `YESIL_ALAN` | 20 | 19 + 1 | kalabalik_koridor |
| `TRIYAJ_MASASI` | `B_SERVIS_KORIDORU_K0` | 42 | 40 + 2 | koridor |
| `ACIL_TRANSFER_KORIDORU` | `KIRMIZI_ALAN` | 20 | 19 + 1 | acil_koridor |
| `ACIL_TRANSFER_KORIDORU` | `SARI_ALAN` | 17 | 16 + 1 | koridor |
| `ACIL_TRANSFER_KORIDORU` | `RADYOLOJI` | 28 | 27 + 1 | acil_koridor |
| `ACIL_TRANSFER_KORIDORU` | `ACIL_ASANSOR_K0` | 22 | 21 + 1 | acil_koridor |
| `ACIL_TRANSFER_KORIDORU` | `ZEMIN_ANA_HOL` | 35 | 25 + 10 | kalabalik_koridor |
| `ZEMIN_ANA_HOL` | `GENEL_ASANSOR_K0` | 28 | 16 + 12 | kalabalik_koridor |
| `ZEMIN_ANA_HOL` | `B_SERVIS_KORIDORU_K0` | 36 | 29 + 7 | kalabalik_koridor |
| `ZEMIN_ANA_HOL` | `B_ASANSOR_K0` | 40 | 35 + 5 | koridor |
| `B_SERVIS_KORIDORU_K0` | `LABORATUVAR` | 10 | 8 + 2 | koridor |
| `B_SERVIS_KORIDORU_K0` | `B_ASANSOR_K0` | 35 | 34 + 1 | koridor |

#### 4.3. Kat 1 - 1. Kat (Yoğun Bakım ve Cerrahi | 10 Düğüm, 10 Koridor)

```text
  ========= A BLOK =========     === KOPRU ===    ============= B BLOK =============

  [ACIL_ASANSOR_K1]   [GENEL_ASANSOR_K1]
         |                     |
        29                    22
         |                     |
         +---- [YBU_KORIDORU_K1] ------36------ [GECIS_KOPRUSU_K1] ----19---- [B_ASANSOR_K1]
                 |            |                         |                           |
                23           23                        34                          15
                 |            |                         |                           |
       [KARDIYOLOJI_YBU]  [GENEL_YBU]                   +---- [STERIL_KORIDOR_K1] --+
                                                                |            |
                                                               16           16
                                                                |            |
                                                        [AMELIYATHANE_1]  [AMELIYATHANE_2]
```

| Kaynak Düğüm | Hedef Düğüm | Toplam Maliyet | Mesafe + Ek | Geçiş Tipi |
| :--- | :--- | :---: | :---: | :--- |
| `ACIL_ASANSOR_K1` | `YBU_KORIDORU_K1` | 29 | 28 + 1 | acil_koridor |
| `GENEL_ASANSOR_K1` | `YBU_KORIDORU_K1` | 22 | 18 + 4 | koridor |
| `YBU_KORIDORU_K1` | `KARDIYOLOJI_YBU` | 23 | 22 + 1 | steril_koridor |
| `YBU_KORIDORU_K1` | `GENEL_YBU` | 23 | 22 + 1 | steril_koridor |
| `YBU_KORIDORU_K1` | `GECIS_KOPRUSU_K1` | 36 | 35 + 1 | gecis_koprusu |
| `GECIS_KOPRUSU_K1` | `B_ASANSOR_K1` | 19 | 18 + 1 | gecis_koprusu |
| `GECIS_KOPRUSU_K1` | `STERIL_KORIDOR_K1` | 34 | 32 + 2 | steril_koridor |
| `B_ASANSOR_K1` | `STERIL_KORIDOR_K1` | 15 | 14 + 1 | steril_koridor |
| `STERIL_KORIDOR_K1` | `AMELIYATHANE_1` | 16 | 15 + 1 | steril_koridor |
| `STERIL_KORIDOR_K1` | `AMELIYATHANE_2` | 16 | 15 + 1 | steril_koridor |

#### 4.4. Kat 2 - 2. Kat (Klinik Servisler ve Eczane Robot Üssü | 7 Düğüm, 6 Koridor)

```text
  ================= A BLOK =================     =========== B BLOK ===========

  [ACIL_ASANSOR_K2]      [GENEL_ASANSOR_K2]
          |                      |
         39                     12
          |                      |
          +---- [SERVIS_KORIDORU_K2] ------45------ [B_ASANSOR_K2]
                  |               |                        |
                 33              24                       15
                  |               |                        |
          [NOROLOJI_INME]  [DAHILIYE_SERVISI]      [ECZANE_ROBOT_USSU]
```

| Kaynak Düğüm | Hedef Düğüm | Toplam Maliyet | Mesafe + Ek | Geçiş Tipi |
| :--- | :--- | :---: | :---: | :--- |
| `ACIL_ASANSOR_K2` | `SERVIS_KORIDORU_K2` | 39 | 38 + 1 | acil_koridor |
| `GENEL_ASANSOR_K2` | `SERVIS_KORIDORU_K2` | 12 | 8 + 4 | koridor |
| `SERVIS_KORIDORU_K2` | `NOROLOJI_INME` | 33 | 32 + 1 | acil_koridor |
| `SERVIS_KORIDORU_K2` | `DAHILIYE_SERVISI` | 24 | 22 + 2 | koridor |
| `SERVIS_KORIDORU_K2` | `B_ASANSOR_K2` | 45 | 43 + 2 | koridor |
| `B_ASANSOR_K2` | `ECZANE_ROBOT_USSU` | 15 | 14 + 1 | koridor |

#### 4.5. Dikey Geçişler (3 Asansör Şaftı + 2 Personel Merdiveni | 8 Bağlantı)

| Geçiş Türü | Bağlanan Düğümler | Maliyet | Sedye Uygun mu? | Açıklama |
| :--- | :--- | :---: | :---: | :--- |
| Acil Sedye Asansörü | `ACIL_ASANSOR_K0 <-> K1 <-> K2` | 10 / kat | Evet | Kırmızı Kod öncelikli hızlı sedye asansörü |
| B Blok Cerrahi/Servis Asansörü | `B_ASANSOR_K0 <-> K1 <-> K2` | 14 / kat | Evet | Ameliyathane, laboratuvar ve eczane hattı |
| Genel Hasta/Ziyaretçi Asansörü | `GENEL_ASANSOR_K0 <-> K1 <-> K2` | 26 / kat | Evet | Ziyaretçi yoğunluğundan dolayı yavaş |
| Personel Acil Merdiveni 1 | `ACIL_TRANSFER_KORIDORU <-> YBU_KORIDORU_K1` | 35 | Hayır | Sadece yaya personel için (`sadece_sedye_uygun=False`) |
| Personel Acil Merdiveni 2 | `ZEMIN_ANA_HOL <-> YBU_KORIDORU_K1` | 30 | Hayır | Sadece yaya personel için (`sadece_sedye_uygun=False`) |

Maliyet tasarımında `ACIL_GIRIS -> ZEMIN_ANA_HOL -> GENEL_ASANSOR` hattını adım sayısı az ama kalabalık ve yavaş olacak şekilde yüksek ağırlıklı bıraktım. Böylece sadece adım sayan BFS ve sadece düz mesafeye bakan Greedy kalabalığa takılırken, gerçek maliyete bakan UCS ile A* daha sakin ve hızlı rotalara yöneliyor.

### 5. Düğüm ve Koordinat Tabloları (30 Düğüm)

#### Kat 0 - Zemin Kat (13 Düğüm)

| Düğüm ID | Birim Adı | `(x, y)` | Blok / Bölge |
| :--- | :--- | :---: | :--- |
| `ACIL_GIRIS` | Ambulans ve Acil Giriş Kapısı | `(20, 0)` | A Blok / kirmizi |
| `TRIYAJ_MASASI` | Triyaj ve İlk Değerlendirme Masası | `(20, 12)` | A Blok / sari |
| `ACIL_TRANSFER_KORIDORU` | Acil Servis Sedye Transfer Koridoru | `(20, 26)` | A Blok / gecis |
| `KIRMIZI_ALAN` | Acil Resüsitasyon (Kırmızı Alan) | `(5, 22)` | A Blok / kirmizi |
| `SARI_ALAN` | Acil Gözlem ve Müdahale (Sarı Alan) | `(30, 20)` | A Blok / sari |
| `YESIL_ALAN` | Hızlı Bakı ve Poliklinik (Yeşil Alan) | `(5, 8)` | A Blok / yesil |
| `RADYOLOJI` | Acil Görüntüleme (BT / MR / Röntgen) | `(5, 38)` | A Blok / tani |
| `ZEMIN_ANA_HOL` | Zemin Kat Merkezi Dağıtım Holü | `(45, 26)` | A Blok / gecis |
| `B_SERVIS_KORIDORU_K0` | B Blok Zemin Kat Servis Koridoru | `(60, 12)` | B Blok / gecis |
| `LABORATUVAR` | Acil Laboratuvar ve Kan Bankası | `(60, 4)` | B Blok / tani |
| `ACIL_ASANSOR_K0` | Kırmızı Kod Sedye Asansörü (Kat 0) | `(15, 42)` | A Blok / kirmizi |
| `GENEL_ASANSOR_K0` | Genel Hasta/Ziyaretçi Asansörü (Kat 0) | `(45, 42)` | A Blok / gecis |
| `B_ASANSOR_K0` | B Blok Cerrahi ve Servis Asansörü (Kat 0) | `(80, 26)` | B Blok / cerrahi |

#### Kat 1 - 1. Kat (10 Düğüm)

| Düğüm ID | Birim Adı | `(x, y)` | Blok / Bölge |
| :--- | :--- | :---: | :--- |
| `ACIL_ASANSOR_K1` | Kırmızı Kod Sedye Asansörü (Kat 1) | `(15, 42)` | A Blok / kirmizi |
| `GENEL_ASANSOR_K1` | Genel Hasta/Ziyaretçi Asansörü (Kat 1) | `(45, 42)` | A Blok / gecis |
| `YBU_KORIDORU_K1` | 1. Kat Yoğun Bakım Giriş ve Transfer Holü | `(35, 34)` | A Blok / gecis |
| `KARDIYOLOJI_YBU` | Koroner / Kardiyoloji Yoğun Bakım | `(25, 22)` | A Blok / kritik |
| `GENEL_YBU` | Genel Erişkin Yoğun Bakım | `(45, 22)` | A Blok / kritik |
| `GECIS_KOPRUSU_K1` | A-B Blok Kapalı Geçiş Köprüsü (Kat 1) | `(62, 26)` | Köprü / gecis |
| `B_ASANSOR_K1` | B Blok Cerrahi ve Servis Asansörü (Kat 1) | `(80, 26)` | B Blok / cerrahi |
| `STERIL_KORIDOR_K1` | Steril Cerrahi Hazırlık Koridoru | `(80, 12)` | B Blok / steril |
| `AMELIYATHANE_1` | Acil Cerrahi Ameliyathane-1 | `(65, 12)` | B Blok / kritik |
| `AMELIYATHANE_2` | Planlı Operasyon Ameliyathane-2 | `(95, 12)` | B Blok / cerrahi |

#### Kat 2 - 2. Kat (7 Düğüm)

| Düğüm ID | Birim Adı | `(x, y)` | Blok / Bölge |
| :--- | :--- | :---: | :--- |
| `ACIL_ASANSOR_K2` | Kırmızı Kod Sedye Asansörü (Kat 2) | `(15, 42)` | A Blok / kirmizi |
| `GENEL_ASANSOR_K2` | Genel Hasta/Ziyaretçi Asansörü (Kat 2) | `(45, 42)` | A Blok / gecis |
| `SERVIS_KORIDORU_K2` | 2. Kat Klinik Servis ve Transfer Koridoru | `(45, 34)` | A Blok / gecis |
| `NOROLOJI_INME` | Nöroloji ve Akut İnme Ünitesi | `(25, 22)` | A Blok / kritik |
| `DAHILIYE_SERVISI` | Dahiliye ve Enfeksiyon Servisi | `(55, 22)` | A Blok / servis |
| `B_ASANSOR_K2` | B Blok Cerrahi ve Servis Asansörü (Kat 2) | `(80, 26)` | B Blok / servis |
| `ECZANE_ROBOT_USSU` | Merkezi Eczane ve Otonom İlaç Robotu Üssü | `(80, 12)` | B Blok / servis |

#### Takma Adlar (`id_duzenle`)

Küçük/büyük harf farkları (`acil_giris` -> `ACIL_GIRIS`) `id_duzenle()` içinde otomatik çözülüyor. Kısa ad olarak da şunlar tanımlı:
- `POLIKLINIK` -> `YESIL_ALAN`
- `ACIL_GOZLEM` -> `SARI_ALAN`
- `YOGUN_BAKIM`, `YBU` -> `GENEL_YBU`
- `AMELIYATHANE` -> `AMELIYATHANE_1`
- `RESUSITASYON` -> `KIRMIZI_ALAN`
- `ECZANE` -> `ECZANE_ROBOT_USSU`
- `INME_UNITESI`, `NOROLOJI` -> `NOROLOJI_INME`
- `DAHILIYE` -> `DAHILIYE_SERVISI`

### 6. Diğer Modüllerle Entegrasyon Arayüzü

- **Bilgisiz ve Bilgili Arama Modülleri (`modul2_bilgisiz.py`, `modul2_bilgili.py`):**
  `test_senaryolari.py` içindeki `acil_giris` ve `ACIL_GIRIS` gibi farklı yazımlar arama öncesinde `graf.id_duzenle(baslangic_id)` ve `graf.id_duzenle(hedef_id)` ile kanonik ID'ye dönüştürülür. `komsulari_getir(dugum_id)` varsayılan olarak sedyeye uygun yolları döndürür; yaya personel geçişleri için `sadece_sedye_uygun=False`, steril koridorları devre dışı bırakmak için ise `steril_izin=False` kullanılır.
- **Kural Tabanlı Sistem (`modul4_kurallar.py`, `modul4_cikarim.py`):** `hedef_birim` çıktısı olarak graf tablosundaki standart birim ID'leri (`KARDIYOLOJI_YBU`, `GENEL_YBU`, `AMELIYATHANE_1`, `NOROLOJI_INME`, `DAHILIYE_SERVISI`, `KIRMIZI_ALAN`, `SARI_ALAN`, `YESIL_ALAN`) kullanılır.
- **Rekabetçi Kaynak Tahsisi (`modul3_minimax.py`, `modul3_alfabeta.py`):** Yatak doluluğu durumunda `atanan_birim` alanı aynı standart birim ID'leriyle (`KIRMIZI_ALAN`, `SARI_ALAN`, `GENEL_YBU` vb.) eşleştirilir.
- **Grafik Arayüz (`gui/app.py`):** Arayüz, 3 katlı yerleşke haritasını çizmek ve giriş noktasını doğrulamak için doğrudan `varsayilan_graf_olustur()`, `dugum_idlerini_getir()`, `id_duzenle()`, `dugum_getir()`, `kata_gore_dugumler()` ve `tum_kenarlari_getir()` metotlarını kullanır; ayrıca `ajan_peas_tablosunu_getir()`, `ortam_karakterizasyonunu_getir()`, `kata_gore_kenarlar()`, `dikey_kenarlari_getir()`, `koridor_yogunlugu_guncelle()`, `asansor_arizasi_uygula()`, `asansor_gecikmesi_uygula()` ve `maliyetleri_sifirla()` metotları da kullanıma hazır API olarak sunulur.

#### 6.1. Hazır Test Haritaları (`test_haritalarini_getir`)

| Anahtar | Fonksiyon | Açıklama |
| :--- | :--- | :--- |
| `varsayilan` | `varsayilan_graf_olustur()` | Normal işleyiş (30 düğüm, 39 bağlantı; `bagli_mi=True`) |
| `alternatif_guzergah` | `alternatif_guzergah_grafi_olustur()` | `ACIL_ASANSOR` servis dışı (geçiş kapalı; 37 bağlantı) ve `ZEMIN_ANA_HOL` yoğun (+40) |
| `baglantisiz_karantina` | `baglantisiz_karantina_grafi_olustur()` | A-B Blok arası 6 geçit kapalı (33 bağlantı); 9 B Blok düğümü izole |

```python
# Tüm senaryoları tek tek test etmek için harita paketini alıyoruz
from modules.modul1_ajan import test_haritalarini_getir

for ad, paket in test_haritalarini_getir().items():
    # İlgili senaryoya ait HastaneGrafi nesnesini çekiyoruz
    graf = paket["graf"]
    for baslangic, hedef in paket["ornek_rotalar"]:
        # Arama çalıştırmadan önce başlangıç ve hedef arasında yol var mı bakıyoruz
        var_mi = graf.ulasilabilir_mi(baslangic, hedef)
        print(ad, baslangic, "->", hedef, "ulaşılabilir:", var_mi)
```

### 7. A* İçin Sezgisel Kabul Edilebilirlik Notu

A*'ın en düşük maliyetli yolu kaçırmaması için `h(n) <= h*(n)` şartı sağlanmalıdır. Hazırlanan üç test haritasında her kenar maliyeti ortak alt sınır kuralına (`|Δx| + |Δy| + 10 * |Δkat| >= Öklid + 10 * |Δkat|`) uygun tutularak `sezgisel_uygunluk_kontrolu()` testinden geçirilmiştir. Ayrıca kod içinde `kenar_ekle(..., asgari_maliyet_kontrolu=True)` ve `dugum_ekle(..., uzerine_yaz=True)` bu ortak alt sınırı hem güncel maliyette hem `varsayilan_maliyet` üzerinde denetler; `0.001` tolerans nedeniyle kabul edilen kesirli maliyetleri de alt sınıra yükselterek saklar (`maliyet < alt_sinir` değerinin grafta kalmasını engeller). `koridor_yogunlugu_guncelle()` `asgari_maliyet` altına düşürmez ve `asansor_gecikmesi_uygula()` negatif gecikmeyi reddeder. Dolayısıyla A* optimumluk garantisi bu doğrulanmış haritalar ile korunan alt sınır kuralları üzerinde ve Modül 2'de `kat_carpani <= 10` seçildiği sürece geçerlidir.

### 8. `modules/modul1_ajan.py` Kod Parçalarının Açıklaması

Modülün içinde yazdığım her bölümün ne işe yaradığını kısaca özetledim:

- **Import ve yol ayarı (`try / except ImportError`):** BFS tabanlı erişim kontrollerinde kuyruğun başından hızlı eleman çekebilmek için `deque`, koordinat ve maliyetlerde sonlu sayı (`math.isfinite`) kontrolü için `math` kullandım. Dosyayı `main.py` yerine doğrudan `modules/modul1_ajan.py` olarak çalıştırdığımda Python üst klasördeki `models.py` dosyasını görmediği için `sys.path` listesine proje kök dizinini ekliyorum.
- **PEAS ve ortam fonksiyonları (`sistem_genel_peas_getir`, `ajan_peas_tablosunu_getir`, `ortam_karakterizasyonunu_getir`, `peas_ozetini_yazdir`):** İlk fonksiyon tüm sistemin özetini, ikincisi Triyaj, Kaynak ve Robot olmak üzere 3 alt ajanın ayrıntılı PEAS sözlüklerini ve seçim gerekçelerini döner (donanım sensörleri kavramsal tasarım, kod tarafı ise örnek veri simülasyonudur). Üçüncüsü 5 temel + 2 ek ortam özelliğini listeler, `peas_ozetini_yazdir` ise bunları döngüyle terminalde gösterir.
- **`HastaneGrafi.__init__` ve `id_duzenle`:** `dugumler` sözlüğünde `Dugum` nesnelerini, `komsuluk` içinde komşuları sıralı liste halinde, `dugum_detaylari` ve `kenar_detaylari` içinde de blok, bölge ve maliyet detaylarını tutuyorum. `id_duzenle()` küçük harfli, tireli, birden çok alt çizgili, çoklu boşluklu veya Türkçe karakterli düğüm adlarını tek formata çeker (yalnızca boşluk/alt çizgi/tire içeren girdiler boş `""` olur); takma ad izni açıksa kısa isimleri yalnızca hedef düğüm grafta varsa gerçek oda adına çevirir.
- **Düğüm ve kenar yönetimi (`_dugum_kopyala`, `_kenar_asgari_maliyeti`, `_alt_sinirla_dogrula`, `dugum_ekle`, `kenar_ekle`, `kenar_kaldir`):** `dugum_ekle(..., uzerine_yaz=False)` `Dugum` tipi ve boş olmayan `ad` kontrolünü yapar; boş ID, eksik/hatalı tipli koordinat veya kat değerini, izinsiz tekrarlanan ID'yi ve konum değiştiğinde bağlı kenarların hem güncel hem `varsayilan_maliyet` değerlerinde A* alt sınırını bozacak koordinat güncellemelerini grafa yazmadan `ValueError` ile engeller. Mevcut düğüm güncellenirken yalnızca çağrıda açıkça verilen metadata alanlarını değiştirir (yeni düğümde varsayılanları kullanır, `aciklama=""` verilince temizler) ve saklarken `_dugum_kopyala()` ile kopya alır. `kenar_ekle()`, koordinat güncellemesi ve `sezgisel_uygunluk_kontrolu()` aynı `_kenar_asgari_maliyeti` (`|Δx| + |Δy| + 10 * |Δkat|`) kuralını kullanır; denetim açıkken `0.001` tolerans nedeniyle kabul edilen kesirli maliyetler alt sınıra yükseltilerek saklanır. `kenar_kaldir()` ise komşuluk listesini bozmadan ilgili bağlantıyı siler.
- **Sorgu metotları (`dugum_getir`, `komsulari_getir`, `maliyet_getir`, `tum_dugumleri_getir`, `kata_gore_dugumler`, `dugum_detayi_getir`, `kenar_detayi_getir`, `tum_kenarlari_getir`, `kata_gore_kenarlar`, `dikey_kenarlari_getir`):** `dugum_getir()`, `tum_dugumleri_getir()` ve `kata_gore_dugumler()` iç veriyi korumak için `_dugum_kopyala()` ile kopya nesne döner. `komsulari_getir()` ve `maliyet_getir()` varsayılan sedye/steril filtrelerini destekler (`maliyet_getir()` varsayılanı tüm kenarlar için `False` tutularak geriye dönük uyumludur). `dikey_kenarlari_getir(sadece_sedye_uygun=False, steril_izin=True)` de aynı sedye ve steril filtrelerini destekler. `tum_kenarlari_getir()` yalnızca maliyet, `gecis_tipi` ve `sedye_uygun` yönünden birebir simetrik kenarları tek kayıt yapar.
- **Dinamik güncelleme metotları (`koridor_yogunlugu_guncelle`, `_gecerli_asansor_saftlari`, `asansor_arizasi_uygula`, `asansor_gecikmesi_uygula`, `maliyetleri_sifirla`):** `koridor_yogunlugu_guncelle()` ve `asansor_gecikmesi_uygula()` negatif değerleri reddeder, `varsayilan_maliyet` üstüne ekler ve `asgari_maliyet` altına indirmez. `_gecerli_asansor_saftlari()` ile yalnızca farklı katlar arasındaki tanımlı şaft adları (`ACIL_ASANSOR`, `GENEL_ASANSOR`, `B_ASANSOR`) kabul edilir; boş veya geçersiz adda `0` döner ve graf değişmez. Tam arıza durumunda `asansor_arizasi_uygula()` ilgili dikey şaftı tamamen kapatır (`kat_kaynak != kat_hedef` koşuluyla yalnızca dikey şaft kenarlarına etki eder ve etkilenen yönlü kenar sayısını döner); `maliyetleri_sifirla()` açık kenarların maliyetini başa alır.
- **Bağlılık ve sezgisel kontrolleri (`ulasilabilir_mi`, `ulasilamayan_dugumleri_getir`, `graf_bagli_mi`, `sezgisel_uygunluk_kontrolu`):** `deque` tabanlı BFS ile iki düğüm arasında yol olup olmadığını ve karantina gibi durumlarda izole kalan düğümleri bulur. `graf_bagli_mi(baslangic_id=None, ..., guclu_baglilik=True)` geçersiz bir başlangıç ID verildiğinde `False` döner, `None` ise `"ACIL_GIRIS"` veya ilk düğümden ileri ve ters BFS ile güçlü bağlılığı denetler. `sezgisel_uygunluk_kontrolu(kat_carpani=10)` geçersiz/negatif `kat_carpani` için `ValueError` verir ve tüm kenarlarda hem güncel maliyeti hem de `varsayilan_maliyet` değerini ortak `|Δx| + |Δy| + |Δkat| * kat_carpani` alt sınırına karşı doğrudan denetler.
- **Özet ve harita üreticiler (`graf_ozeti_getir`, `kat_planini_yazdir`, `varsayilan_graf_olustur`, `alternatif_guzergah_grafi_olustur`, `baglantisiz_karantina_grafi_olustur`, `test_haritalarini_getir`, `ornek_kullanim_goster`):** `graf_ozeti_getir()` `tum_kenarlari_getir()` üzerinden tutarlı düğüm/kenar sayısı çıkarır ve personel merdiveni sayımını `gecis_tipi == "personel_merdiveni"` üzerinden hesaplar. Harita üreticiler normal, `ACIL_ASANSOR` kapalı/yoğun ve B Blok karantinalı 3 senaryoyu kurar; `ornek_kullanim_goster()` eksik düğüm durumunda hata vermeden uyarı basar.

