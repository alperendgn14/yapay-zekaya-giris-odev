# Akıllı Hastane ve Otonom Acil Müdahale Sistemi — Bütünleşik Teknik Rapor

**Ders:** ISE 315 - Yapay Zekaya Giriş  
**Konu:** Akıllı Hastane ve Otonom Acil Müdahale Sistemi  
**Proje Kök Belgesi:** `README.md`  

## Özet

Bu teknik rapor, acil servis süreçlerindeki klinik önceliklendirme, kısıtlı hastane kaynağı dağıtımı ve hastane içi otonom sevk problemlerini tek bir karar destek platformunda çözen **Akıllı Hastane ve Otonom Acil Müdahale Sistemi**nin tasarımını, gerçeklemesini ve deneysel doğrulamasını sunmaktadır. Sistem harici yapay zeka veya görselleştirme kütüphanesi kullanılmadan saf Python ile sıfırdan geliştirilmiştir. Mimari; (i) 2 bloklu, 3 katlı, 30 düğümlü ve 39 bağlantılı hastane yerleşkesi durum uzayı grafını ve PEAS ajan analizini, (ii) sıfırdan veri yapılarıyla (`Kuyruk`, `Yigin`, `OncelikKuyrugu`) gerçeklenen beş rota arama algoritmasını (BFS, DFS, UCS, Greedy ve $A^*$), (iii) bağımsız kaynak havuzları üzerinde sıfır toplamlı Minimax ve $\alpha-\beta$ budama tabanlı kaynak tahsisini, (iv) 22 IF-THEN kuralı ve ileri zincirleme/Modus Ponens ile çalışan açıklanabilir çıkarım motorunu, (v) 10 kurallı Mamdani bulanık mantık triyaj denetleyicisini ve (vi) gerçek zamanlı Tkinter karar destek arayüzünü merkezi bir orkestratör (`SistemOrtak`) etrafında birleştirmektedir. Doğrulama testlerinde $A^*$ algoritması UCS ile aynı optimal transfer maliyetini (`111.0`) %30–%53 daha az düğüm genişleterek bulmuş, Alfa-Beta budama karar kalitesini bozmadan ortalama %46.63 (en yüksek %54.35) düğüm tasarrufu sağlamıştır.

## Ekip Görev Dağılımı ve Dosya Sorumluluk Tablosu

| No | İsim Soyisim | Öğrenci No | Görev / Rol | Sorumlu Olduğu Dosya(lar) | Çalışma Dalı (Branch) | Sorumluluk Kapsamı |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Muhammet Alperen Doğan** | `B241200010` | Proje Koordinatörü ve Sistem Mimarı | `models.py`, `ortak.py`, `main.py`, `test_senaryolari.py` | `main` | Ortak veri sınıfları, modüller arası veri akışı, PR denetimi ve birleştirme |
| **2** | **Metehan Şahin** | `B251200353` | Ajan ve Durum Uzayı Modelleme Uzmanı (PEAS) | `modules/modul1_ajan.py` | `feat/modul1-ajan-graf` | PEAS tablosu, ortam karakterizasyonu ve hastane grafı $G=(V,E)$ |
| **3** | **Hüseyin Sahillioğulları** | `B241200063` | Bilgisiz Arama Algoritmaları | `modules/modul2_bilgisiz.py` | `feat/modul2-bilgisiz` | `OPEN`/`CLOSED` listeleriyle BFS, DFS ve UCS algoritmaları |
| **4** | **Ahmed Al-shakaa** | `B221200566` | Bilgili Arama Algoritmaları | `modules/modul2_bilgili.py` | `feat/modul2-bilgili` | Manhattan & Kuş Uçuşu sezgisel fonksiyonları $h(n)$, Greedy ve $A^*$ |
| **5** | **Eren Utku Çakar** | `B241200056` | Rekabetçi Arama ve Minimax | `modules/modul3_minimax.py` | `feat/modul3-minimax` | Sıfır toplamlı kaynak paylaşım oyun ağacı ve düğüm sayacıyla Minimax |
| **6** | **Yavuz Selim Erim** | `B241200024` | Alfa-Beta Budama ve Performans Analizi | `modules/modul3_alfabeta.py` | `feat/modul3-alfabeta` | Statik değerlendirme fonksiyonu, $\alpha-\beta$ budama ve tasarruf oranı |
| **7** | **Said Abou Allail** | `B221200571` | Mantıksal Bilgi Tabanı ve IF-THEN Kuralları | `modules/modul4_kurallar.py` | `feat/modul4-bilgi-tabani` | Tıbbi olgular, 22 IF-THEN kuralı ve çakışma öncelikleri |
| **8** | **Agah Faruk Küçük** | `B241200004` | Çıkarım Motoru ve Açıklama Mekanizması | `modules/modul4_cikarim.py` | `feat/modul4-cikarim` | İleri zincirleme motoru ve adım adım "Neden-Sonuç" açıklaması |
| **9** | **Yusuf İslam Kaya** | `B241200030` | Bulanık Mantık ve Matematiksel Modelleme | `modules/modul5_fuzzy.py` | `feat/modul5-fuzzy` | Üçgen/yamuk üyelik fonksiyonları, Mamdani çıkarımı ve Centroid hesabı |
| **10** | **Zehra Ebrar Erbağ** | `B241200043` | Grafik Arayüz, Entegrasyon ve Test | `gui/app.py` | `feat/gui-entegrasyon` | Canlı demo arayüzü, karşılaştırma tabloları ve uçtan uca test |

## İçindekiler

* **Özet**
* **Giriş**
1. **Sistem Mimarisi, Ortak Veri Modelleri ve Merkezi Orkestrasyon** (`main.py`, `models.py`, `ortak.py`)
2. **Ajan Mimarisi (PEAS), Ortam Analizi ve Durum Uzayı Grafı** (Modül 1)
3. **Bilgisiz Arama Algoritmaları: BFS, DFS ve UCS** (Modül 2A)
4. **Bilgili (Sezgisel) Arama Algoritmaları: Greedy ve $A^*$** (Modül 2B)
5. **Rekabetçi Arama ve Minimax ile Kaynak Paylaşımı** (Modül 3A)
6. **Alfa-Beta Budama, Statik Değerlendirme ve Performans Analizi** (Modül 3B)
7. **Mantıksal Bilgi Tabanı ve IF-THEN Kural Tasarımı** (Modül 4A)
8. **Çıkarım Motoru, İleri Zincirleme ve Açıklanabilirlik** (Modül 4B)
9. **Bulanık Mantık (Mamdani) Triyaj Denetleyicisi** (Modül 5)
10. **Grafik Arayüz (GUI), Sistem Entegrasyonu ve Uçtan Uca Test**
11. **Genel Mimari Değerlendirme, Sınırlılıklar ve Geliştirme Önerileri**
* **Kaynakça**
* **Ek A. Hastane Yerleşkesi Kat Planları, Düğüm/Kenar Tabloları ve Graf Entegrasyon Arayüzü**

---

## Giriş

Acil servis yönetimi; belirsiz klinik bulgular altında hızlı ön tanı koyma, keskin sınırlarla ayrılamayan yaşamsal parametreleri puanlama, yoğun bakım yatağı ve ameliyathane gibi kısıtlı kaynakları acil vakalar ile planlı operasyonlar arasında adil biçimde paylaştırma ve hastayı çok katlı hastane yerleşkesi içinde en düşük geçiş maliyetiyle hedef birime ulaştırma gibi birbirine sıkı bağlı karar problemlerini barındırır. Bu aşamalardan herhangi birinde yaşanan gecikme, tutarsızlık veya açıklanamayan bir yönlendirme doğrudan klinik risk üretir.

Bu projenin amacı, söz konusu uçtan uca acil müdahale zincirini tek bir yapay zeka paradigmasına sıkıştırmak yerine her alt problemi doğasına en uygun yöntemle modelleyen **hibrit ve çoklu ajanlı bir karar destek sistemi** geliştirmektir. Proje kapsamında:

* **Sembolik mantık** (Modül 4) kesin tıbbi kurallarla ön tanı ve gerekçeli hedef birim önerisi üretir,
* **Bulanık mantık** (Modül 5) sürekli vital bulgulardaki sınır belirsizliğini `0–100` aciliyet skoruna dönüştürür,
* **Rekabetçi oyun arama** (Modül 3) kısıtlı yatak/ameliyathane/ekip kapasitesinde acil talep ile planlı operasyon dengesini Minimax ve Alfa-Beta budama ile çözer,
* **Durum uzayı ve graf arama** (Modül 1 ve Modül 2) 3 katlı yerleşke üzerinde sedye ve steril geçiş kısıtlarına uyarak beş farklı arama algoritmasını karşılaştırır,
* **Çekirdek orkestrasyon ve görsel arayüz** (`models.py`, `ortak.py`, `main.py`, `gui/app.py`) tüm bu katmanları standart veri sözleşmeleriyle tek bir canlı ekranda birleştirir.

Raporun izleyen bölümlerinde öncelikle çekirdek yazılım mimarisi ve veri sözleşmesi (Bölüm 1), ardından beş yapay zeka modülünün teorik modelleri, algoritmaları ve deneysel doğrulamaları (Bölüm 2–9), grafik arayüz ile uçtan uca entegrasyon sonuçları (Bölüm 10), genel mimari değerlendirme (Bölüm 11), kaynakça ve yerleşke grafının tam referans tabloları (Ek A) sunulmaktadır.

---

## 1. Sistem Mimarisi, Ortak Veri Modelleri ve Merkezi Orkestrasyon

> **Sorumlu Üye:** Muhammet Alperen Doğan (1. Üye, `B241200010`) | **Kaynak Dosyalar:** `main.py`, `models.py`, `ortak.py`, `test_senaryolari.py`

### 1.1. Katmanlı Çekirdek Mimari

**Akıllı Hastane ve Otonom Acil Müdahale Sistemi**, 10 kişilik proje ekibi tarafından ayrı geliştirme dallarında oluşturulan beş yapay zeka modülünü (PEAS/graf modelleme, bilgisiz ve bilgili rota arama, Minimax ve Alfa-Beta kaynak tahsisi, kural tabanlı çıkarım motoru, Mamdani bulanık mantık triyajı) ve bir grafik kullanıcı arayüzünü tek bir bütünleşik karar destek platformunda birleştirir.

Paralel geliştirme sürecinde birleştirme çakışmalarını önlemek, döngüsel bağımlılıkları engellemek ve tüm modüller arasında tek tip veri akışı sağlamak amacıyla çekirdek omurga üç sorumluluk katmanına ayrılmıştır. Sistemin tamamı saf Python ve standart kütüphaneler (`tkinter`, `math`, `time`, `random`, `collections`) kullanılarak harici yapay zeka veya görselleştirme kütüphanesi olmadan sıfırdan geliştirilmiştir.

**Tablo 1.1 - Çekirdek Mimari Dosyalarının Sorumluluk Özeti**

| Çekirdek Dosya | Satır | Mimari Desen / Rol | Temel Sorumluluk |
| :--- | :---: | :--- | :--- |
| `models.py` | 84 | Veri Sözleşmesi (*DTO / Domain Model*) | Tüm modüllerin paylaştığı 7 temel veri sınıfını ve sıfır bağımlılıklı veri şemalarını tanımlar. |
| `ortak.py` | 49 | Merkezi Orkestratör (*Facade / Pipeline*) | `SistemOrtak` sınıfı üzerinden 5 yapay zeka modülünü 4 aşamalı deterministik analiz akışında birleştirir. |
| `main.py` | 17 | Bileşim Kökü (*Composition Root / Entry*) | Graf, başlangıç kaynak kapasitesi ve test vakalarını oluşturup `SistemOrtak` ve GUI katmanına enjekte ederek uygulamayı başlatır. |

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

### 1.2. Ortak Veri Modelleri ve Sözleşme Katmanı (`models.py`)

`models.py` bağımlılık grafının en alt (yaprak) katmanında yer alır ve hiçbir proje modülünü içe aktarmaz. Böylece tüm modüller döngüsel içe aktarma riski olmadan aynı veri sınıflarını paylaşır ve gevşek bağlılık (*loose coupling*) korunur.

**Tablo 1.2 - `models.py` Sınıf Envanteri ve Üretici–Tüketici Matrisi**

| # | Sınıf Adı | Kategori | Üretici(ler) | Tüketici(ler) |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `Hasta` | Girdi Alan Modeli | `test_senaryolari.py`, `gui/app.py` | `ortak.py`, Modül 4, Modül 5, `gui/app.py` |
| 2 | `HastaneDurumu` | Ortam / Kaynak Durumu | `test_senaryolari.py`, `gui/app.py`, `kopyala()` | `ortak.py`, Modül 3, `gui/app.py` |
| 3 | `CikarimSonucu` | Modül 4 Çıktı DTO | `modules/modul4_cikarim.py` | `ortak.py`, Modül 3 (`hedef_birim`), `gui/app.py` |
| 4 | `BulanikSonuc` | Modül 5 Çıktı DTO | `modules/modul5_fuzzy.py` | `ortak.py`, Modül 3 (`aciliyet_puani`), `gui/app.py` |
| 5 | `KaynakKarari` | Modül 3 Çıktı DTO | `modules/modul3_minimax.py`, `modul3_alfabeta.py` | `ortak.py`, Modül 2 (`atanan_birim`), `gui/app.py`, `test_senaryolari.py` |
| 6 | `Dugum` | Graf Düğüm Modeli | `modules/modul1_ajan.py` | Modül 1 (`HastaneGrafi`), Modül 2 ($h(n)$), `gui/app.py` |
| 7 | `AramaSonucu` | Modül 2 Çıktı DTO | `modules/modul2_bilgisiz.py`, `modul2_bilgili.py` | `ortak.py`, `gui/app.py` |

#### `Hasta` ve `HastaneDurumu` Girdi Modelleri

`Hasta` sınıfı acil servise başvuran hastanın demografik, yaşamsal, semptomatik, laboratuvar ve konum verilerini tek yapıda toplar:

**Tablo 1.3 - `Hasta` Sınıfı Nitelik Tanımları**

| Nitelik | Tip | Birim / Aralık | Modüllerdeki Kullanımı |
| :--- | :--- | :--- | :--- |
| `hasta_id`, `ad_soyad` | `str` | Örn. `"H-001"`, `"Ali Veli"` | Vaka kimliği, CLI çıktısı ve GUI başlıkları. |
| `yas` | `int` | Yıl | Modül 4'te `yas >= 65` (`ileri_yas`), Modül 5'te yaş risk kuralı (`K10`). |
| `ates` | `float` | $^\circ\text{C}$ | Modül 4'te `ates >= 38.0`, Modül 5'te üyelik fonksiyonları. |
| `nabiz` | `int` | atım/dk | Modül 4'te taşikardi/bradikardi, Modül 5'te nabız üyeliği. |
| `buyuk_tansiyon`, `kucuk_tansiyon` | `int` | mmHg (sistolik/diyastolik) | Modül 4'te hipertansiyon/kriz/hipotansiyon, Modül 5'te tansiyon üyeliği. |
| `agri_seviyesi` | `int \| float` | `0`–`10` | Modül 4'te orta/şiddetli ağrı, Modül 5'te ağrı üyeliği. |
| `gogus_agrisi` | `bool` | `True` / `False` | Modül 4'te akut koroner sendrom zinciri (`K03`, `K04`), Modül 5'te `K9`. |
| `tahlil_sonuclari` | `dict` | Örn. `{"troponin": 0.8, "ckmb": 12, "wbc": 11400}` | Modül 4'te sayısal eşik kontrolü (`troponin`, `ckmb`, `wbc`). |
| `bulundugu_konum` | `str` | Düğüm ID (örn. `"ACIL_GIRIS"`) | `ortak.py` Adım 4'te 5 arama algoritmasının başlangıç düğümü. |

`HastaneDurumu` sınıfı ise hastanenin anlık kısıtlı kaynak kapasitelerini dört tamsayı sayaçla (`bos_ybu_yatagi`, `bos_ameliyathane`, `musait_cerrahi_ekip`, `planli_ameliyat_sayisi`) temsil eder. İçerdiği `kopyala()` metodu **Savunmacı Kopyalama (*Prototype*)** desenini $O(1)$ maliyetle uygular:

* **Oyun Ağacı Dallanması (Modül 3):** Minimax ve Alfa-Beta algoritmaları derinlik boyunca rakip hamleleri (`MAX`/`MIN`) simüle ederken gerçek kaynak sayaçlarının bozulmasını engeller.
* **Yan Etkisiz GUI Simülasyonu (`gui/app.py`):** Modül 3 tahsis sırasında `HastaneDurumu` nesnesini yerinde güncellediği için arayüz her analizden önce `kopyala()` ile izole bir kopya oluşturur.

#### Çıktı DTO ve Graf Modelleri

**Tablo 1.4 - Çıktı DTO ve Graf Sınıflarının Özeti**

| Sınıf | Temel Nitelikler | Teknik Rolü ve Özel Mantığı |
| :--- | :--- | :--- |
| `CikarimSonucu` | `on_tanilar`, `hedef_birim`, `aciklama_izleri` | Modül 4'ün tekrarsız ön tanı listesini, kazanan hedef birimi (`str \| None`) ve adım adım Modus Ponens gerekçelerini taşır. |
| `BulanikSonuc` | `aciliyet_puani`, `risk_seviyesi`, `uyelik_degerleri` | Modül 5'in `0–100` sürekli aciliyet skorunu, kategorik risk etiketini (`Düşük`, `Orta`, `Yüksek`, `Kritik`) ve üyelik dereceleri sözlüğünü taşır. |
| `KaynakKarari` | `tahsis_edildi_mi`, `atanan_birim`, `fayda_puani`, `minimax_dugum_sayisi`, `alfabeta_dugum_sayisi`, `budama_orani` | Modül 3'ün nihai birim atamasını ve Minimax–Alfa-Beta kıyaslamasını tutar; `budama_orani` değerini `_hesapla_budama_orani()` metoduyla kurucu içinde otomatik türetir. |
| `Dugum` | `dugum_id`, `ad`, `x`, `y`, `kat` | 30 düğümlü, 3 katlı yerleşke grafının yapı taşıdır. `(x, y, kat)` üçlüsü hem Modül 2 sezgisel fonksiyonlarına hem de GUI harita ölçeklemesine kaynaklık eder. |
| `AramaSonucu` | `algoritma_adi`, `rota`, `toplam_maliyet`, `genisletilen_dugum_sayisi`, `islem_suresi_ms` | BFS, DFS, UCS, Greedy ve $A^*$ çıktılarının kıyaslanabilir ortak şemasıdır. `modul2_bilgili.py`, donmuş sözleşmeye dokunmadan dinamik `closed_listesi` alanını ekleyerek genişletilebilirlik sağlar. |

`KaynakKarari._hesapla_budama_orani()` metodu, sıfıra bölme (`ZeroDivisionError`) koruması altında budama tasarruf yüzdesini hesaplar:

$$
\text{Budama Oranı (\%)} =
\begin{cases}
0.0, & N_{\text{MM}} = 0 \\
\operatorname{round}\!\left(\dfrac{N_{\text{MM}} - N_{\text{AB}}}{N_{\text{MM}}} \times 100,\; 2\right), & N_{\text{MM}} > 0
\end{cases}
$$

### 1.3. Merkezi Orkestratör ve Veri Akışı (`ortak.py`)

`ortak.py` içinde tanımlanan `SistemOrtak` sınıfı **Cephe (*Facade*)** ve **Orkestratör (*Orchestrator*)** desenlerini uygular. Kurucu metot (`__init__(self, hastane_grafi: HastaneGrafi, hastane_durumu: HastaneDurumu)`) bağımlılık enjeksiyonu ile grafı ve kaynak durumunu dışarıdan alır; böylece aynı orkestratör farklı harita ve kapasite senaryolarıyla kod değişikliği olmadan çalıştırılabilir.

`vaka_analiz_et(self, hasta: Hasta) -> dict` metodu beş yapay zeka modülünü dört ardışık aşamada işletir:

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

* **Karar Birleştirme ve Hedef Tutarlılığı:** Adım 1 (sembolik çıkarım) ve Adım 2 (bulanık triyaj) birbirinden veri bağımsız çalışır ve çıktıları Adım 3'te (`kaynak_tahsis_et`) mevcut hastane kapasitesiyle birleştirilir. Adım 4'te arama hedefi olarak Modül 4'ün ham önerisi değil, Modül 3'ün gerçek kapasiteye göre onayladığı veya alternatif olarak atadığı `kaynak_karari.atanan_birim` kullanılır; böylece dolu bir birime sedye rotası çizilmesi önlenir.
* **Durum Yönetimi ve Uç Durumlar:** `kaynak_tahsis_et()` tahsis gerçekleştiğinde `self.durum` sayaçlarını yerinde (*in-place*) azaltır. Bu davranış `test_senaryolari.py` içerisindeki ardışık CLI simülasyonunda kaynak tükenmesini gerçekçi biçimde yansıtırken, `gui/app.py` her analiz öncesi `kopyala()` alarak tekil değerlendirmeyi yan etkisiz tutar. Kapasite tamamen tükendiğinde (`atanan_birim = None`) `HastaneGrafi.id_duzenle(None)` boş dize (`""`) döndürdüğü için 5 arama fonksiyonu hata fırlatmadan boş rota (`rota=[]`, `toplam_maliyet=float("inf")`) üretir.

**Tablo 1.5 - `SistemOrtak.vaka_analiz_et()` Birleşik Dönüş Sözlüğü**

| Anahtar | Değer Tipi | Açıklama | Tüketici Katmanlar |
| :--- | :--- | :--- | :--- |
| `"hasta"` | `Hasta` | Analiz edilen orijinal hasta nesnesi | GUI bağlam bilgisi |
| `"cikarim"` | `CikarimSonucu` | Ön tanılar, önerilen hedef birim ve kural gerekçe izleri | GUI *Ön Tanı* kartı |
| `"bulanik"` | `BulanikSonuc` | `0–100` aciliyet puanı, risk etiketi ve üyelik değerleri | GUI *Triyaj* kartı, `test_senaryolari.py` |
| `"kaynak"` | `KaynakKarari` | Tahsis onayı, atanan birim, fayda ve budama metrikleri | GUI *Kaynak* kartı, `test_senaryolari.py` |
| `"arama_sonuclari"` | `list[AramaSonucu]` | BFS, DFS, UCS, Greedy ve $A^*$ kıyaslama sonuçları | GUI *Tablo* ve *Harita* sekmeleri |

### 1.4. Uygulama Giriş Noktası ve Başlatma Mimarisi (`main.py`)

`main.py` (17 satır), projenin tek resmi başlatma noktasıdır. Alt yapay zeka modüllerini (Modül 2–5) ve `models.py` dosyasını doğrudan içe aktarmadan yalnızca dört üst düzey bileşeni birleştirerek katman izolasyonunu korur:

**Tablo 1.6 - `main.py` Beş Adımlı Başlatma Akışı**

| Adım | İfade | Üretilen Bileşen | Sistemdeki İşlevi |
| :---: | :--- | :--- | :--- |
| **1** | `graf = varsayilan_graf_olustur()` | `HastaneGrafi` | 3 katlı, 2 bloklu ve 30 düğümlü hastane grafını oluşturur. |
| **2** | `hastane_durumu = ornek_hastane_durumu_getir()` | `HastaneDurumu` | Kısıtlı kaynak senaryosunu yükler (`YBÜ=1, Ameliyathane=1, Ekip=2, Planlı=3`). |
| **3** | `test_vakalari = test_vakalarini_getir()` | `list[Hasta]` | Kritik (`H-001`), orta (`H-002`) ve düşük (`H-003`) riskli üç referans hastayı yükler. |
| **4** | `koordinator = SistemOrtak(graf, hastane_durumu)` | `SistemOrtak` | Grafı ve başlangıç kaynak durumunu merkezi orkestratöre enjekte eder. |
| **5** | `arayuzu_baslat(koordinator, test_vakalari)` | GUI Olay Döngüsü | Tkinter penceresini açar, `H-001` vakası için ilk uçtan uca analizi otomatik başlatır ve `mainloop` döngüsüne girer. |

Dosya sonundaki `if __name__ == "__main__": main()` koruması, `main.py` başka bir modül veya test aracı tarafından içe aktarıldığında grafik pencerenin istemsiz açılmasını önler. Sistem proje kök dizininden üç farklı modda çalıştırılabilir:

**Tablo 1.7 - Sistem Çalıştırma Modlarının Karşılaştırması**

| Komut | Hedef Dosya | Çalışma Biçimi | Kullanım Amacı |
| :--- | :--- | :--- | :--- |
| `python main.py` | `main.py` | Tam Sistem (GUI) | Önerilen ana giriş noktası; graf, kaynak durumu ve test vakalarını tek merkezden kurup GUI'ye aktarır. |
| `python gui/app.py` | `gui/app.py` | Bağımsız GUI | Parametresiz çağrıda GUI kendi varsayılan graf ve `SistemOrtak` örneğini oluşturur. |
| `python test_senaryolari.py` | `test_senaryolari.py` | Komut Satırı (CLI) | Grafik arayüz açmadan 3 referans vaka üzerinde ardışık analiz yapıp konsol özeti üretir. |

*(Uçtan uca entegrasyon ve 3 referans vaka doğrulama sonuçları Bölüm 10.5'te ayrıntılı olarak sunulmaktadır.)*

---

## 2. Ajan Mimarisi (PEAS), Ortam Analizi ve Durum Uzayı Grafı (Modül 1)

> **Sorumlu Üye:** Metehan Şahin (2. Üye, `B251200353`) | **Kaynak Dosya:** `modules/modul1_ajan.py` | **Ek Kat Planları ve Tablolar:** Ek A

### 2.1. Sistem Mimarisi ve Alt Ajanlar

Acil servise bir hasta girdiğinde ilk klinik değerlendirmeden boş yatak veya ameliyathane tahsisine, oradan da hastanın ilgili birime taşınmasına kadar olan süreç `SistemOrtak.vaka_analiz_et(hasta)` üzerinden yürür. Her aşamanın kullandığı sensörler, ürettiği aksiyonlar ve ölçtüğü başarı ölçütleri farklı olduğundan sistem birbirini besleyen üç alt ajana ayrılmıştır:

1. **Akıllı Triyaj ve Klinik Karar Ajanı (Modül 4 ve 5):** `Hasta` nesnesinden yaşamsal bulguları ve tahlil değerlerini alır. Kural tabanlı çıkarım (`cikarim_yap`) ile ön tanıları ve önerilen hedef birimi belirler, bulanık mantık denetleyicisi (`bulanik_triyaj_hesapla`) ile `0–100` arası aciliyet puanı üretir.
2. **Acil Müdahale ve Kaynak Koordinasyon Ajanı (Modül 3):** Triyajdan gelen aciliyet puanını ve hedef birim talebini `HastaneDurumu` içindeki kısıtlı kaynaklarla birlikte ele alır. Acil Vaka Triyaj Masası ile Planlı Operasyon Yönetimi arasındaki çatışmayı Minimax ve Alfa-Beta budama ile çözüp nihai `atanan_birim` kararını verir.
3. **Otonom Sedye ve İlaç Transfer Robotu (Modül 1 ve 2):** Hastanın bulunduğu başlangıç noktasından (`ACIL_GIRIS` vb.) atanan hedef birime giden rotayı 3 katlı ve 2 bloklu hastane grafı $G = (V, E)$ üzerinde BFS, DFS, UCS, Greedy Best-First ve $A^*$ algoritmalarıyla hesaplar.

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

### 2.2. PEAS Analizi ve Gerekçeleri

PEAS tablolarında yer alan canlı hasta monitörü, LiDAR, RFID ve fiziksel sedye/robot hareketleri akıllı hastane mimarisinin kavramsal bileşenleridir. Çalışan Python prototipinde ise bu algılayıcılar ve fiziksel hareketler örnek `Hasta` / `HastaneDurumu` verileri ve güncellenen graf maliyetleri üzerinden simüle edilmektedir.

**Tablo 2.1 - Bütünleşik Sistem PEAS Özeti (`sistem_genel_peas_getir`)**

| Bileşen | Tanım | Seçim Gerekçesi |
| :--- | :--- | :--- |
| **P (Performans Ölçütü)** | Kritik hastaları doğru birime en kısa sürede ve yüksek doğrulukla ulaştırmak, kısıtlı yatak/ameliyathane kullanımında faydayı artırmak ve verilen kararları açıklanabilir üretmek. | Acilde vakayı geciktirmek ya da yanlış servise yönlendirmek yüksek risk taşır. Başarı yalnızca hızla değil doğruluk ve açıklanabilirlikle birlikte ölçülmelidir. |
| **E (Ortam)** | Acil servis, 3 katlı ve 2 bloklu hastane yerleşkesi, anlık boş yatak ve ekip kapasitesi, hastaların vital/tahlil verileri ve koridor trafiği. | Kararları tıbbi bulgular, boş yatak/ekip kapasitesi ve bina içi fiziksel trafik eş zamanlı etkilediği için ortam bu üç katmanı kapsar. |
| **A (Eyleyiciler)** | Ön tanı ve triyaj etiketi atama, yatak/ameliyathane tahsis kararı verme, planlı operasyonu koruma ya da erteleme, transfer robotu için rota çıkarma. | Sistem dış ortamı yalnızca uyarı üreterek değil; klinik yönlendirme, kaynak ayırma ve transfer aksiyonlarıyla etkiler. |
| **S (Sensörler)** | Simülasyonda: `Hasta` ve `HastaneDurumu` nesne alanları, `HastaneGrafi` düğüm/maliyet verileri. (Kavramsal donanım karşılığı: vital monitörler, laboratuvar sistemleri, kaynak doluluk ekranları, konum/engel sensörleri ve asansör durum sinyali.) | Doğru karar için hasta cihazlarından, hastane kaynak yönetiminden ve koridor algılayıcılarından eş zamanlı veri alınmalıdır. |

**Tablo 2.2 - Akıllı Triyaj ve Klinik Karar Ajanı (Model + Fayda Tabanlı Hibrit)**

| Bileşen | Tanım | Seçim Gerekçesi |
| :--- | :--- | :--- |
| **P (Performans Ölçütü)** | Kritik vakaları (kırmızı alan) kaçırmadan yakalama, ön tanıların tahlillerle tutarlı olması, `0–100` bulanık puanın gerçek riske uyması ve adım adım gerekçe üretebilme. | Ağır hastayı düşük riskli olarak yeşil alana yönlendirmek en kritik hatadır; klinik güven için kararın gerekçesi görünür olmalıdır. |
| **E (Ortam)** | Acil triyaj masası; hastanın vital bulguları, tahlil sonuçları, tıbbi kurallar ve keskin sınırı olmayan semptom aralıkları (`Hasta`, `CikarimSonucu`, `BulanikSonuc`). | $37.9^\circ\text{C}$ ile $38.1^\circ\text{C}$ ateş arasında keskin bir sınır yoktur; ortam hem kesin IF-THEN kuralları hem bulanık aralıklar içerir. |
| **A (Eyleyiciler)** | Ön tanı listesi çıkarma, risk seviyesi (`Düşük/Orta/Yüksek/Kritik`) belirleme, hedef klinik birim seçme ve neden-sonuç açıklama izi oluşturma. | Bu ajan fiziksel taşıma yapmaz; sonraki aşamaları tetikleyecek klinik karar ve öncelik etiketi üretir. |
| **S (Sensörler)** | Simülasyonda: `Hasta` sınıfındaki ateş, nabız, tansiyon, ağrı, göğüs ağrısı ve tahlil alanları. (Kavramsal donanım karşılığı: ateş ölçer, EKG/nabız monitörü, tansiyon cihazı ve laboratuvar analizörleri.) | `models.py` içindeki `Hasta` alanları doğrudan bu klinik sensör girdilerine karşılık gelir. |

**Tablo 2.3 - Acil Müdahale ve Kaynak Koordinasyon Ajanı (Fayda Tabanlı ve Rekabetçi)**

| Bileşen | Tanım | Seçim Gerekçesi |
| :--- | :--- | :--- |
| **P (Performans Ölçütü)** | Kısıtlı YBÜ yatağı, ameliyathane ve cerrahi ekip dağıtımında yüksek fayda skoru üretme; kritik hastayı bekletmeden planlı ameliyatları dengede tutma ve Alfa-Beta ile yüksek budama oranı (%) yakalama. | Her talebe onay verilemez; acil hasta ile planlı operasyon arasında denge kurulmalı ve oyun ağacı gereksiz dallardan arındırılmalıdır. |
| **E (Ortam)** | Anlık boş YBÜ yatağı, boş ameliyathane, müsait cerrahi ekip sayısı, planlı operasyon yükü ve Acil Triyaj Masası ile Planlı Operasyon Yönetimi arasındaki rekabet (`HastaneDurumu`, `KaynakKarari`). | Modül 3 sıfır toplamlı iki oyunculu problem olduğundan ortamın odağı kısıtlı kaynaklar üzerindeki çatışmadır. |
| **A (Eyleyiciler)** | Yatak veya ameliyathane tahsisini onaylama ya da reddetme, ayrı kaynak havuzuna sahip alternatif birime yönlendirme, gerekirse planlı ameliyatı erteleme. | Kaynak yöneticisinin sahaya etkisi birim atama ve ameliyat takvimini güncelleme kararlarıdır. |
| **S (Sensörler)** | Simülasyonda: `HastaneDurumu` kaynak sayaçları, `BulanikSonuc.aciliyet_puani` ve `CikarimSonucu.hedef_birim` girdileri. (Kavramsal donanım karşılığı: hastane kaynak yönetim ve ameliyat takvimi sistemi.) | Tahsis kararı hem eldeki boş kapasiteyi hem de gelen vakanın aciliyet derecesini birlikte gerektirir. |

**Tablo 2.4 - Otonom Sedye ve İlaç Transfer Robotu (Hedef Tabanlı + Maliyet Duyarlı)**

| Bileşen | Tanım | Seçim Gerekçesi |
| :--- | :--- | :--- |
| **P (Performans Ölçütü)** | Başlangıçtan hedef birime ulaşma başarısı, en düşük toplam geçiş maliyeti $g(n)$ (eşdeğer transfer süresi/puanı = mesafe + yoğunluk + asansör), sıfır sedye/steril kural ihlali ve $A^*$ ile daha az düğüm genişletme. | En az düğümden geçen yol kalabalıksa hastayı geciktirir; dolayısıyla maliyet $g(n)$, kural uyumu ve genişletilen düğüm sayısı birlikte ölçülmelidir. |
| **E (Ortam)** | 2 bloklu ve 3 katlı akıllı hastane yerleşke grafı $G=(V,E)$; ayrı transfer koridorları, zemin ana holü, 1. kat geçiş köprüsü, 3 ayrı asansör çekirdeği ve 2 personel acil merdiveni. | Gerçek hastaneler düz tek katlı ızgaralar değildir; klinik odalardan ayrı transfer koridorları, blok köprüleri, asansörler ve steril hatlar bulunur. |
| **A (Eyleyiciler)** | Simülasyonda: geçerli komşu düğüm seçimi ve sedye/steril kısıtlı rota üretimi (`sadece_sedye_uygun`, `steril_izin` filtreleriyle). (Kavramsal donanım: robot sürüş/dönüş eyleyicileri ve kartlı kapı geçiş isteği.) | Graf katmanında geçerli geçiş seçimleri `komsulari_getir()` filtreleriyle sınırlandırılır; fiziksel motor ve kapı kontrolü kavramsal katmandadır. |
| **S (Sensörler)** | Simülasyonda: başlangıç/hedef düğüm ID'si, `HastaneGrafi` koordinatları `(x, y, kat)`, kenar maliyetleri ve kısıt bayrakları. (Kavramsal donanım: RFID/beacon iç konum, koridor LiDAR'ı ve asansör arıza/doluluk sinyali.) | Kapalı bina içinde GPS erişimi olmadığından RFID/LiDAR/asansör algılayıcıları kavramsal olarak modellenmiş, yazılımda graf verileriyle simüle edilmiştir. |

### 2.3. Ortam Karakterizasyonu (`ortam_karakterizasyonunu_getir`)

1. **Gözlemlenebilirlik — Kısmi Gözlemlenebilir (*Rota Alt Problemi: Tam Gözlemlenebilir*):** Sensörler vital bulguları ve boş yatak sayısını okur; ancak tam tetkik çıkmadan iç patolojiler, anlık koridor yoğunluğu veya yoldaki yeni ambulanslar tümüyle görülemez. Sabit haritada ise tüm düğümler, geçişler ve maliyetler bilindiğinden rota arama alt problemi tam gözlemlenebilirdir.
2. **Belirlenebilirlik — Stokastik (*Rota Alt Problemi: Deterministik*):** Hastanın durumu müdahaleye rağmen kötüleşebilir, asansör arızalanabilir veya aynı anda birden fazla acil başvuru gelebilir. Sabit maliyetli graf araması ise kendi içinde deterministik bir alt problemdir.
3. **Karar Bağlılığı — Ardışık (*Sequential*):** Mevcut bir YBÜ yatağı ya da ameliyathane tahsisi sonraki vakaların kullanabileceği kapasiteyi azaltır; seçilen birim sonraki rota süresini etkiler.
4. **Zaman Değişimi — Dinamik (*Rota Alt Problemi: Statik*):** Gerçek hastane ajan hesaplama yaparken bile değiştiği için dinamiktir. Yazılımda tek bir arama çağrısı sırasında graf sabit tutulduğundan rota alt problemi statiktir; dinamiklik aramalar arası `koridor_yogunlugu_guncelle()`, `asansor_gecikmesi_uygula()` ve `asansor_arizasi_uygula()` metotlarıyla simüle edilir.
5. **Ajan Yapısı — Çoklu Ajan: İşbirlikçi + Rekabetçi (*Rota Alt Problemi: Tek Ajanlı*):** Sistem genelinde Triyaj Ajanı ile Transfer Robotu işbirlikçi, Modül 3'te Acil Triyaj Masası ile Planlı Operasyon Yönetimi rekabetçidir. Yalnızca graf üzerinde rota arama alt problemi tek ajanlı çözülür.
6. **Durum Uzayı Yapısı (Ek) — Hibrit (Ayrık + Sürekli):** Odalar ve yatak sayıları ayrık; ateş, nabız, tansiyon ve süre süreklidir (Modül 5 bulanık mantık katmanının temel gerekçesidir).
7. **Ortam Bilgisi (Ek) — Kısmen Bilinen (*Rota Alt Problemi: Bilinen*):** Sabit haritada kat planı ve geçiş maliyetleri tamamen bilinirken, hastane genelinde klinik müdahale sonuçlarının ve yoğun saat gecikmelerinin olasılık dağılımları baştan tam bilinmez.

### 2.4. Hastane Yerleşkesi Durum Uzayı Grafı $G = (V, E)$

Hastane yerleşkesi 2 bloklu (A Blok: Acil, Tanı, Yoğun Bakım, Nöroloji/Dahiliye; B Blok: Laboratuvar, Cerrahi, Merkezi Eczane) ve 3 katlı (Kat 0, 1, 2) bir graf olarak modellenmiştir. Klinik birimlerin koridor gibi kullanılmasını önlemek amacıyla 12 klinik/servis odasının tamamı transfer koridorlarına tek kapıdan (yaprak düğüm olarak) bağlanır. İki blok birbirine 3 katta toplam 6 geçitle bağlanır: Kat 0'da 3 koridor, Kat 1'de `GECIS_KOPRUSU_K1` üzerinden 2 bağlantı ve Kat 2'de 1 servis koridoru.

* **Düğümler (30 adet):** Kat 0'da 13, Kat 1'de 10, Kat 2'de 7 düğüm bulunur (12 yaprak klinik birim + 18 koridor/hol/köprü/asansör).
* **Kenarlar (39 adet çift yönlü bağlantı):** 37'si sedye ve transfer robotuna uygundur (`sedye_uygun=True`), 2'si yalnızca yaya personelin kullanabildiği acil merdivenidir (`sedye_uygun=False`).
* **Maliyet Modeli ve $A^*$ Kabul Edilebilirlik Koruması:** Kenar ağırlığı $\text{maliyet}(u, v) = \text{fiziksel\_mesafe}(u, v) + \text{ek\_maliyet}(u, v)$ biçimindedir. Üç test haritasında her kenar maliyeti ortak Manhattan + kat alt sınırından ($|\Delta x| + |\Delta y| + 10 \cdot |\Delta \text{kat}| \ge \text{Öklid} + 10 \cdot |\Delta \text{kat}|$) büyük veya eşittir. `kenar_ekle(..., asgari_maliyet_kontrolu=True)` ve `dugum_ekle(..., uzerine_yaz=True)` bu sınırı hem güncel hem varsayılan maliyette denetler; `0.001` tolerans içindeki kesirli değerleri alt sınıra yükselterek saklar.
* **Hazır Test Haritaları (`test_haritalarini_getir`):** `varsayilan` (30 düğüm, 39 bağlantı, bağlı), `alternatif_guzergah` (`ACIL_ASANSOR` servis dışı, 37 bağlantı, `ZEMIN_ANA_HOL -> GENEL_ASANSOR_K0` +40 yoğun) ve `baglantisiz_karantina` (A–B Blok arası 6 geçit kapalı, 33 bağlantı, 9 B Blok düğümü izole).

**Tablo 2.5 - 5 Bileşenli Durum Uzayı Problem Formülasyonu**

| Problem Bileşeni | Hastane Yerleşkesi Tanımı |
| :--- | :--- |
| **Başlangıç Durumu** | Hastanın acil servise giriş veya bekleme noktası (ör. `ACIL_GIRIS`, `TRIYAJ_MASASI`, `KIRMIZI_ALAN`). |
| **Eylemler** | Mevcut düğümden komşu düğümlere yapılan geçerli koridor, köprü ve asansör geçişleri (`komsulari_getir(dugum_id, sadece_sedye_uygun=True, steril_izin=True)`). |
| **Geçiş Modeli** | Seçilen kenar üzerinden komşu düğüme geçişle yeni duruma ulaşılır; çift yönlü tanım sayesinde geri dönüş mümkündür. |
| **Hedef Testi** | Mevcut düğümün Modül 3 (`KaynakKarari.atanan_birim`) tarafından atanan hedef birime eşit olup olmadığının kontrolü. |
| **Yol Maliyeti** | Geçilen kenarların $g(n) = \sum \text{maliyet}(u, v)$ toplamı. Alt sınır koruması altında tüm kenar ağırlıkları pozitif ve sezgisel alt sınırdan büyük/eşit olduğundan UCS ve $A^*$ optimal yolu garanti eder. |

### 2.5. `modules/modul1_ajan.py` Kod Yapısı ve Fonksiyonların Görevleri

* **İçe Aktarma ve Yol Koruması:** BFS tabanlı erişim kontrolleri için `collections.deque`, sonlu sayı (`math.isfinite`) doğrulaması için `math` kullanılır; doğrudan çalıştırmada `models.Dugum` erişimi için `try / except ImportError` içinde proje kökü `sys.path`'e eklenir.
* **PEAS ve Ortam Fonksiyonları:** `sistem_genel_peas_getir()`, `ajan_peas_tablosunu_getir()`, `ortam_karakterizasyonunu_getir()` ve `peas_ozetini_yazdir()` kavramsal/yazılımsal PEAS tablolarını yapılandırılmış veri olarak sunar.
* **Temel Graf Yönetimi (`HastaneGrafi`):** `id_duzenle()` küçük/büyük harf, tire, çoklu boşluk ve Türkçe karakterleri standartlaştırıp takma adları çözer. `dugum_ekle(..., uzerine_yaz=False)` tip, ad, koordinat ve alt sınır tutarlılığını denetler; `kenar_ekle()` ve `kenar_kaldir()` kenar bütünlüğünü yönetir.
* **Sorgu ve Filtre Metotları:** `dugum_getir()`, `tum_dugumleri_getir()` ve `kata_gore_dugumler()` iç veriyi korumak için `_dugum_kopyala()` ile kopya döner; `komsulari_getir()`, `maliyet_getir()`, `tum_kenarlari_getir()`, `kata_gore_kenarlar()` ve `dikey_kenarlari_getir()` sedye ve steril geçiş filtrelerini destekler.
* **Dinamik Güncelleme ve Doğrulama:** `koridor_yogunlugu_guncelle()`, `asansor_gecikmesi_uygula()`, `asansor_arizasi_uygula()` ve `maliyetleri_sifirla()` dinamik kriz senaryolarını yönetir. `ulasilabilir_mi()`, `ulasilamayan_dugumleri_getir()`, `graf_bagli_mi()` ve `sezgisel_uygunluk_kontrolu(kat_carpani=10)` erişilebilirlik ve $A^*$ kabul edilebilirliğini doğrular.

*(Kat planı şemaları, 30 düğüm ve 39 kenarın tam tabloları ile API kullanım örneği **Ek A**'da yer almaktadır.)*

---

## 3. Bilgisiz Arama Algoritmaları: BFS, DFS ve UCS (Modül 2A)

> **Sorumlu Üye:** Hüseyin Sahillioğulları (3. Üye, `B241200063`) | **Kaynak Dosya:** `modules/modul2_bilgisiz.py`

### 3.1. Modülün Amacı ve Sistem Akışındaki Yeri

Hasta için ön tanı, bulanık aciliyet puanı ve kaynak tahsis kararı (`KaynakKarari.atanan_birim`) belirlendikten sonra, hastanın bulunduğu konumdan (`hasta.bulundugu_konum`) atanan klinik birime giden rotanın hesaplanması `SistemOrtak.vaka_analiz_et(hasta)` akışının 4. adımında Modül 2 tarafından yürütülür. `modules/modul2_bilgisiz.py`, 30 düğümlü hastane grafı $G = (V, E)$ üzerinde herhangi bir sezgisel ($h(n)$) kullanmadan **Genişlik Öncelikli Arama (BFS)**, **Derinlik Öncelikli Arama (DFS)** ve **Eşit Maliyetli Arama (UCS)** algoritmalarını `OPEN` ve `CLOSED` listeleriyle sıfırdan işletir.

```text
  [Modul 1: HastaneGrafi G=(V,E)]     [Modul 3: KaynakKarari.atanan_birim]
                 |                                      |
                 +------------------+-------------------+
                                    |
                                    v
  +-------------------------------------------------------------------+
  | MODUL 2A - BILGISIZ ARAMA MOTORU (modul2_bilgisiz.py)             |
  |  1. _dugumleri_hazirla()  -> id_duzenle() + gecerlilik kontrolu   |
  |  2. Sifirdan Veri Yapilari -> Kuyruk, Yigin, OncelikKuyrugu       |
  |  3. bfs_ara / dfs_ara / ucs_ara -> OPEN & CLOSED ile rota hesabi  |
  +-------------------------------------------------------------------+
                 |                                      |
                 v                                      v
  [models.AramaSonucu Listesi]          [Modul 2B (Bilgili) & GUI]
   - rota, toplam_maliyet g(n)           - OncelikKuyrugu ortak kullanimi
   - genisletilen_dugum_sayisi           - 5 algoritmanin tablo/harita
   - islem_suresi_ms                       karsilastirmasi
```

### 3.2. Sıfırdan Geliştirilen Temel Veri Yapıları

Proje isterleri gereği `OPEN` (*frontier*) veri yapıları `collections.deque` veya `heapq` gibi hazır kütüphaneler kullanılmadan standart Python ile sıfırdan yazılmıştır:

* **`Kuyruk` (FIFO):** BFS için baştan okuma göstergesi (`_bas`) tutularak `list.pop(0)` kaynaklı $O(n)$ kaydırma maliyeti engellenmiş ve `ekle()`/`cikar()` işlemleri amortize $O(1)$ karmaşıklığına çekilmiştir. Kullanılmış önek 64 elemanı ve listenin yarısını aştığında bellek temizliği yapılır.
* **`Yigin` (LIFO):** DFS'nin özyineleme derinliği sınırına takılmadan iteratif çalışmasını sağlar; `ekle()` ve `cikar()` işlemleri $O(1)$ sürededir.
* **`OncelikKuyrugu` (İkili Min-Heap):** UCS (ve Modül 2B'deki Greedy ile $A^*$) tarafından ortak kullanılır. `_yukari_tasi()` (*sift-up*) ve `_asagi_tasi()` (*sift-down*) metotlarıyla `ekle()` ve `cikar()` işlemleri $O(\log V)$ karmaşıklığında çalışır. Elemanlar `(g_maliyet, sira_no, dugum_id)` demetleri olarak tutulur; `sira_no` eşit maliyetli düğümler arasında deterministik sıralama sağlar.

### 3.3. Bilgisiz Arama Algoritmaları ve `OPEN` / `CLOSED` Mekanizması

Her üç algoritma `OPEN` ve `CLOSED` listelerini açıkça yönetir. Döngü koruması $O(1)$ hızındaki `closed_kumesi` üzerinden yapılırken, genişletme sırası `closed_listesi` içinde tutulur ve `genisletilen_dugum_sayisi = len(closed_listesi)` olarak raporlanır.

1. **Genişlik Öncelikli Arama (`bfs_ara`):** `Kuyruk` (FIFO) kullanır. Kenar ağırlıklarını dikkate almadığından daima **en az adım sayısına** sahip rotayı bulur; bulunan rotanın gerçek geçiş maliyeti $g(n)$ ayrıca `_rota_maliyeti_hesapla()` ile hesaplanır.
2. **Derinlik Öncelikli Arama (`dfs_ara`):** `Yigin` (LIFO) üzerine `(dugum_id, ebeveyn_id)` ikilileri eklenir ve ebeveyn kaydı düğüm `CLOSED`'a alındığı anda yapılır. Komşular `reversed(komsular)` ile eklenerek standart soldan sağa derinlik sırası korunur.
3. **Eşit Maliyetli Arama (`ucs_ara`):** `OncelikKuyrugu` üzerinden en düşük birikimli $g(n)$ maliyetli düğümü seçer. Hedef testi düğüm `OPEN`'dan **çıkarıldığı anda** yapılır; tüm kenar ağırlıkları pozitif ($c(u,v) > 0$) olduğundan en düşük maliyetli yol matematiksel olarak garantilenir.

**Tablo 3.1 - Bilgisiz Arama Algoritmalarının Teorik Karşılaştırması**

| Özellik | BFS (`bfs_ara`) | DFS (`dfs_ara`) | UCS (`ucs_ara`) |
| :--- | :---: | :---: | :---: |
| **`OPEN` Veri Yapısı** | `Kuyruk` (FIFO) | `Yigin` (LIFO) | `OncelikKuyrugu` (Min-Heap) |
| **Seçim Ölçütü** | En sığ derinlik (adım sayısı) | En derin dal | En küçük birikimli maliyet $g(n)$ |
| **Tamlık (*Completeness*)** | Evet (sonlu grafta) | Evet (`CLOSED` ile sonlu grafta) | Evet ($c(u, v) > 0$ için) |
| **Optimalite** | Yalnızca birim maliyetli grafta | Hayır | **Evet** (en düşük toplam maliyet) |
| **Zaman Karmaşıklığı** | $O(V + E)$ | $O(V + E)$ | $O((V + E) \log V)$ |
| **Bellek Karmaşıklığı** | $O(V)$ | $O(V + E)$ | $O(V + E)$ |

### 3.4. Deneysel Test Senaryoları ve Karşılaştırmalı Bulgular

Algoritmalar, Modül 1'deki üç senaryo haritasında varsayılan sedye kısıtıyla (`sadece_sedye_uygun=True`, `steril_izin=True`) ve ayrıca varsayılan grafın tüm $30 \times 30 = 900$ düğüm çiftinde doğrulanmıştır. Tüm çiftlerde BFS en küçük adım sayısını, UCS ise Modül 2B'deki $A^*$ ile birebir aynı optimal maliyeti üretmiştir.

**Tablo 3.2 - Üç Test Haritasında BFS, DFS ve UCS Karşılaştırma Sonuçları**

| Test Haritası | Rota (`Başlangıç -> Hedef`) | Algoritma | Toplam Maliyet $g(n)$ | Adım | Genişletilen Düğüm | Süre (ms) |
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

* **Adım Sayısı ile Maliyet Farkı:** `ACIL_GIRIS -> KARDIYOLOJI_YBU` rotasında BFS 5 adımlı ama kalabalık `ZEMIN_ANA_HOL -> GENEL_ASANSOR` hattını seçmiş (maliyet `167`), UCS ise 6 adım olmasına karşın Kırmızı Kod sedye asansörünü (`ACIL_ASANSOR`) tercih ederek toplam maliyeti `111`'e indirmiştir (%33.5 tasarruf).
* **Arıza ve Kısıt Tepkisi:** `alternatif_guzergah` haritasında `ACIL_ASANSOR` kapandığında UCS, `B_ASANSOR` ve `GECIS_KOPRUSU_K1` üzerinden yeni optimal rotayı (`181`) bulmuştur. Karantina haritasında izole B Blok hedeflerinde üç algoritma da A Blok'taki 21 düğümü tarayıp güvenli biçimde `rota=[]`, `toplam_maliyet=inf` döndürmüştür. `sadece_sedye_uygun=False` açıldığında UCS maliyeti `111`'den `85`'e düşmüş; `steril_izin=False` ile `AMELIYATHANE_1` güvenli biçimde ulaşılamaz (`inf`) raporlanmıştır.

### 3.5. `modules/modul2_bilgisiz.py` Kod Yapısı ve Fonksiyonların Görevleri

* **Yol Koruması ve Veri Yapıları:** `time.perf_counter()` ile milisaniye hassasiyetinde ölçüm yapılır; bağımsız çalıştırmada `sys.path` koruması devrededir. `Kuyruk`, `Yigin` ve `OncelikKuyrugu` sınıfları sıfırdan tanımlıdır.
* **Yardımcı Fonksiyonlar:** `_dugumleri_hazirla()` `graf=None` korumasını ve `graf.id_duzenle()` normalizasyonunu yapar; `_rota_olustur()`, `_rota_maliyeti_hesapla()` ve `_sonuc_uret()` standart `AramaSonucu` nesnesini oluşturur.
* **Arama ve Karşılaştırma Arayüzü:** `bfs_ara`, `dfs_ara` ve `ucs_ara` ortak `(graf, baslangic_id, hedef_id, sadece_sedye_uygun=True, steril_izin=True)` imzasını paylaşır. `bilgisiz_arama_karsilastir()` üç algoritmayı tek çağrıda kıyaslar.

---

## 4. Bilgili (Sezgisel) Arama Algoritmaları: Greedy ve $A^*$ (Modül 2B)

> **Sorumlu Üye:** Ahmed Al-shakaa (4. Üye, `B221200566`) | **Kaynak Dosya:** `modules/modul2_bilgili.py`

### 4.1. Modülün Amacı ve Sistem Akışındaki Yeri

Bilgisiz arama algoritmaları (BFS, DFS, UCS) hedefin konumsal bilgisini kullanmadan ilerler. `modules/modul2_bilgili.py` ise her düğümün `(x, y, kat)` koordinatlarını kullanarak hedefe olan tahmini kalan maliyeti hesaplayan bir sezgisel fonksiyon $h(n)$ ile aramayı hedefe yönlendirir. Modül içinde iki sezgisel fonksiyon (Manhattan ve Kuş Uçuşu / SLD) ile iki bilgili arama algoritması (**Greedy Best-First Search** ve **$A^*$**) sıfırdan gerçeklenmiş; `OPEN` öncelik kuyruğu olarak `modules/modul2_bilgisiz.py` içindeki `OncelikKuyrugu` sınıfı doğrudan yeniden kullanılmıştır.

```text
  [Modul 1: HastaneGrafi G=(V,E)]     [Modul 3: KaynakKarari.atanan_birim]
     (x, y, kat) koordinatlari                      |
                 |                                  |
                 +-----------------+----------------+
                                   |
                                   v
  +-------------------------------------------------------------------+
  | MODUL 2B - BILGILI ARAMA MOTORU (modul2_bilgili.py)               |
  |  1. sezgisel_hesapla()  -> Manhattan / Kus Ucusu + kat maliyeti   |
  |  2. greedy_ara()        -> f(n) = h(n)                            |
  |  3. a_star_ara()        -> f(n) = g(n) + h(n)                     |
  |     OPEN: OncelikKuyrugu      CLOSED: kume + liste                |
  +-------------------------------------------------------------------+
                                   |
                                   v
  [models.AramaSonucu]  ->  ortak.py ve gui/app.py
   - rota, toplam_maliyet g(n)      (GUI haritasinda varsayilan A* rotasi)
   - genisletilen_dugum_sayisi
   - islem_suresi_ms
```

### 4.2. Sezgisel Fonksiyonlar $h(n)$ ve Kabul Edilebilirlik

Düğüm $n = (x_n, y_n, \text{kat}_n)$ ve hedef düğüm $h = (x_h, y_h, \text{kat}_h)$ arasındaki tahmini kalan maliyet şu iki metrikle tanımlanmıştır:

$$
h_M(n) = |x_n - x_h| + |y_n - y_h| + |\text{kat}_n - \text{kat}_h| \cdot 10
$$

$$
h_{\text{SLD}}(n) = \sqrt{(x_n - x_h)^2 + (y_n - y_h)^2} + |\text{kat}_n - \text{kat}_h| \cdot 10
$$

* **Kat Çarpanı (`KAT_CARPANI = 10`):** Hastanedeki asansörlerin kat başı maliyetleri `ACIL_ASANSOR` için `10`, `B_ASANSOR` için `14` ve `GENEL_ASANSOR` için `26` birimdir. En düşük dikey geçiş maliyeti olan `10` seçilerek hiçbir asansör geçişinde gerçek maliyetin aşılmaması garanti altına alınmıştır.
* **Kabul Edilebilirlik (*Admissibility*) ve Tutarlılık (*Consistency*):** Modül 1'deki `HastaneGrafi.sezgisel_uygunluk_kontrolu()` metodu tüm test haritalarında her kenar maliyetinin $c(u, v) \ge |x_u - x_v| + |y_u - y_v| + 10 \cdot |\text{kat}_u - \text{kat}_v|$ şartını sağladığını doğrular. Üçgen eşitsizliği gereği hem Manhattan hem Kuş Uçuşu sezgisel fonksiyonları kabul edilebilir ($h(n) \le h^*(n)$) ve tutarlıdır; dolayısıyla $A^*$ her zaman en düşük maliyetli rotayı bulur.

**Tablo 4.1 - Örnek Sezgisel Tahmin Değerleri ve Gerçek Maliyet (Varsayılan Harita)**

| Başlangıç -> Hedef | $h_M$ (Manhattan) | $h_{\text{SLD}}$ (Kuş Uçuşu) | Gerçek En Düşük Maliyet |
| :--- | :---: | :---: | :---: |
| `ACIL_GIRIS -> AMELIYATHANE_1` | 67 | 56.57 | 134 |
| `ACIL_GIRIS -> KARDIYOLOJI_YBU` | 37 | 32.56 | 111 |

### 4.3. Greedy ve $A^*$ Algoritmaları

Her iki algoritmada `OPEN` listesi `OncelikKuyrugu` ile, `CLOSED` ise $O(1)$ kontrol sağlayan `closed_kumesi` ve sıralı `closed_sirasi` ile tutulur. Düğüm `OPEN`'dan çıkarıldığında `CLOSED`'a eklenir ve `genisletilen_dugum_sayisi = len(closed_sirasi)` olarak sayılır (Modül 2A ile birebir adil karşılaştırma ölçütü).

1. **Greedy Best-First Search (`greedy_ara`):** Öncelik fonksiyonu yalnızca $f(n) = h(n)$'dir; `OPEN` kayıtları `(h, sira_no, dugum_id)` biçimindedir. Gerçek maliyet $g(n)$ seçimde kullanılmaz, yalnızca raporlama için izlenir. Çok az düğüm genişleterek hız sağlar ancak optimal yolu garanti etmez.
2. **$A^*$ Algoritması (`a_star_ara`):** Öncelik fonksiyonu $f(n) = g(n) + h(n)$'dir; `OPEN` kayıtları `(f, h, sira_no, dugum_id)` biçimindedir ($f$ eşitliğinde $h$ değeri küçük olan düğüm önceliklendirilir). Bir komşuya daha düşük $g(n)$ ile ulaşılırsa `g_degeri` ve `ebeveyn` güncellenerek düğüm yeniden kuyruğa alınır; eski kayıt çıktığında `closed_kumesi` denetimiyle elenir. Hedef testi düğüm `OPEN`'dan çıkarılırken yapılır ve tutarlı sezgisel sayesinde optimalite garanti edilir.

**Tablo 4.2 - Greedy ve $A^*$ Teorik Karşılaştırması**

| Özellik | Greedy (`greedy_ara`) | $A^*$ (`a_star_ara`) |
| :--- | :---: | :---: |
| **`OPEN` Veri Yapısı** | `OncelikKuyrugu` (Min-Heap) | `OncelikKuyrugu` (Min-Heap) |
| **Seçim Ölçütü** | En küçük $h(n)$ | En küçük $f(n) = g(n) + h(n)$ |
| **Tamlık (*Completeness*)** | Evet (sonlu grafta, `CLOSED` ile) | Evet ($c(u, v) > 0$ için) |
| **Optimalite** | Hayır | **Evet** ($h$ kabul edilebilir) |
| **Zaman Karmaşıklığı** | $O((V + E) \log V)$ | $O((V + E) \log V)$ |
| **Bellek Karmaşıklığı** | $O(V)$ | $O(V + E)$ |

### 4.4. Deneysel Test Senaryoları ve Karşılaştırmalı Sonuçlar

**Tablo 4.3 - Üç Test Haritasında Greedy ve $A^*$ Karşılaştırması (UCS Referanslı)**

| Test Haritası | Rota | Algoritma | Toplam Maliyet $g(n)$ | Adım | Genişletilen Düğüm | Süre (ms) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Varsayılan** | `acil_giris -> KARDIYOLOJI_YBU` | UCS (referans) | 111 | 6 | 20 | — |
| | | Greedy (Manhattan / SLD) | 111 / 111 | 6 / 6 | 10 / 10 | 0.1277 / 0.1221 |
| | | **$A^*$** (Manhattan / SLD) | **111** / **111** | 6 / 6 | 14 / 14 | 0.1425 / 0.1573 |
| **Varsayılan** | `acil_giris -> AMELIYATHANE_1` | UCS (referans) | 134 | 6 | 28 | — |
| | | Greedy (Manhattan / SLD) | 153 / 153 | 5 / 5 | 8 / 9 | 0.1535 / 0.1006 |
| | | **$A^*$** (Manhattan / SLD) | **134** / **134** | 6 / 6 | 13 / 18 | 0.1860 / 0.2059 |
| **Varsayılan** | `acil_giris -> DAHILIYE_SERVISI` | UCS (referans) | 132 | 7 | 26 | — |
| | | Greedy (Manhattan / SLD) | 205 / 184 | 6 / 6 | 10 / 9 | 0.1163 / 0.0987 |
| | | **$A^*$** (Manhattan / SLD) | **132** / **132** | 7 / 7 | 16 / 17 | 0.1506 / 0.1632 |
| **Alternatif Güzergah** | `acil_giris -> KARDIYOLOJI_YBU` | UCS (referans) | 181 | 7 | 25 | — |
| | | Greedy (Manhattan / SLD) | 207 / 207 | 5 / 5 | 13 / 13 | 0.1468 / 0.1203 |
| | | **$A^*$** (Manhattan / SLD) | **181** / **181** | 7 / 7 | 17 / 19 | 0.1573 / 0.1641 |
| **Alternatif Güzergah** | `acil_giris -> NOROLOJI_INME` | UCS (referans) | 195 | 7 | 29 | — |
| | | Greedy (Manhattan / SLD) | 233 / 233 | 6 / 6 | 17 / 16 | 0.1514 / 0.1729 |
| | | **$A^*$** (Manhattan / SLD) | **195** / **195** | 7 / 7 | 22 / 24 | 0.2216 / 0.2082 |
| **Karantina (B Blok İzole)** | `acil_giris -> KARDIYOLOJI_YBU` | UCS (referans) | 111 | 6 | 16 | — |
| | | Greedy (Manhattan / SLD) | 111 / 111 | 6 / 6 | 10 / 10 | 0.1061 / 0.1070 |
| | | **$A^*$** (Manhattan / SLD) | **111** / **111** | 6 / 6 | 13 / 13 | 0.1242 / 0.1518 |
| **Karantina (B Blok İzole)** | `acil_giris -> AMELIYATHANE_1` | UCS (referans) | `inf` (Yol yok) | 0 | 21 | — |
| | | Greedy (Manhattan / SLD) | `inf` / `inf` | 0 / 0 | 21 / 21 | 0.1556 / 0.1977 |
| | | **$A^*$** (Manhattan / SLD) | `inf` / `inf` | 0 / 0 | 21 / 21 | 0.1507 / 0.1540 |
| **Karantina (B Blok İzole)** | `acil_giris -> ECZANE_ROBOT_USSU` | UCS (referans) | `inf` (Yol yok) | 0 | 21 | — |
| | | Greedy (Manhattan / SLD) | `inf` / `inf` | 0 / 0 | 21 / 21 | 0.1830 / 0.1490 |
| | | **$A^*$** (Manhattan / SLD) | `inf` / `inf` | 0 / 0 | 21 / 21 | 0.1557 / 0.1550 |

* **$A^*$ ve UCS Verimlilik Farkı:** Her iki algoritma tüm rotalarda aynı optimal maliyeti bulmuş, ancak $A^*$ sezgisel yönlendirme sayesinde belirgin biçimde daha az düğüm genişletmiştir (ör. `AMELIYATHANE_1` rotasında UCS `28` düğüme karşın $A^*$ Manhattan `13` düğüm — %53.6 daha az genişletme).
* **Manhattan vs. Kuş Uçuşu:** Manhattan gerçek koridor yapısına daha yakın olduğundan $A^*$ çoğu rotada daha az düğüm genişletmiştir (`AMELIYATHANE_1` için `13`'e karşı `18`).
* **Greedy'nin Maliyet Tuzağı:** Greedy yol bulunan 6 rotanın 4'ünde optimalden daha pahalı rotalar seçmiştir (ör. `ACIL_GIRIS -> AMELIYATHANE_1` için kalabalık `ZEMIN_ANA_HOL` nedeniyle `153` vs optimal `134`). Bu nedenle GUI haritasında varsayılan olarak $A^*$ rotası öne çıkarılır.

### 4.5. `modules/modul2_bilgili.py` Kod Yapısı ve Fonksiyonların Görevleri

* **Sezgisel Katmanı:** `manhattan_mesafesi`, `kus_ucusu_mesafesi`, `SEZGISEL_FONKSIYONLAR` ve `sezgisel_hesapla()` fonksiyonları bilinmeyen yöntem adlarında `ValueError` üretir.
* **Arama ve Yardımcı Fonksiyonlar:** `_rotayi_olustur()`, `_sonuc_olustur()`, `greedy_ara()` ve `a_star_ara()` standart `(graf, baslangic, hedef, sezgisel="manhattan", sadece_sedye_uygun=True, steril_izin=True)` imzasıyla `ortak.py` ve `gui/app.py` ile tam uyumludur. `bilgili_aramalari_karsilastir()` ve `sonuclari_yazdir()` bağımsız kıyaslama çıktısı üretir.

---

## 5. Rekabetçi Arama ve Minimax ile Kaynak Paylaşımı (Modül 3A)

> **Sorumlu Üye:** Eren Utku Çakar (5. Üye, `B241200056`) | **Kaynak Dosya:** `modules/modul3_minimax.py`

### 5.1. Modülün Amacı ve Sistem Akışındaki Yeri

Acil servise başvuran bir hastanın klinik triyaj değerlendirmesi tamamlandıktan sonra, kısıtlı hastane kapasitesinin (yoğun bakım yatağı, ameliyathane, cerrahi ekip) acil vakalar ile planlı operasyonlar arasında paylaştırılması `SistemOrtak.vaka_analiz_et(hasta)` akışının 3. adımında Modül 3 tarafından yürütülür. `modules/modul3_minimax.py`, gelen vakanın hedef birimini ve bulanık aciliyet puanını `HastaneDurumu` sayaçlarıyla birleştirerek iki oyunculu sıfır toplamlı oyun ağacını (`OyunDurumu`) kurar ve budama yapmadan tüm dalları tarayan saf **Minimax** algoritmasını (`minimax_hesapla`) işletir.

```text
  [Modul 4 & 5: CikarimSonucu.hedef_birim + BulanikSonuc.aciliyet_puani]
                                    |
                                    v
  +-------------------------------------------------------------------+
  | MODUL 3A - REKABETCI KARAR AJANI (modul3_minimax.py)              |
  |  1. birim_id_duzenle()  -> Hedef birimi graf ID standardina ceker |
  |  2. OyunDurumu          -> MAX (Acil) vs MIN (Planli) agaci kurar |
  |  3. minimax_hesapla()   -> Derinlik sinirli Minimax aramasi yapar |
  +-------------------------------------------------------------------+
                 |                                      |
                 v                                      v
  [Modul 3B - modul3_alfabeta.py]         [KaynakKarari: atanan_birim]
   - Ayni agacta Alfa-Beta budama          - Bos YBU / Ameliyathane / Ekip
   - Dugum tasarruf orani (%)              - Modul 2 rota aramasina hedef
```

### 5.2. İki Oyunculu Sıfır Toplamlı Oyun Modellemesi

Kriz anlarında aynı kısıtlı kaynaklara erişmek isteyen çatışan birimler, bir tarafın kazancının diğerinin kaybına eşit olduğu ($U_{\text{MAX}} + U_{\text{MIN}} = 0$) iki oyunculu, sıralı ve deterministik bir sıfır toplamlı oyun olarak modellenmiştir:

* **MAX Oyuncusu (Acil Vaka Triyaj Masası):** Hayati tehlikesi veya yüksek aciliyet puanı bulunan hastaları bekletmeden uygun birime yerleştirmeyi, ana kaynak havuzu doluysa ayrı kaynak havuzuna bağlı yedek birime yönlendirmeyi veya yalnızca kritik cerrahi vakalarda müsait ekip varsa planlı operasyonu erteleyerek klinik fayda skorunu **maksimize** etmeyi amaçlar.
* **MIN Oyuncusu (Planlı Operasyon Yönetimi):** Önceden planlanmış elektif ameliyatların iptalini önlemeyi, boş ameliyathane ve YBÜ yataklarını planlı operasyonlara ayırarak acil birimin kaynak baskısını **minimize** etmeyi hedefler.

**Tablo 5.1 - 5 Bileşenli Oyun Ağacı Problem Formülasyonu**

| Problem Bileşeni | Kaynak Paylaşımı Oyun Uzayı Tanımı |
| :--- | :--- |
| **Başlangıç Durumu** | Kök düğüm (`adim = 0`, `sira = "MAX"`): anlık `HastaneDurumu`, kanonik `hedef_birim` ve `0–100` arası `aciliyet_puani`. |
| **Oyuncular ve Eylemler** | Sırası gelen oyuncunun (`MAX`/`MIN`) kapasiteye göre üretebileceği tahsis, alternatif havuz yönlendirmesi, kritik erteleme veya bekleme aksiyonları (`olasi_hamleleri_getir()`). |
| **Geçiş Modeli** | `HastaneDurumu.kopyala()` üzerinden izole durum kopyası oluşturulur, ilgili kaynak sayacı düşülür ve sıra karşı oyuncuya (`MAX` $\leftrightarrow$ `MIN`) geçer. |
| **Bitiş Testi** | Arama derinlik sınırına (`derinlik <= 0`) ulaşıldığında veya `oyun_bitti_mi()` kritik kaynakların ve planlı ameliyatların tükendiğini doğruladığında yaprak düğüme varılır. |
| **Fayda Fonksiyonu** | Yaprak düğümdeki klinik fayda skorunu hesaplar (bağımsız çalışmada `yedek_statik_degerlendir`, entegre çalışmada Bölüm 6'daki `statik_degerlendir`). |

### 5.3. Oyun Ağacı Dallanma Yapısı ve Bağımsız Kaynak Havuzları

`OyunDurumu.olasi_hamleleri_getir()`, kök karar katmanı (`adim = 0`) ile ileriye dönük öngörü katmanlarını (`adim >= 1`) klinik gerçekliğe uygun biçimde ayırır:

* **Bağımsız Kaynak Havuzları ile Alternatif Yönlendirme:** Yoğun bakım birimleri (`KARDIYOLOJI_YBU`, `GENEL_YBU`, `NOROLOJI_INME`) ortak `bos_ybu_yatagi` havuzuna, ameliyathaneler (`AMELIYATHANE_1`, `AMELIYATHANE_2`) ise ortak `bos_ameliyathane` havuzuna bağlıdır. Ana havuz dolu olduğunda aynı dolu sayaca bakan bir birime değil, ayrı bir kaynak havuzuna bağlı yedek birime yönlendirme yapılır (`KARDIYOLOJI_YBU`, `GENEL_YBU`, `AMELIYATHANE_1`, `AMELIYATHANE_2` $\rightarrow$ `KIRMIZI_ALAN` ekip/monitör havuzu; `NOROLOJI_INME` $\rightarrow$ `DAHILIYE_SERVISI`; `DAHILIYE_SERVISI` $\rightarrow$ `SARI_ALAN`).
* **Kritik Eşik ve Cerrahi Ekip Korumalı Planlı Erteleme:** `PLANLI_ERTELE` hamlesi yalnızca ameliyathane taleplerinde, salon doluyken (`bos_ameliyathane <= 0`), müsait cerrahi ekip varken (`musait_cerrahi_ekip > 0`), bekleyen planlı ameliyat bulunduğunda (`planli_ameliyat_sayisi > 0`) ve `aciliyet_puani >= 75.0` şartı sağlandığında açılır.
* **İleriye Dönük Öngörü (*Lookahead*) Katmanları (`adim >= 1`):** Tek derinliklerde (`adim = 1, 3`) `MIN` oyuncusu boş ameliyathane veya YBÜ yatağını planlı operasyonlara rezerve ederken, çift derinliklerde (`adim = 2, 4`) `MAX` oyuncusu gelecek olası ek kritik vakaları karşılama (`ek_acil_karsilanan`) veya kapasite yetersizliğinden kaçırma (`ek_acil_kacirilan`) durumlarını simüle eder.

**Tablo 5.2 - Oyun Katmanlarına Göre Hamleler ve Kaynak Etkisi**

| Katman / Sıra | Hamle Etiketi (`son_hamle`) | Tetiklenme Koşulu | `HastaneDurumu` Üzerindeki Etkisi |
| :--- | :--- | :--- | :--- |
| `adim = 0` (`MAX`) | `DOGRUDAN_TAHSIS:<BIRIM>` | İstenen birimin kaynak havuzunda yeterli kapasite varsa. | `tahsis_edildi_mi = True`; ilgili havuz $1$ azalır. |
| `adim = 0` (`MAX`) | `ALTERNATIF_TAHSIS:<ALT>` | Ana birim doluysa ve ayrı yedek havuz müsaitse. | `alternatif_mi = True`; yedek havuz $1$ azalır. |
| `adim = 0` (`MAX`) | `PLANLI_ERTELE:<BIRIM>` | Ameliyathane talebi, `bos_ameliyathane <= 0`, `ekip > 0`, `planli > 0` ve `aciliyet >= 75.0`. | `ertelenen_planli += 1`, `planli -= 1`, `ekip -= 1`; acil ameliyat onaylanır. |
| `adim = 0` (`MAX`) | `REDDET_BEKLET` | Her durumda geçerli pasif seçenek. | `tahsis_edildi_mi = False`, `atanan_birim = None`; kaynak tüketilmez. |
| `adim = 1, 3` (`MIN`) | `PLANLI_AMELIYAT_BASLAT` | `planli > 0`, `bos_ameliyathane > 0`, `ekip > 0`. | `planli`, `bos_ameliyathane` ve `ekip` $1$ azalır. |
| `adim = 1, 3` (`MIN`) | `PLANLI_YBU_REZERVE` | `planli > 0` ve `bos_ybu_yatagi > 0`. | `planli` ve `bos_ybu_yatagi` $1$ azalır. |
| `adim = 1, 3` (`MIN`) | `MIN_BEKLE` | Her `MIN` turunda geçerli bekleme hamlesi. | Kapasite değişmeden sıra `MAX` oyuncusuna geçer. |
| `adim = 2, 4` (`MAX`) | `EK_ACIL_YBU` / `EK_ACIL_CERRAHI` / `MAX_BEKLE` | Kalan YBÜ veya ameliyathane + ekip kapasitesine göre. | Karşılanırsa `ek_acil_karsilanan += 1`, beklenirse `ek_acil_kacirilan += 1`. |

### 5.4. Minimax Algoritması ve Karmaşıklık Analizi

`minimax_hesapla()` fonksiyonu, `derinlik <= 0` sınır kontrolü ve `durum.sira` doğrulamasıyla derinlik öncelikli özyinelemeli aramayı işletir ve ziyaret edilen her düğümde `sayac["dugum_sayisi"]` değerini artırır:

$$
\text{Minimax}(s, d) = \begin{cases}
\text{Eval}(s), & \text{eğer } d \le 0 \text{ veya } \text{OyunBittiMi}(s) \\
\max_{a \in \text{Hamleler}(s)} \text{Minimax}(\text{Sonuc}(s, a), d - 1), & \text{eğer } \text{Sira}(s) = \text{MAX} \\
\min_{a \in \text{Hamleler}(s)} \text{Minimax}(\text{Sonuc}(s, a), d - 1), & \text{eğer } \text{Sira}(s) = \text{MIN}
\end{cases}
$$

* **Bağımsız Değerlendirme (`yedek_statik_degerlendir`):** Modül tek başına çalıştırıldığında klinik aciliyet ağırlığı ($w \in \{0.7, 1.0, 1.3, 1.8\}$), alternatif havuz maliyeti (`-12.0`), planlı ameliyat erteleme cezası (`-65.0`), bekleyen planlı yük (`-6.0`), ileri derinlik ek acil ödülü/cezası (`+28.0` / `-12.0`) ve serbest kapasite tamponu (`+10.0` YBÜ, `+12.0` ameliyathane, `+8.0` ekip) kullanılır. Entegre sistemde ise `modul3_alfabeta.py` kendi `statik_degerlendir` fonksiyonunu `degerlendir_fonk` parametresiyle enjekte eder.
* **Karmaşıklık:** Ortalama dallanma faktörü $b$ ($1 \le b \le 4$) ve derinlik $d = 4$ için saf Minimax $O(b^d)$ zaman ve $O(b \cdot d)$ bellek karmaşıklığına sahiptir.

### 5.5. Bağımsız Minimax Test ve Sınır Durum Doğrulamaları

**Tablo 5.3 - Ardışık Kriz Senaryosu Bağımsız Minimax Sonuçları (`HastaneDurumu(1, 1, 2, 3)`, `derinlik = 4`, `yedek_statik_degerlendir`)**

| Vaka Kodu ve Profili | İstenen Birim | Aciliyet | Tahsis | Atanan Birim | Fayda Puanı | Gezilen Düğüm | Kalan Kapasite (YBÜ/Amel./Ekip/Planlı) |
| :--- | :--- | :---: | :---: | :--- | :---: | :---: | :---: |
| `H-001` (Kritik) | `kardiyoloji_ybu` | 92.0 | `True` | `KARDIYOLOJI_YBU` | 149.60 | 35 | 0 / 1 / 2 / 3 |
| `H-002` (Orta) | `DAHILIYE_SERVISI` | 54.0 | `True` | `DAHILIYE_SERVISI` | 54.20 | 21 | 0 / 1 / 2 / 3 |
| `H-003` (Düşük) | `YESIL_ALAN` | 18.0 | `True` | `YESIL_ALAN` | -3.40 | 21 | 0 / 1 / 2 / 3 |
| `H-004` (YBÜ Dolu $\rightarrow$ Yedek Havuz) | `GENEL_YBU` | 88.0 | `True` | `KIRMIZI_ALAN` | 122.40 | 21 | 0 / 1 / 1 / 3 |

Ek sınır testlerinde sıfır cerrahi ekipli senaryoda (`HastaneDurumu(0, 0, 0, 2)`, aciliyet `95.0`, `AMELIYATHANE_1`) planlı ameliyat ertelenmemiş ve talep reddedilmiş (`Tahsis: False`, `Atanan: None`); düşük aciliyetli senaryoda (`HastaneDurumu(0, 0, 2, 2)`, aciliyet `20.0`, `AMELIYATHANE_1`) aciliyet `75.0` eşiğinin altında kaldığından planlı operasyon korunmuştur.

### 5.6. `modules/modul3_minimax.py` Kod Yapısı

* **Birim Eşleştirme:** `BIRIM_TAKMA_ADLARI`, `ALTERNATIF_BIRIMLER`, `AMELIYATHANE_BIRIMLERI`, `YBU_BIRIMLERI`, `KRITIK_ACILIYET_ESIGI = 75.0` ve `birim_id_duzenle()` Modül 1 düğüm kimlikleriyle tam uyum sağlar.
* **Oyun Ağacı ve Arama:** `OyunDurumu` durum geçişleri ve kaynak kontrollerini kapsüller; `minimax_hesapla()` parametrik değerlendirme fonksiyonu ve düğüm sayacıyla `modul3_alfabeta.py` tarafından doğrudan kıyaslama referansı olarak kullanılır.

---

## 6. Alfa-Beta Budama, Statik Değerlendirme ve Performans Analizi (Modül 3B)

> **Sorumlu Üye:** Yavuz Selim Erim (6. Üye, `B241200024`) | **Kaynak Dosya:** `modules/modul3_alfabeta.py`

### 6.1. Modülün Amacı ve Sistem Akışındaki Yeri

Bölüm 5'te kurulan iki oyunculu sıfır toplamlı oyun ağacı (`OyunDurumu`) derinlik sınırına ($d = 4$) kadar budamasız tarandığında tüm dallar ziyaret edilmektedir. `modules/modul3_alfabeta.py`, aynı oyun ağacı üzerinde **Alfa-Beta Budama ($\alpha-\beta$ Pruning)** ve entegre **Statik Değerlendirme Fonksiyonunu (`statik_degerlendir`)** işleterek karar kalitesinden ödün vermeden gereksiz dalları eler. `SistemOrtak.vaka_analiz_et(hasta)` çağrısıyla tetiklenen nihai `kaynak_tahsis_et()` giriş noktası bu modülden çalışır; aynı kök düğümde hem standart Minimax hem de Alfa-Beta düğüm sayılarını hesaplayarak budama tasarruf oranını (%) `KaynakKarari` nesnesine yazar.

### 6.2. Statik Değerlendirme Fonksiyonu (`statik_degerlendir`)

Yaprak düğümlere ($d = 0$ veya `oyun_bitti_mi() == True`) ulaşıldığında mevcut hastane durumunun sıfır toplamlı klinik fayda skoru dört bileşenli sezgisel fonksiyonla hesaplanır:

$$
\text{Eval}(s) = S_{\text{tahsis}}(s) - C_{\text{alternatif}}(s) - C_{\text{planlı}}(s) + R_{\text{rezerv}}(s)
$$

Aciliyet katsayısı $w$: $\text{aciliyet} \ge 80$ için $2.0$, $\ge 55$ için $1.4$, $\ge 30$ için $1.0$ ve $< 30$ için $0.6$ olarak belirlenir.

**Tablo 6.1 - `statik_degerlendir()` Bileşenleri ve Ağırlık Tablosu**

| Değerlendirme Bileşeni | Durum / Koşul | Skor Etkisi | Klinik ve Oyun Kuramsal Gerekçe |
| :--- | :--- | :---: | :--- |
| Doğrudan Tahsis Kazancı | `tahsis_edildi_mi == True` ve `alternatif_mi == False` | $+\text{aciliyet} \times w$ | Acil hastanın kendi uzmanlık birimine bekletilmeden yerleştirilmesi (`MAX`). |
| Alternatif Birim Cezası | `tahsis_edildi_mi == True` ve `alternatif_mi == True` | $-12.0$ | Ana birim boşken yedek birimin gereksiz işgal edilmesini önleme. |
| Vaka Reddetme Cezası | `tahsis_edildi_mi == False` | $-\text{aciliyet} \times w \times 1.35$ | Yüksek aciliyetli hastanın reddedilmesini ağır biçimde cezalandırma. |
| Planlı Ameliyat İptali | `ertelenen_planli > 0` | $-40.0 \times \text{ertelenen}$ | Planlı operasyonların gereksiz iptalini önleme (`MIN`). |
| Bekleyen Planlı Yük | `planli_ameliyat_sayisi > 0` | $-6.0 \times \text{bekleyen}$ | Hastane üzerindeki birikmiş operasyon yükünü dengeleme. |
| Kritik Kapasite Rezervi | Kalan YBÜ / Ameliyathane / Cerrahi Ekip | $+10.0$ / $+12.0$ / $+8.0$ | Sonraki acil vakalar için güvenlik tamponu bırakma. |

### 6.3. Alfa-Beta Budama Prosedürü ve Karmaşıklık Analizi

`alfabeta_hesapla()`, `MAX` oyuncusunun garanti altına aldığı en yüksek alt sınırı ($\alpha$, başlangıç $-\infty$) ve `MIN` oyuncusunun kabul edebileceği en düşük üst sınırı ($\beta$, başlangıç $+\infty$) izler:

$$
\text{AlphaBeta}(s, d, \alpha, \beta) = \begin{cases}
\text{Eval}(s), & \text{eğer } d \le 0 \text{ veya } \text{OyunBittiMi}(s) \\
\max_{a} \text{AlphaBeta}(\text{Sonuc}(s, a), d-1, \alpha, \beta) \quad (\beta \le \alpha \text{ ise kes}), & \text{eğer } \text{Sira}(s) = \text{MAX} \\
\min_{a} \text{AlphaBeta}(\text{Sonuc}(s, a), d-1, \alpha, \beta) \quad (\beta \le \alpha \text{ ise kes}), & \text{eğer } \text{Sira}(s) = \text{MIN}
\end{cases}
$$

* **Beta Kesmesi (`MAX` düğümünde):** $\alpha \ge \beta$ oluştuğunda üst katmandaki `MIN` oyuncusu bu dala asla izin vermeyeceğinden kalan kardeş dallar budanır.
* **Alfa Kesmesi (`MIN` düğümünde):** $\beta \le \alpha$ oluştuğunda üst katmandaki `MAX` oyuncusu zaten daha yüksek bir değeri garantilediğinden kalan dallar budanır.
* **Karmaşıklık:** En kötü sıralamada $O(b^d)$, optimal hamle sıralamasında arama derinliğini etkin olarak yarılayarak $O(b^{d/2})$ zaman ve $O(b \cdot d)$ bellek karmaşıklığı elde edilir.

### 6.4. Deneysel Test Senaryoları ve Minimax vs. Alfa-Beta Karşılaştırması

Güncel `OyunDurumu` ağacı ve `statik_degerlendir()` fonksiyonu üzerinde `derinlik = 4` ile yapılan canlı ölçümler iki başlıkta doğrulanmıştır:

**Tablo 6.2 - Tekil Vaka Profillerinde Minimax ve Alfa-Beta Performansı (`HastaneDurumu(2, 1, 2, 3)`, `derinlik = 4`)**

| Test Vakası | Aciliyet | Hedef Birim | Minimax / Alfa-Beta Skoru | Minimax Düğüm | Alfa-Beta Düğüm | Budanan Düğüm | Düğüm Tasarrufu |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `Vaka-1` (Akut Miyokard İnfarktüsü) | 92.0 | `KARDIYOLOJI_YBU` | `186.0 / 186.0` | 56 | 30 | 26 | **%46.43** |
| `Vaka-2` (Acil İç Kanama - Cerrahi) | 96.0 | `AMELIYATHANE_1` | `194.0 / 194.0` | 46 | 21 | 25 | **%54.35** |
| `Vaka-3` (Orta Riskli Enfeksiyon) | 58.0 | `DAHILIYE_SERVISI` | `93.2 / 93.2` | 63 | 36 | 27 | **%42.86** |
| `Vaka-4` (Düşük Riskli Poliklinik) | 20.0 | `YESIL_ALAN` | `24.0 / 24.0` | 63 | 36 | 27 | **%42.86** |

**Tablo 6.3 - Ardışık Kriz Simülasyonu (`HastaneDurumu(1, 1, 2, 3)`, `derinlik = 4`, `kaynak_tahsis_et`)**

| Vaka Kodu ve Profili | İstenen Birim | Aciliyet | Tahsis | Atanan Birim | Fayda Puanı | Düğüm (MM $\rightarrow$ AB) | Budama Tasarrufu | Kalan Kapasite (YBÜ/Amel./Ekip/Planlı) |
| :--- | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: |
| `H-001` (Kritik - Kardiyoloji) | `kardiyoloji_ybu` | 92.0 | `True` | `KARDIYOLOJI_YBU` | 180.0 | $35 \rightarrow 17$ | **%51.43** | 0 / 1 / 2 / 3 |
| `H-002` (Kritik - YBÜ Dolu) | `KARDIYOLOJI_YBU` | 89.0 | `True` | `KIRMIZI_ALAN` | 154.0 | $21 \rightarrow 15$ | **%28.57** | 0 / 1 / 1 / 3 |
| `H-003` (Kritik - YBÜ Dolu) | `GENEL_YBU` | 85.0 | `True` | `KIRMIZI_ALAN` | 152.0 | $15 \rightarrow 9$ | **%40.00** | 0 / 1 / 0 / 3 |
| `H-004` (Kritik - Ekip Tükendi) | `AMELIYATHANE_1` | 95.0 | `False` | `None` | -262.5 | $5 \rightarrow 5$ | **%0.00** | 0 / 1 / 0 / 3 |

* **Tamlık ve Optimalite Garantisi:** Tablo 6.2'deki tüm vakalarda Minimax ve Alfa-Beta **birebir aynı fayda skorlarını** (`186.0`, `194.0`, `93.2`, `24.0`) üretmiş, düğüm ziyaret sayısı **%42.86 – %54.35** aralığında (ortalama **%46.63**) azaltılmıştır.
* **Bağımsız Kaynak Havuzu ve Ekip Tükenmesi Uyumu:** Tablo 6.3'te `H-001` tek YBÜ yatağını doldurduktan sonra `H-002` ve `H-003` ayrı ekip havuzunu kullanan `KIRMIZI_ALAN` birimine alternatif olarak yönlendirilmiş (`ekip: 2 -> 1 -> 0`); `H-004` geldiğinde boş ameliyathane salonu olmasına rağmen cerrahi ekip `0` olduğundan talep güvenli biçimde reddedilmiştir (`5 -> 5` düğüm, `%0.00` budama).

### 6.5. `modules/modul3_alfabeta.py` Kod Yapısı

* **`statik_degerlendir(durum)`:** Yaprak düğüm puanlamasını 4 bileşenli formülle hesaplar.
* **`alfabeta_hesapla(...)`:** $\alpha/\beta$ sınırlarını güncelleyerek erken kesme uygular; `dugum_sayisi` ve `budanan_dal` sayaçlarını doldurur.
* **`kaynak_tahsis_et(...)` ve `performans_analizi_yap(...)`:** Aynı ağaçta Minimax ve Alfa-Beta'yı birlikte çalıştırır; ilk fonksiyon gerçek `HastaneDurumu` sayaçlarını güncelleyip `KaynakKarari` döndürürken, ikinci fonksiyon raporlama metriklerini (skor, düğüm, tasarruf %, ms süre) üretir.

---

## 7. Mantıksal Bilgi Tabanı ve IF-THEN Kural Tasarımı (Modül 4A)

> **Sorumlu Üye:** Said Abou Allail (7. Üye, `B221200571`) | **Kaynak Dosya:** `modules/modul4_kurallar.py`

### 7.1. Modülün Amacı ve Kural Tabanlı Mimari

Modül 4, hastanın sayısal ölçümlerini ve belirtilerini sembolik tıbbi olgulara dönüştürerek ön tanı adaylarını ve hedef klinik birimi belirler. Tasarım iki katmana ayrılmıştır: **Bilgi Tabanı (`modules/modul4_kurallar.py`)** eşik sabitlerini, 22 IF-THEN kuralını ve öncelik çözümlemesini tanımlar; **Çıkarım Motoru (`modules/modul4_cikarim.py`, Bölüm 8)** ise bu kuralları ileri zincirleme ile çalıştırıp adım adım açıklama izi üretir.

### 7.2. Tıbbi Olgular ve Eşik Değerleri

`olgulari_cikar(hasta)` fonksiyonu, `Hasta` nesnesindeki ölçümleri eşik sabitleriyle karşılaştırarak tekrarsız bir olgu kümesi (`set`) üretir. Laboratuvar tahlilleri sözlük biçiminde okunur ve `isinstance` yerine `type(deger) in (int, float)` denetimi kullanılır; böylece Python'da `int` alt sınıfı olan `True`/`False` Boolean değerleri yanlışlıkla sayısal tahlil sonucu kabul edilmez. Herhangi bir yüksek sayısal tahlil `anormal_tahlil` olgusunu tetikler; `BELIRTI_OLGULARI` listesinden hiçbiri üretilmezse varsayılan poliklinik kuralı için `risk_bulgusu_yok` eklenir.

**Tablo 7.1 - Sembolik Tıbbi Olgular ve Üretilme Koşulları**

| Olgu | Klinik Anlamı | Üretilme Koşulu |
| :--- | :--- | :--- |
| `ates_var` | Yüksek ateş | `ates >= 38.0` $^\circ\text{C}$ |
| `tasikardi` / `bradikardi` | Hızlı / yavaş nabız | `nabiz > 100` / `nabiz < 50` atım/dk |
| `nabiz_anormal` | Anormal kalp hızı | `tasikardi` veya `bradikardi` |
| `hipertansiyon` | Yüksek tansiyon | Sistolik `>= 140` veya diyastolik `>= 90` mmHg |
| `hipertansif_kriz` | Hipertansif kriz | Sistolik `>= 180` veya diyastolik `>= 120` mmHg |
| `hipotansiyon` | Düşük tansiyon | Sistolik `< 90` mmHg |
| `siddetli_agri` / `orta_agri` | Şiddetli / orta ağrı | `agri_seviyesi >= 8` / `5 <= agri_seviyesi < 8` |
| `gogus_agrisi` | Göğüs ağrısı belirtisi | `gogus_agrisi == True` |
| `ileri_yas` | İleri yaş riski | `yas >= 65` |
| `troponin_yuksek` | Kardiyak troponin yüksekliği | Boolean olmayan sayısal `troponin >= 0.04` ng/mL (`+ anormal_tahlil`) |
| `ckmb_yuksek` | CK-MB yüksekliği | Boolean olmayan sayısal `ckmb > 5` ng/mL (`+ anormal_tahlil`) |
| `lokositoz` | Lökosit yüksekliği | Boolean olmayan sayısal `wbc > 11000` /mm$^3$ (`+ anormal_tahlil`) |
| `anormal_tahlil` | Anormal laboratuvar bulgusu | `troponin_yuksek`, `ckmb_yuksek` veya `lokositoz` |
| `risk_bulgusu_yok` | Belirti / risk yok | `BELIRTI_OLGULARI` içinden hiçbir olgu üretilmemişse |

### 7.3. 22 IF-THEN Kuralı ve Öncelik Kademeleri

Kurallar sabit `if-else` blokları yerine `kural_olustur()` şablonuyla standart sözlükler halinde (`id`, `kosullar`, `sonuc`, `oncelik`, `tani`, `hedef_birim`, `aciklama`) tutulur. Bu sayede çıkarım motoru bilgi tabanını veri olarak okuyabilir ve karar gerekçesini açıklayabilir.

* **Ara Kurallar (`K01`–`K05`):** Doğrudan birim atamaz; çok adımlı zincirleme için ara klinik olgular üretir.
* **Karar Kuralları (`K06`–`K22`):** Ön tanı ve hedef birim üretir. Öncelik skalası hayati tehlike (`100–75`), sistemik enfeksiyon (`70–50`), acil gözlem (`45–25`) ve düşük risk (`0`) kademelerinden oluşur.

**Tablo 7.2 - Mantıksal Bilgi Tabanı (22 IF-THEN Kuralı)**

| ID | IF Koşulları (VE Bağlacı) | THEN Sonuç / Ön Tanı | Hedef Birim | Öncelik |
| :-: | :--- | :--- | :--- | :-: |
| **K01** | `ates_var` $\land$ `lokositoz` | `enfeksiyon` *(ara olgu)* | — | — |
| **K02** | `enfeksiyon` $\land$ `tasikardi` | `sirs` *(ara olgu)* | — | — |
| **K03** | `gogus_agrisi` $\land$ `troponin_yuksek` | `akut_koroner_sendrom` *(ara olgu)* | — | — |
| **K04** | `gogus_agrisi` $\land$ `ckmb_yuksek` | `akut_koroner_sendrom` *(ara olgu)* | — | — |
| **K05** | `hipertansif_kriz` $\land$ `ileri_yas` | `inme_riski` *(ara olgu)* | — | — |
| **K06** | `akut_koroner_sendrom` | Akut Koroner Sendrom | `KARDIYOLOJI_YBU` | 100 |
| **K07** | `bradikardi` $\land$ `hipotansiyon` | Hemodinamik İnstabilite | `KIRMIZI_ALAN` | 98 |
| **K08** | `sirs` $\land$ `hipotansiyon` | Septik Şok Şüphesi | `GENEL_YBU` | 95 |
| **K09** | `siddetli_agri` $\land$ `tasikardi` $\land$ `hipotansiyon` | İç Kanama Şüphesi | `AMELIYATHANE_1` | 90 |
| **K10** | `inme_riski` | İnme Şüphesi | `NOROLOJI_INME` | 85 |
| **K11** | `hipotansiyon` | Hipotansiyon | `KIRMIZI_ALAN` | 80 |
| **K21** | `hipertansif_kriz` | Hipertansif Kriz | `KIRMIZI_ALAN` | 75 |
| **K12** | `sirs` | SIRS / Sistemik Enfeksiyon | `DAHILIYE_SERVISI` | 70 |
| **K13** | `enfeksiyon` | Akut Enfeksiyon | `DAHILIYE_SERVISI` | 50 |
| **K14** | `gogus_agrisi` | Göğüs Ağrısı - EKG/Troponin Takibi | `SARI_ALAN` | 45 |
| **K22** | `anormal_tahlil` | Anormal Tahlil Takibi | `SARI_ALAN` | 42 |
| **K15** | `siddetli_agri` | Şiddetli Ağrı | `SARI_ALAN` | 40 |
| **K16** | `ates_var` | Ateş Takibi | `SARI_ALAN` | 35 |
| **K17** | `nabiz_anormal` | Nabız Bozukluğu | `SARI_ALAN` | 30 |
| **K18** | `orta_agri` | Orta Düzey Ağrı | `SARI_ALAN` | 30 |
| **K19** | `hipertansiyon` | Hipertansiyon Takibi | `SARI_ALAN` | 25 |
| **K20** | `risk_bulgusu_yok` | Ayaktan Poliklinik Muayenesi | `YESIL_ALAN` | 0 |

### 7.4. Çakışma Çözümü ve Test Vakası Doğrulaması

Birden fazla karar kuralı aynı anda tetiklendiğinde `cakisma_coz()` üç kademeli deterministik bir çözüm uygular: (1) en yüksek `oncelik` değeri kazanır; (2) öncelikler eşitse koşul sayısı fazla olan (daha özgül) kural seçilir; (3) her ikisi de eşitse bilgi tabanında önce tanımlanan kural korunur.

**Tablo 7.3 - Referans Test Vakalarında Tetiklenen Kurallar ve Kazanan Kararlar**

| Vaka | Tetiklenen Kurallar (Çalışma Sırasıyla) | Kazanan Kural (Öncelik) | Hedef Birim |
| :--- | :--- | :---: | :--- |
| **H-001** (Ali Veli) | `K03`, `K04`, `K14`, `K15`, `K16`, `K17`, `K19`, `K22`, `K06` | `K06` (100) | `KARDIYOLOJI_YBU` |
| **H-002** (Ayşe Demir) | `K01`, `K16`, `K17`, `K18`, `K22`, `K02`, `K13`, `K12` | `K12` (70) | `DAHILIYE_SERVISI` |
| **H-003** (Mehmet Kaya) | `K20` | `K20` (0) | `YESIL_ALAN` |

### 7.5. `modules/modul4_kurallar.py` Kod Yapısı

**Tablo 7.4 - Bilgi Tabanı Bileşenleri**

| Bileşen | Görevi |
| :--- | :--- |
| Eşik sabitleri (`ATES_ESIGI`, `TROPONIN_ESIGI` vb.) | Klinik sınır değerlerini tek merkezde tanımlar. |
| `BELIRTI_OLGULARI` | Hiçbiri mevcut değilse `risk_bulgusu_yok` olgusunu tetikler. |
| `olgulari_cikar(hasta)` | Hasta ölçümlerini ve sayısal tahlilleri sembolik olgu kümesine (`set`) çevirir. |
| `kural_olustur(...)` ve `kurallari_getir()` | 22 IF-THEN kuralını standart sözlük listesi olarak döndürür. |
| `cakisma_coz(tetiklenen_kurallar)` | Öncelik, özgüllük ve tanımlanma sırasına göre kazanan karar kuralını seçer. |

---

## 8. Çıkarım Motoru, İleri Zincirleme ve Açıklanabilirlik (Modül 4B)

> **Sorumlu Üye:** Agah Faruk Küçük (8. Üye, `B241200004`) | **Kaynak Dosya:** `modules/modul4_cikarim.py`

### 8.1. Modülün Amacı ve Sistem Akışındaki Yeri

`modules/modul4_cikarim.py`, Bölüm 7'de tanımlanan sembolik olgu ve 22 IF-THEN kuralından oluşan bilgi tabanını **Modus Ponens** ve **ileri zincirleme (*forward chaining*)** yöntemiyle işleyerek ön tanı listesi (`on_tanilar`), öncelikli hedef birim (`hedef_birim`) ve adım adım gerekçe izleri (`aciklama_izleri`) üretir. Çıkarım çıktısı `CikarimSonucu` nesnesi olarak `SistemOrtak.vaka_analiz_et(hasta)` boru hattının ilk adımından Modül 3 ve GUI katmanlarına aktarılır.

```text
  [models.Hasta: vital bulgular, belirtiler, tahliller]
                         |
                         v
  +-------------------------------------------------------+
  | MODUL 4B - CIKARIM MOTORU (modul4_cikarim.py)         |
  |  olgulari_cikar() -> baslangic olgulari               |
  |  IF-THEN kurallari -> ileri zincirleme / Modus Ponens |
  |  cakisma_coz() -> oncelikli hedef birim               |
  +-------------------------------------------------------+
                |                         |
                v                         v
       [on_tanilar, hedef_birim]   [aciklama_izleri]
                |
                v
  [Modul 3: kaynak tahsisi] -> [Modul 2: rota arama]
```

### 8.2. Modus Ponens ve İleri Zincirleme Algoritması

Kural motoru herhangi bir Prolog kütüphanesi kullanmadan doğrudan önermesel mantığın **Modus Ponens** çıkarım kuralını uygular:

$$
(P_1 \land P_2 \land \dots \land P_n) \rightarrow Q,\quad
P_1, P_2, \dots, P_n \text{ doğruysa } Q \text{ çıkarılır.}
$$

Kodda `all(kosul in olgular for kosul in kural["kosullar"])` ifadesi `IF` koşullarının tamamını denetler; hepsi çalışma kümesinde mevcutsa `olgular.add(kural["sonuc"])` ile `THEN` sonucu yeni olgu olarak eklenir. `cikarim_yap(hasta)` algoritması sabit noktaya ulaşana dek şu döngüyü işletir:

1. `olgulari_cikar(hasta)` ile başlangıç olguları alınır ve `olgular` çalışma kümesi oluşturulur.
2. Henüz çalışmamış (`kural["id"] not in calisan_kurallar`) ve tüm koşulları `olgular` içinde bulunan kurallar `uygun_kurallar` listesine toplanır.
3. Uygun kuralların kimlikleri `calisan_kurallar` kümesine eklenerek her kuralın aynı çıkarımda en fazla bir kez çalışması garanti altına alınır.
4. Her kuralın `sonuc` olgusu çalışma kümesine eklenir, `_kural_izini_olustur(kural)` ile açıklama izi kaydedilir ve `hedef_birim is not None` olan karar kuralları ayrıca saklanır.
5. Yeni üretilen olgular bir sonraki turda yeni kuralları tetikler; uygulanabilir kural kalmadığında döngü sonlanır.

#### Çok Adımlı İleri Zincirleme Örneği (`H-002`)

```text
ates_var + lokositoz
        | K01 (Tur 1)
        v
    enfeksiyon + tasikardi
        | K02 (Tur 2)
        v
       sirs  --->  K12 (Tur 3)  --->  DAHILIYE_SERVISI (Öncelik 70)
```

### 8.3. Ön Tanı Seçimi ve Açıklanabilirlik Mekanizması

Çıkarım döngüsü bittiğinde `tetiklenen_karar_kurallari` listesi `cakisma_coz()` fonksiyonuna gönderilir. Tetiklenen tüm karar kurallarının ön tanıları tekrarsız biçimde `on_tanilar` listesinde birleştirilirken, `hedef_birim` yalnızca öncelik çözümlemesini kazanan kuraldan alınır.

`_kural_izini_olustur(kural)` her kuralın hazır açıklama metnini kullanır (boşsa koşulları ve sonucu otomatik birleştirerek gerekçe cümlesi üretir). Böylece `CikarimSonucu.aciklama_izleri` listesi; (i) başlangıç olgularını, (ii) tur tur çalışan her kuralın neden-sonuç gerekçesini ve (iii) öncelik çözümlemesi sonucunu içererek klinik kararın tam şeffaflıkla denetlenmesini sağlar.

### 8.4. Odaklı Test Senaryoları ve Doğrulama

**Tablo 8.1 - Çıkarım Motoru Odaklı Doğrulama Senaryoları**

| Test Senaryosu | Beklenen Hedef Birim | Doğrulanan Kural Akışı |
| :--- | :--- | :--- |
| Akut koroner sendrom (`H-001`) | `KARDIYOLOJI_YBU` | `K03`, `K04` $\rightarrow$ `K06` |
| Ateş, lökositoz ve taşikardi (`H-002`) | `DAHILIYE_SERVISI` | `K01` $\rightarrow$ `K02` $\rightarrow$ `K12` / `K13` |
| Belirti / risk bulgusu olmayan vaka (`H-003`) | `YESIL_ALAN` | `K20` |
| Hipertansif kriz | `KIRMIZI_ALAN` | `K21` |
| Yüksek troponin (göğüs ağrısı olmadan) | `SARI_ALAN` | `K22` |
| Boolean tahlil girdisi (`True`) | `YESIL_ALAN` | `K22` tetiklenmez; `K20` çalışır |

Tüm odaklı senaryolarda ve Modül 5 entegrasyonu tamamlandıktan sonra yürütülen tam sistem uçtan uca testlerinde (Bölüm 10.5) hedef birimler, ön tanı listeleri ve açıklama izleri hatasız doğrulanmıştır.

### 8.5. `modules/modul4_cikarim.py` Kod Yapısı

**Tablo 8.2 - Çıkarım Motoru Fonksiyon Özeti**

| Fonksiyon | Görevi |
| :--- | :--- |
| `_kural_izini_olustur(kural)` | Kuralın hazır `aciklama` metnini biçimlendirir; boşsa koşul–sonuç gerekçesi üretir. |
| `cikarim_yap(hasta)` | İleri zincirleme döngüsünü işletir, çakışmayı çözer ve `CikarimSonucu` döndürür. |

---

## 9. Bulanık Mantık (Mamdani) Triyaj Denetleyicisi (Modül 5)

> **Sorumlu Üye:** Yusuf İslam Kaya (9. Üye, `B241200030`) | **Kaynak Dosya:** `modules/modul5_fuzzy.py`

### 9.1. Modülün Amacı ve Sistem Akışındaki Yeri

Acil servise başvuran hastaların ateş, nabız, tansiyon ve ağrı gibi sürekli yaşamsal bulgularını kesin `if-else` eşikleriyle sınıflandırmak, sınır vakalarda ani ve hatalı öncelik sıçramalarına yol açar. `SistemOrtak.vaka_analiz_et(hasta)` akışının ikinci adımında yer alan **Modül 5**, bu klinik belirsizliği Mamdani bulanık mantık modeliyle işleyerek `0–100` aralığında sürekli bir **Aciliyet Puanı** ve kategorik **Risk Seviyesi** üretir. Çıktı `BulanikSonuc` nesnesi içinde hem **Modül 3** statik değerlendirme fonksiyonuna hem de **GUI** triyaj kartına aktarılır.

```text
  [Hasta Verisi: ates, nabiz, buyuk/kucuk tansiyon, agri, gogus_agrisi, yas]
                                    |
                                    v
  +-------------------------------------------------------------------+
  | MODUL 5 - BULANIK MANTIK TRIYAJ SISTEMI (modul5_fuzzy.py)         |
  |  1. girdileri_bulaniklastir() -> 5 vital girdi (Ucgen & Yamuk)    |
  |  2. mamdani_cikarim()         -> 10 IF-THEN kurali (Min / Max)    |
  |  3. centroid_hesapla()        -> Agirlik merkezi ile 0-100 skor   |
  +-------------------------------------------------------------------+
                 |                                      |
                 v                                      v
  [Modul 3 - Kaynak Tahsisi]             [GUI - gui/app.py]
   - aciliyet_puani (0-100)               - Risk etiketi (Dusuk..Kritik)
   - Kritik hasta onceligi                - Uyelik dereceleri sozlugu
```

### 9.2. Matematiksel Modelleme ve Üyelik Fonksiyonları

Herhangi bir harici bulanık mantık kütüphanesi kullanılmadan iki temel üyelik fonksiyonu saf Python ile geliştirilmiştir:

* **Üçgen Üyelik Fonksiyonu (`ucgen_uyelik`):** Orta ve geçiş bölgelerindeki dilsel kümeler için:

$$
\mu_{\text{üçgen}}(x; a, b, c) = \begin{cases} 0, & x \le a \text{ veya } x \ge c \\ \dfrac{x - a}{b - a}, & a < x \le b \\ \dfrac{c - x}{c - b}, & b < x < c \end{cases}
$$

* **Yamuk Üyelik Fonksiyonu (`yamuk_uyelik`):** Alt ve üst uç değerlerde üyeliğin $1.0$ seviyesinde plato oluşturması için:

$$
\mu_{\text{yamuk}}(x; a, b, c, d) = \begin{cases} 0, & x \le a \text{ veya } x \ge d \\ 1, & b \le x \le c \\ \dfrac{x - a}{b - a}, & a < x < b \\ \dfrac{d - x}{d - c}, & c < x < d \end{cases}
$$

**Tablo 9.1 - Girdi ve Çıktı Değişkenlerinin Dilsel Kümeleri ve Parametreleri**

| Değişken | Birim | Dilsel Kümeler ve Köşe Noktaları | Fonksiyon Tipi |
| :--- | :--- | :--- | :--- |
| **Vücut Ateşi (`ates`)** | $^\circ\text{C}$ | Düşük $[30.0, 30.0, 35.5, 36.2]$, Normal $[36.0, 36.8, 37.6]$, Yüksek $[37.3, 38.3, 39.3]$, Kritik $[38.8, 39.5, 43.0, 43.0]$ | Yamuk & Üçgen |
| **Nabız (`nabiz`)** | atım/dk | Düşük $[20, 20, 50, 60]$, Normal $[55, 75, 100]$, Yüksek $[90, 115, 135]$, Kritik $[125, 145, 220, 220]$ | Yamuk & Üçgen |
| **Büyük Tansiyon** | mmHg | Düşük $[40, 40, 85, 95]$, Normal $[90, 115, 135]$, Yüksek $[130, 150, 175]$, Kritik $[165, 185, 260, 260]$ | Yamuk & Üçgen |
| **Küçük Tansiyon** | mmHg | Düşük $[20, 20, 55, 65]$, Normal $[60, 75, 88]$, Yüksek $[85, 95, 110]$, Kritik $[105, 115, 160, 160]$ | Yamuk & Üçgen |
| **Ağrı Seviyesi (`agri`)** | $0\text{--}10$ | Hafif $[0, 0, 2, 4]$, Orta $[3, 5, 7]$, Şiddetli $[6, 8, 10, 10]$ | Yamuk & Üçgen |
| **Aciliyet Puanı (Çıktı)** | $0\text{--}100$ | Düşük $[0, 0, 20, 35]$, Orta $[25, 45, 65]$, Yüksek $[55, 72, 88]$, Kritik $[80, 90, 100, 100]$ | Yamuk & Üçgen |

*(Laboratuvar tahlilleri olan `troponin`, `ckmb` ve `wbc` değerleri sembolik kural tabanında — Modül 4, `K03`/`K04`/`K22` — işlenmekte olup, Modül 5 odak olarak beş sürekli vital bulgu ile göğüs ağrısı ve ileri yaş klinik belirteçlerini değerlendirir.)*

### 9.3. Mamdani Çıkarım Kural Tabanı ve Birleştirme

`mamdani_cikarim(uyelikler, gogus_agrisi, yas=35)` fonksiyonu 10 klinik kuralı işletir; `VE` bağlacı için `min`, `VEYA` bağlacı için `max` operatörünü uygular. Aynı çıktı kümesini tetikleyen kuralların birleşik ateşleme gücü $\alpha_k = \max_i(\mu_{\text{kural}_i})$ olarak hesaplanır.

**Tablo 9.2 - Mamdani Bulanık Çıkarım Kuralları (`K1`–`K10`)**

| Kural | Koşul (IF) | Sonuç (THEN) | Operatör / Ağırlık |
| :-: | :--- | :--- | :--- |
| **K1** | Ateş Normal **VE** Nabız Normal **VE** Büyük Tansiyon Normal **VE** Ağrı Hafif | Aciliyet `dusuk` | `min(...)` |
| **K2** | Ateş Yüksek **VEYA** Ağrı Orta | Aciliyet `orta` | `max(...)` |
| **K3** | Nabız Yüksek **VE** Büyük Tansiyon Yüksek | Aciliyet `yuksek` | `min(...)` |
| **K4** | Ağrı Şiddetli | Aciliyet `yuksek` | Doğrudan üyelik |
| **K5** | Ateş Yüksek **VE** Nabız Yüksek | Aciliyet `yuksek` | `min(...)` |
| **K6** | Küçük Tansiyon Yüksek | Aciliyet `yuksek` | Doğrudan üyelik |
| **K7** | Ateş Kritik **VEYA** Nabız Kritik **VEYA** Büyük/Küçük Tansiyon Kritik | Aciliyet `kritik` | `max(...)` |
| **K8** | Büyük/Küçük Tansiyon Düşük (Hipotansiyon) **VEYA** Nabız Düşük (Bradikardi) | Aciliyet `kritik` | `max(...)` |
| **K9** | Göğüs Ağrısı Var ise: Nabız Yüksek/Kritik **VEYA** Ağrı Orta/Şiddetli $\rightarrow$ `kritik`; ayrıca `yuksek` taban `0.5` | Aciliyet `kritik` & `yuksek` | `max(...)` + `0.5` taban |
| **K10** | Yaş $\ge 65$ **VE** (Ateş Yüksek $> 0.4$ **VEYA** Büyük Tansiyon Yüksek $> 0.4$) | Aciliyet `yuksek` | Sabit ağırlık (`0.75`) |

### 9.4. Durulaştırma (Centroid) ve Karmaşıklık Analizi

Mamdani kırpılmış (*alpha-cut*) çıktı kümeleri birleştirilir ve $[0, 100]$ evreninde $\Delta x = 0.5$ adım aralığıyla ($N = 201$ örnekleme noktası) ağırlık merkezi (**Centroid**) hesaplanır:

$$
\mu_{\text{birleşik}}(x) = \max_{k \in \{\text{dusuk, orta, yuksek, kritik}\}} \min\!\left(\alpha_k,\; \mu_{\text{çıktı}, k}(x)\right), \qquad
z^* = \frac{\sum_{x=0}^{100} x \cdot \mu_{\text{birleşik}}(x)}{\sum_{x=0}^{100} \mu_{\text{birleşik}}(x)}
$$

* **Risk Sınıflandırması (`risk_seviyesi_bul`):** Payda sıfır ise güvenli varsayılan olarak `50.0` döndürülür. $z^* < 30$ $\rightarrow$ `"Düşük"`, $30 \le z^* < 55$ $\rightarrow$ `"Orta"`, $55 \le z^* < 80$ $\rightarrow$ `"Yüksek"`, $z^* \ge 80$ $\rightarrow$ `"Kritik"`.
* **Karmaşıklık:** Girdi değişken sayısı ($V = 5$), kural sayısı ($R = 10$) ve örnekleme noktası ($N = 201$) sabit olduğundan algoritma $O(1)$ sabit zaman ve $O(1)$ bellek karmaşıklığıyla milisaniye altında çalışır.

### 9.5. Deneysel Test Senaryoları ve Doğrulanan Sonuçlar

**Tablo 9.3 - Farklı Klinik Profillerde `bulanik_triyaj_hesapla()` Canlı Test Sonuçları**

| Test Vakası | Vital Bulgular (Ateş / Nabız / Tansiyon / Ağrı) | Göğüs Ağrısı | Hesaplanan Puan ($z^*$) | Risk Seviyesi | Aktif Çıktı Kümeleri ($\alpha$) |
| :--- | :--- | :-: | :-: | :-: | :--- |
| **H-001 (Ali Veli, 64Y)** | $39.1^\circ\text{C}$ / $132$ / $165\text{--}100$ / $9$ | Var | **74.71** | `Yüksek` | `kritik: 1.00`, `yuksek: 1.00`, `orta: 0.20` |
| **H-002 (Ayşe Demir, 42Y)** | $38.0^\circ\text{C}$ / $104$ / $135\text{--}85$ / $5$ | Yok | **55.46** | `Yüksek` | `orta: 1.00`, `yuksek: 0.56` |
| **H-003 (Mehmet Kaya, 24Y)** | $36.8^\circ\text{C}$ / $76$ / $115\text{--}75$ / $2$ | Yok | **14.34** | `Düşük` | `dusuk: 0.96` |
| **Ek Vaka A (Orta Ateş/Ağrı)** | $38.2^\circ\text{C}$ / $92$ / $125\text{--}80$ / $5$ | Yok | **47.61** | `Orta` | `orta: 1.00`, `yuksek: 0.08` |
| **Ek Vaka B (Hipotansiyon/Şok)** | $35.6^\circ\text{C}$ / $48$ / $80\text{--}50$ / $3$ | Yok | **92.09** | `Kritik` | `kritik: 1.00` |
| **Ek Vaka C (Stabil / Yeşil Alan)** | $36.7^\circ\text{C}$ / $74$ / $118\text{--}76$ / $1$ | Yok | **14.68** | `Düşük` | `dusuk: 0.85` |

* **Sınır Değer Geçişliliği:** Ek Vaka A'da ateş $38.2^\circ\text{C}$ ve nabız $92$ iken nabız kısmi üyelikle `orta` (`1.00`) ve `yuksek` (`0.08`) kümelerini birlikte besleyerek keskin sıçrama olmadan `47.61` (`Orta`) skorunu üretmiştir.
* **Çoklu Küme Dengelemesi:** `H-001` vakasında `kritik` (`1.00`) ve `yuksek` (`1.00`) kümeleri birlikte tam ateşlendiği ve `orta` (`0.20`) kısmi katkı verdiği için Centroid ağırlık merkezi `74.71` (`Yüksek`) değerinde dengelenmiş; yalnızca `kritik` kümenin tek başına tam ateşlendiği hipotansiyon/şok vakasında (Ek Vaka B) skor `92.09` (`Kritik`) düzeyine yükselmiştir.

### 9.6. `modules/modul5_fuzzy.py` Kod Yapısı

* **`ucgen_uyelik` ve `yamuk_uyelik`:** Sıfıra bölme korumalı üyelik hesapları.
* **`girdileri_bulaniklastir(hasta)`:** 5 vital parametreyi iç içe üyelik sözlüğüne dönüştürür.
* **`mamdani_cikarim(uyelikler, gogus_agrisi, yas=35)`:** 10 klinik kuralı çalıştırarak çıktı kümesi aktivasyonlarını üretir.
* **`cikti_uyeligi`, `centroid_hesapla`, `risk_seviyesi_bul`, `bulanik_triyaj_hesapla`:** Durulaştırma, risk sınıflandırması ve `BulanikSonuc` paketlemesini yürütür.

---

## 10. Grafik Arayüz (GUI), Sistem Entegrasyonu ve Uçtan Uca Test

> **Sorumlu Üye:** Zehra Ebrar Erbağ (10. Üye, `B241200043`) | **Kaynak Dosya:** `gui/app.py`

### 10.1. Modülün Amacı ve Sistem Akışındaki Yeri

Bu modül, önceki bölümlerde detaylandırılan beş temel yapay zeka modülünü son kullanıcı etkileşimine açık, gerçek zamanlı ve görsel bir karar destek ekranında birleştirir. Uygulama `main.py` içerisindeki `arayuzu_baslat(koordinator, test_vakalari)` çağrısıyla başlatılır ve `SistemOrtak.vaka_analiz_et(hasta)` orkestratörü üzerinden üretilen tüm karar nesnelerini tek bir arayüzde görselleştirir.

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

### 10.2. Sıfırdan Arayüz Mimarisi ve Bileşen Tasarımı

Sıfırdan gerçekleme kuralı doğrultusunda harici görselleştirme veya graf çizim kütüphanesi (`networkx`, `matplotlib` vb.) kullanılmamış; tüm bileşenler Python standart kütüphanesindeki `tkinter` ve `tkinter.ttk` ile `HastaneArayuzu` sınıfında kurulmuştur:

1. **Sol Veri Giriş ve Kontrol Paneli (`_sol_formu_kur`):**
   * *Hazır ve Rastgele Vaka Seçimi:* `Combobox` ile örnek vakaların yüklenmesi veya canlı demo sırasında rastgele acil vaka üretimi (`rastgele_vaka_getir`).
   * *Klinik ve Laboratuvar Parametreleri:* Ad soyad, yaş, vücut sıcaklığı ($^\circ\text{C}$), nabız (/dk), büyük/küçük tansiyon (mmHg), ağrı seviyesi (`0–10`), troponin, lökosit (WBC), göğüs ağrısı (`Checkbutton`) ve başlangıç konumu (`Combobox`).
   * *Hastane Kaynak Sayaçları (`Spinbox`):* Boş YBÜ yatağı, boş ameliyathane, müsait cerrahi ekip ve bekleyen planlı ameliyat sayılarının anlık güncellenmesi.
2. **Sağ Üst Karar Destek Kartları (`_sag_ekrani_kur`):**
   * *Triyaj Önceliği Kartı:* `BulanikSonuc.aciliyet_puani` (`0–100`) ve risk sınıfına (*Düşük, Orta, Yüksek, Kritik*) göre dinamik renk kodlaması.
   * *Kaynak ve Birim Ataması Kartı:* `KaynakKarari` üzerinden doğrudan onay, alternatif birime yönlendirme veya kapasite doluluğu nedeniyle tahsis reddi; fayda skoru, Minimax/Alfa-Beta düğüm sayıları, budanan düğüm adedi ve `%` tasarruf oranı.
   * *Ön Tanı ve Karar Gerekçesi Kartı:* `CikarimSonucu.on_tanilar` içinden en yüksek öncelikli ana tanının öne çıkarılması ve `aciklama_izleri` adımlarının kaydırılabilir (`Scrollbar`) metin alanında gösterimi.
3. **Sekmeli Karşılaştırma Tablosu ve Sevk Haritası (`ttk.Notebook`):**
   * *Sekme 1 (`Rota Algoritmaları Karşılaştırması`):* `Treeview` tablosunda 5 arama algoritmasının toplam maliyet $g(n)$, genişletilen düğüm sayısı, çalışma süresi (ms) ve rota adımlarının listelenmesi; `<<TreeviewSelect>>` olayıyla seçilen rotanın anlık olarak haritaya aktarılması.
   * *Sekme 2 (`Hastane Sevk Haritası`):* `Canvas` üzerinde 3 katlı ve 30 düğümlü yerleşkenin ölçekli çizimi.

### 10.3. Üç Katlı Yerleşke Grafının Matematiksel Ölçeklenmesi

30 düğümlü `HastaneGrafi` modelinde dikey asansör şaftları her katta aynı düzlem koordinatlarını paylaşır (ör. `ACIL_ASANSOR_K0`, `K1` ve `K2` düğümleri $(15, 42)$ noktasındadır). Farklı katlardaki düğümlerin üst üste binmesini önlemek için `Canvas` yatayda üç kat bölgesine ($k \in \{0, 1, 2\}$) ayrılmış ve her kattaki koordinatlar doğrusal min-maks normalizasyonu ile piksel sınırlarına eşlenmiştir:

$$
X_{\text{ekran}} = x_{1}^{(k)} + p_x + \frac{x - x_{\min}^{(k)}}{\max\!\left(1,\; x_{\max}^{(k)} - x_{\min}^{(k)}\right)} \cdot \left(x_{2}^{(k)} - x_{1}^{(k)} - 2p_x\right)
$$

$$
Y_{\text{ekran}} = y_{1} + \left(1 - \frac{y - y_{\min}^{(k)}}{\max\!\left(1,\; y_{\max}^{(k)} - y_{\min}^{(k)}\right)}\right) \cdot \left(y_{2} - y_{1}\right)
$$

`Canvas` ekseninde $y$ yukarıdan aşağıya arttığı için $1 - \text{oran}_y$ dönüşümü uygulanmış; böylece $y=0$ noktasındaki *Acil Giriş* alt cephede, $y=42$ noktasındaki asansör çekirdekleri ise üst cephede konumlanmıştır. Kat içi koridorlar düz mavi oklarla, katlar arası asansör geçişleri ise kesikli turuncu oklarla çizilir.

### 10.4. Savunmacı Veri Doğrulama ve Uç Durum Yönetimi

* **Tip Güvenliği:** `_formu_oku()` sayısal biçim hatalarını yakalayarak uyarı penceresi gösterir; `troponin` alanı hem sayısal (`float`) hem metin (`"normal"`) girdilerini destekler.
* **Yan Etkisiz Simülasyon:** `_sonuc_hesapla()` çağrısında `self.koordinator.durum = self.hastane_durumu.kopyala()` kullanılarak kullanıcı değiştirmeden arayüzdeki kaynak sayaçlarının istemsiz azalması engellenir.
* **Kapasite Tükenmesi ve Karantina:** Tüm kaynaklar `0` yapıldığında (`atanan_birim = None`) tablo ve harita hata üretmeden *"Kapasite yetersiz olduğu için sevk rotası oluşturulmadı"* bilgisini gösterir; izole düğümlerde `math.isfinite` kontrolü ile sonsuz maliyetler `"Ulaşılamaz"` olarak raporlanır.

### 10.5. Uçtan Uca 5 Modül Entegrasyon Test Sonuçları

Güncel kod tabanı üzerinde ortak `test_senaryolari.py` vakaları (`HastaneDurumu(1, 1, 2, 3)`, `derinlik = 4`) hem **GUI tekil analiz modunda** (her vaka taze başlangıç kapasitesiyle) hem de **CLI ardışık modunda** (tek `SistemOrtak` üzerinde kaynaklar eksilerek) çalıştırılmış ve aşağıdaki kesin sonuçlar doğrulanmıştır:

**Tablo 10.1 - Referans Test Vakalarında 5 Modül Uçtan Uca Test Özeti (GUI Modu: Taze Kapasite `1/1/2/3`)**

| Vaka | Klinik Bulgular Özeti | Modül 4 (Ana Ön Tanı $\rightarrow$ Hedef) | Modül 5 (Puan / Risk) | Modül 3 (Atanan, Fayda, MM$\to$AB, Tasarruf) | Modül 2 (`A*` Maliyeti / Düğüm) |
| :--- | :--- | :--- | :-: | :-: | :-: |
| **H-001 — Ali Veli (64Y)** | Göğüs ağrısı, Ateş `39.1°C`, Nabız `132`, KB `165/100`, Troponin `0.8`, CK-MB `12` | Akut Koroner Sendrom $\rightarrow$ `KARDIYOLOJI_YBU` | `74.71` (*Yüksek*) | `KARDIYOLOJI_YBU`, `100.59`, `35 -> 17` (**%51.43**) | `111.0` (`14`) |
| **H-002 — Ayşe Demir (42Y)** | Ateş `38.0°C`, Nabız `104`, KB `135/85`, Ağrı `5`, WBC `11400` | SIRS / Sistemik Enfeksiyon $\rightarrow$ `DAHILIYE_SERVISI` | `55.46` (*Yüksek*) | `DAHILIYE_SERVISI`, `79.64`, `49 -> 30` (**%38.78**) | `132.0` (`16`) |
| **H-003 — Mehmet Kaya (24Y)** | Ateş `36.8°C`, Nabız `76`, KB `115/75`, Ağrı `2`, WBC `7200` | Ayaktan Poliklinik Muayenesi $\rightarrow$ `YESIL_ALAN` | `14.34` (*Düşük*) | `YESIL_ALAN`, `10.60`, `49 -> 30` (**%38.78**) | `32.0` (`3`) |

**Tablo 10.2 - Ardışık CLI Yürütmesi (`python test_senaryolari.py`, Tek `SistemOrtak` Üzerinde)**

| Sıra / Vaka | Aciliyet Puanı (Risk) | Atanan Birim | Düğüm (MM $\rightarrow$ AB) | Budama Tasarrufu | İşlem Sonrası Kalan Kapasite (YBÜ/Amel./Ekip/Planlı) |
| :--- | :-: | :--- | :-: | :-: | :-: |
| 1. `H-001` (Ali Veli) | `74.71` (*Yüksek*) | `KARDIYOLOJI_YBU` | `35 -> 17` | **%51.43** | `0 / 1 / 2 / 3` |
| 2. `H-002` (Ayşe Demir) | `55.46` (*Yüksek*) | `DAHILIYE_SERVISI` | `21 -> 15` | **%28.57** | `0 / 1 / 2 / 3` |
| 3. `H-003` (Mehmet Kaya) | `14.34` (*Düşük*) | `YESIL_ALAN` | `21 -> 15` | **%28.57** | `0 / 1 / 2 / 3` |

*(Ardışık akışta `H-001` tek YBÜ yatağını doldurduğu için `H-002` ve `H-003` vakalarında `MIN` oyuncusunun YBÜ rezerve hamlesi kapanmış, oyun ağacı `49` düğümden `21` düğüme daralmış ve Alfa-Beta budama her iki vakada `%28.57` tasarruf sağlamıştır.)*

**Tablo 10.3 - Birinci Senaryo İçin 5 Arama Algoritması Karşılaştırması (`ACIL_GIRIS -> KARDIYOLOJI_YBU`)**

| Algoritma | Toplam Maliyet $g(n)$ | Genişletilen Düğüm | Optimalite | İzlenen Güzergah Özeti |
| :--- | :-: | :-: | :-: | :--- |
| **BFS** | `167.0` | `24` | Optimal Değil | Acil Giriş $\to$ Ana Hol $\to$ Genel Asansör (K0$\to$K1) $\to$ YBÜ Holü $\to$ Koroner YBÜ |
| **DFS** | `363.0` | `23` | Optimal Değil | Dolaylı koridor ve kat geçişlerini takip eden uzun rota |
| **UCS** | `111.0` | `20` | **Optimal** | Acil Giriş $\to$ Triyaj $\to$ Transfer Kor. $\to$ Acil Asansör (K0$\to$K1) $\to$ YBÜ Holü $\to$ Koroner YBÜ |
| **Greedy (Manhattan)** | `111.0` | `10` | Garanti Yok | Acil Giriş $\to$ Triyaj $\to$ Transfer Kor. $\to$ Acil Asansör (K0$\to$K1) $\to$ YBÜ Holü $\to$ Koroner YBÜ |
| **$A^*$ (Manhattan)** | `111.0` | `14` | **Optimal** | Acil Giriş $\to$ Triyaj $\to$ Transfer Kor. $\to$ Acil Asansör (K0$\to$K1) $\to$ YBÜ Holü $\to$ Koroner YBÜ |

---

## 11. Genel Mimari Değerlendirme, Sınırlılıklar ve Geliştirme Önerileri

Bütünleşik sistem beş yapay zeka yaklaşımını tek bir tutarlı karar destek hattında harici kütüphane bağımlılığı olmadan çalıştırmaktadır. Sistem düzeyinde yapılan teknik inceleme sonucunda tespit edilen sınırlılıklar ve ileri sürüm iyileştirme önerileri aşağıda özetlenmiştir:

1. **Klinik Prototip Kapsamı:** Sistem eğitim amaçlı kural, eşik ve simülasyon parametrelerine dayanan bir karar destek prototipidir; gerçek tıbbi tanı veya klinik müdahale yerine geçmez.
2. **Çekirdek Sözleşme İyileştirmeleri (`models.py`):** `HastaneDurumu` sınıfının açıklama satırı (*docstring*) hastaların değil kaynak kapasitelerinin durumunu yansıtacak şekilde düzeltilebilir; Python `@dataclass` ve tip ek açıklamaları ile `Hasta.tahlil_sonuclari` için savunmacı sözlük kopyalaması eklenebilir.
3. **Orkestratör Esnekliği (`ortak.py`):** `kaynak_karari.atanan_birim is None` durumunda 5 arama çağrısını kısa devre ile atlamak, `vaka_analiz_et()` metoduna `sezgisel`, `derinlik` ve `durumu_guncelle` parametreleri eklemek ve dönüş sözlüğünü tipli bir `AnalizPaketi` DTO'suna taşımak mimariyi güçlendirir.
4. **Başsız (*Headless*) Çalışma (`main.py`):** `argparse` ile `--cli` bayrağı ve grafik ekran bulunmayan ortamlar için `tk.TclError` geri dönüşü eklenebilir.
5. **Bulanık Mantık ve Laboratuvar Entegrasyonu (`modul5_fuzzy.py`):** Halihazırda yalnızca Modül 4 kural tabanında değerlendirilen `troponin` ve `wbc` gibi laboratuvar parametreleri, gelecek sürümlerde Modül 5 Mamdani üyelik fonksiyonlarına da eklenerek sembolik ve bulanık aciliyet skorlaması arasında daha yüksek duyarlılık sağlanabilir (örneğin `H-001` gibi yüksek troponinli vakaların `74.71 / Yüksek` yerine `Kritik` banda taşınması).

---

## Kaynakça

1. Russell, S., & Norvig, P. (2020). *Artificial Intelligence: A Modern Approach* (4th ed.). Pearson. *(Ajan mimarisi ve PEAS, ortam karakterizasyonu, bilgisiz/bilgili arama algoritmaları, Minimax ve $\alpha-\beta$ budama, önermesel mantık ve ileri zincirleme temel referansı.)*
2. Hart, P. E., Nilsson, N. J., & Raphael, B. (1968). A formal basis for the heuristic determination of minimum cost paths. *IEEE Transactions on Systems Science and Cybernetics*, 4(2), 100–107. *($A^*$ algoritması ve kabul edilebilir/tutarlı sezgisel fonksiyon koşulları.)*
3. Knuth, D. E., & Moore, R. W. (1975). An analysis of alpha-beta pruning. *Artificial Intelligence*, 6(4), 293–326. *(Sıfır toplamlı oyun ağaçlarında Alfa-Beta budamanın optimalite ve $O(b^{d/2})$ karmaşıklık analizi.)*
4. Zadeh, L. A. (1965). Fuzzy sets. *Information and Control*, 8(3), 338–353. *(Bulanık küme kuramı ve üyelik fonksiyonlarının matematiksel temelleri.)*
5. Mamdani, E. H., & Assilian, S. (1975). An experiment in linguistic synthesis with a fuzzy logic controller. *International Journal of Man-Machine Studies*, 7(1), 1–13. *(Mamdani min-max bulanık çıkarım mekanizması ve Centroid durulaştırma yaklaşımı.)*
6. Buchanan, B. G., & Shortliffe, E. H. (1984). *Rule-Based Expert Systems: The MYCIN Experiments of the Stanford Heuristic Programming Project*. Addison-Wesley. *(Tıbbi karar destek sistemlerinde kural tabanlı bilgi gösterimi ve açıklanabilirlik izleri.)*

---

## Ek A. Hastane Yerleşkesi Kat Planları, Düğüm/Kenar Tabloları ve Graf Entegrasyon Arayüzü

> **Sorumlu Üye:** Metehan Şahin (2. Üye, `B251200353`) | **Kaynak Dosya:** `modules/modul1_ajan.py`

Bu ek bölüm, Bölüm 2'de özetlenen 2 bloklu, 3 katlı, 30 düğümlü ve 39 bağlantılı hastane yerleşkesi grafı $G = (V, E)$ için kat planı şemalarını, tüm kenar maliyetlerini, düğüm koordinatlarını, takma ad eşlemelerini ve modüller arası programlama arayüzünü (API) eksiksiz referans olarak sunar.

### A.1. Bina İskeleti ve Kat Planları

#### Bina ve Blok İskeleti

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

#### Kat 0 — Zemin Kat (Acil Servis, Triyaj ve Tanı | 13 Düğüm, 15 Koridor)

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

**Tablo A.1 - Kat 0 Kenar Bağlantıları ve Maliyetleri (15 Koridor)**

| Kaynak Düğüm | Hedef Düğüm | Toplam Maliyet | Mesafe + Ek | Geçiş Tipi |
| :--- | :--- | :-: | :-: | :--- |
| `ACIL_GIRIS` | `TRIYAJ_MASASI` | 12 | 12 + 0 | `koridor` |
| `ACIL_GIRIS` | `ZEMIN_ANA_HOL` | 68 | 51 + 17 | `kalabalik_koridor` |
| `TRIYAJ_MASASI` | `ACIL_TRANSFER_KORIDORU` | 15 | 14 + 1 | `acil_koridor` |
| `TRIYAJ_MASASI` | `YESIL_ALAN` | 20 | 19 + 1 | `kalabalik_koridor` |
| `TRIYAJ_MASASI` | `B_SERVIS_KORIDORU_K0` | 42 | 40 + 2 | `koridor` |
| `ACIL_TRANSFER_KORIDORU` | `KIRMIZI_ALAN` | 20 | 19 + 1 | `acil_koridor` |
| `ACIL_TRANSFER_KORIDORU` | `SARI_ALAN` | 17 | 16 + 1 | `koridor` |
| `ACIL_TRANSFER_KORIDORU` | `RADYOLOJI` | 28 | 27 + 1 | `acil_koridor` |
| `ACIL_TRANSFER_KORIDORU` | `ACIL_ASANSOR_K0` | 22 | 21 + 1 | `acil_koridor` |
| `ACIL_TRANSFER_KORIDORU` | `ZEMIN_ANA_HOL` | 35 | 25 + 10 | `kalabalik_koridor` |
| `ZEMIN_ANA_HOL` | `GENEL_ASANSOR_K0` | 28 | 16 + 12 | `kalabalik_koridor` |
| `ZEMIN_ANA_HOL` | `B_SERVIS_KORIDORU_K0` | 36 | 29 + 7 | `kalabalik_koridor` |
| `ZEMIN_ANA_HOL` | `B_ASANSOR_K0` | 40 | 35 + 5 | `koridor` |
| `B_SERVIS_KORIDORU_K0` | `LABORATUVAR` | 10 | 8 + 2 | `koridor` |
| `B_SERVIS_KORIDORU_K0` | `B_ASANSOR_K0` | 35 | 34 + 1 | `koridor` |

#### Kat 1 — 1. Kat (Yoğun Bakım ve Cerrahi | 10 Düğüm, 10 Koridor)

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

**Tablo A.2 - Kat 1 Kenar Bağlantıları ve Maliyetleri (10 Koridor)**

| Kaynak Düğüm | Hedef Düğüm | Toplam Maliyet | Mesafe + Ek | Geçiş Tipi |
| :--- | :--- | :-: | :-: | :--- |
| `ACIL_ASANSOR_K1` | `YBU_KORIDORU_K1` | 29 | 28 + 1 | `acil_koridor` |
| `GENEL_ASANSOR_K1` | `YBU_KORIDORU_K1` | 22 | 18 + 4 | `koridor` |
| `YBU_KORIDORU_K1` | `KARDIYOLOJI_YBU` | 23 | 22 + 1 | `steril_koridor` |
| `YBU_KORIDORU_K1` | `GENEL_YBU` | 23 | 22 + 1 | `steril_koridor` |
| `YBU_KORIDORU_K1` | `GECIS_KOPRUSU_K1` | 36 | 35 + 1 | `gecis_koprusu` |
| `GECIS_KOPRUSU_K1` | `B_ASANSOR_K1` | 19 | 18 + 1 | `gecis_koprusu` |
| `GECIS_KOPRUSU_K1` | `STERIL_KORIDOR_K1` | 34 | 32 + 2 | `steril_koridor` |
| `B_ASANSOR_K1` | `STERIL_KORIDOR_K1` | 15 | 14 + 1 | `steril_koridor` |
| `STERIL_KORIDOR_K1` | `AMELIYATHANE_1` | 16 | 15 + 1 | `steril_koridor` |
| `STERIL_KORIDOR_K1` | `AMELIYATHANE_2` | 16 | 15 + 1 | `steril_koridor` |

#### Kat 2 — 2. Kat (Klinik Servisler ve Eczane Robot Üssü | 7 Düğüm, 6 Koridor)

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

**Tablo A.3 - Kat 2 Kenar Bağlantıları ve Maliyetleri (6 Koridor)**

| Kaynak Düğüm | Hedef Düğüm | Toplam Maliyet | Mesafe + Ek | Geçiş Tipi |
| :--- | :--- | :-: | :-: | :--- |
| `ACIL_ASANSOR_K2` | `SERVIS_KORIDORU_K2` | 39 | 38 + 1 | `acil_koridor` |
| `GENEL_ASANSOR_K2` | `SERVIS_KORIDORU_K2` | 12 | 8 + 4 | `koridor` |
| `SERVIS_KORIDORU_K2` | `NOROLOJI_INME` | 33 | 32 + 1 | `acil_koridor` |
| `SERVIS_KORIDORU_K2` | `DAHILIYE_SERVISI` | 24 | 22 + 2 | `koridor` |
| `SERVIS_KORIDORU_K2` | `B_ASANSOR_K2` | 45 | 43 + 2 | `koridor` |
| `B_ASANSOR_K2` | `ECZANE_ROBOT_USSU` | 15 | 14 + 1 | `koridor` |

**Tablo A.4 - Dikey Geçişler (3 Asansör Şaftı + 2 Personel Merdiveni | 8 Bağlantı)**

| Geçiş Türü | Bağlanan Düğümler | Maliyet | Sedye Uygun | Açıklama |
| :--- | :--- | :-: | :-: | :--- |
| Acil Sedye Asansörü | `ACIL_ASANSOR_K0 <-> K1 <-> K2` | 10 / kat | Evet | Kırmızı Kod öncelikli hızlı sedye asansörü |
| B Blok Cerrahi/Servis Asansörü | `B_ASANSOR_K0 <-> K1 <-> K2` | 14 / kat | Evet | Ameliyathane, laboratuvar ve eczane hattı |
| Genel Hasta/Ziyaretçi Asansörü | `GENEL_ASANSOR_K0 <-> K1 <-> K2` | 26 / kat | Evet | Ziyaretçi yoğunluğundan dolayı yavaş |
| Personel Acil Merdiveni 1 | `ACIL_TRANSFER_KORIDORU <-> YBU_KORIDORU_K1` | 35 | Hayır | Yalnızca yaya personel (`sadece_sedye_uygun=False`) |
| Personel Acil Merdiveni 2 | `ZEMIN_ANA_HOL <-> YBU_KORIDORU_K1` | 30 | Hayır | Yalnızca yaya personel (`sadece_sedye_uygun=False`) |

### A.2. Düğüm ve Koordinat Tabloları (30 Düğüm)

**Tablo A.5 - Kat 0 (Zemin Kat) Düğümleri (13 Düğüm)**

| Düğüm ID | Birim Adı | `(x, y)` | Blok / Bölge |
| :--- | :--- | :-: | :--- |
| `ACIL_GIRIS` | Ambulans ve Acil Giriş Kapısı | `(20, 0)` | A Blok / `kirmizi` |
| `TRIYAJ_MASASI` | Triyaj ve İlk Değerlendirme Masası | `(20, 12)` | A Blok / `sari` |
| `ACIL_TRANSFER_KORIDORU` | Acil Servis Sedye Transfer Koridoru | `(20, 26)` | A Blok / `gecis` |
| `KIRMIZI_ALAN` | Acil Resüsitasyon (Kırmızı Alan) | `(5, 22)` | A Blok / `kirmizi` |
| `SARI_ALAN` | Acil Gözlem ve Müdahale (Sarı Alan) | `(30, 20)` | A Blok / `sari` |
| `YESIL_ALAN` | Hızlı Bakı ve Poliklinik (Yeşil Alan) | `(5, 8)` | A Blok / `yesil` |
| `RADYOLOJI` | Acil Görüntüleme (BT / MR / Röntgen) | `(5, 38)` | A Blok / `tani` |
| `ZEMIN_ANA_HOL` | Zemin Kat Merkezi Dağıtım Holü | `(45, 26)` | A Blok / `gecis` |
| `B_SERVIS_KORIDORU_K0` | B Blok Zemin Kat Servis Koridoru | `(60, 12)` | B Blok / `gecis` |
| `LABORATUVAR` | Acil Laboratuvar ve Kan Bankası | `(60, 4)` | B Blok / `tani` |
| `ACIL_ASANSOR_K0` | Kırmızı Kod Sedye Asansörü (Kat 0) | `(15, 42)` | A Blok / `kirmizi` |
| `GENEL_ASANSOR_K0` | Genel Hasta/Ziyaretçi Asansörü (Kat 0) | `(45, 42)` | A Blok / `gecis` |
| `B_ASANSOR_K0` | B Blok Cerrahi ve Servis Asansörü (Kat 0) | `(80, 26)` | B Blok / `cerrahi` |

**Tablo A.6 - Kat 1 Düğümleri (10 Düğüm)**

| Düğüm ID | Birim Adı | `(x, y)` | Blok / Bölge |
| :--- | :--- | :-: | :--- |
| `ACIL_ASANSOR_K1` | Kırmızı Kod Sedye Asansörü (Kat 1) | `(15, 42)` | A Blok / `kirmizi` |
| `GENEL_ASANSOR_K1` | Genel Hasta/Ziyaretçi Asansörü (Kat 1) | `(45, 42)` | A Blok / `gecis` |
| `YBU_KORIDORU_K1` | 1. Kat Yoğun Bakım Giriş ve Transfer Holü | `(35, 34)` | A Blok / `gecis` |
| `KARDIYOLOJI_YBU` | Koroner / Kardiyoloji Yoğun Bakım | `(25, 22)` | A Blok / `kritik` |
| `GENEL_YBU` | Genel Erişkin Yoğun Bakım | `(45, 22)` | A Blok / `kritik` |
| `GECIS_KOPRUSU_K1` | A-B Blok Kapalı Geçiş Köprüsü (Kat 1) | `(62, 26)` | Köprü / `gecis` |
| `B_ASANSOR_K1` | B Blok Cerrahi ve Servis Asansörü (Kat 1) | `(80, 26)` | B Blok / `cerrahi` |
| `STERIL_KORIDOR_K1` | Steril Cerrahi Hazırlık Koridoru | `(80, 12)` | B Blok / `steril` |
| `AMELIYATHANE_1` | Acil Cerrahi Ameliyathane-1 | `(65, 12)` | B Blok / `kritik` |
| `AMELIYATHANE_2` | Planlı Operasyon Ameliyathane-2 | `(95, 12)` | B Blok / `cerrahi` |

**Tablo A.7 - Kat 2 Düğümleri (7 Düğüm)**

| Düğüm ID | Birim Adı | `(x, y)` | Blok / Bölge |
| :--- | :--- | :-: | :--- |
| `ACIL_ASANSOR_K2` | Kırmızı Kod Sedye Asansörü (Kat 2) | `(15, 42)` | A Blok / `kirmizi` |
| `GENEL_ASANSOR_K2` | Genel Hasta/Ziyaretçi Asansörü (Kat 2) | `(45, 42)` | A Blok / `gecis` |
| `SERVIS_KORIDORU_K2` | 2. Kat Klinik Servis ve Transfer Koridoru | `(45, 34)` | A Blok / `gecis` |
| `NOROLOJI_INME` | Nöroloji ve Akut İnme Ünitesi | `(25, 22)` | A Blok / `kritik` |
| `DAHILIYE_SERVISI` | Dahiliye ve Enfeksiyon Servisi | `(55, 22)` | A Blok / `servis` |
| `B_ASANSOR_K2` | B Blok Cerrahi ve Servis Asansörü (Kat 2) | `(80, 26)` | B Blok / `servis` |
| `ECZANE_ROBOT_USSU` | Merkezi Eczane ve Otonom İlaç Robotu Üssü | `(80, 12)` | B Blok / `servis` |

### A.3. Takma Ad Normalizasyonu (`id_duzenle`)

Küçük/büyük harf, Türkçe karakter ve boşluk/tire farkları `id_duzenle()` tarafından otomatik çözülür (`acil_giris` $\rightarrow$ `ACIL_GIRIS`). Tanımlı kısa ad eşlemeleri şunlardır: `POLIKLINIK` $\rightarrow$ `YESIL_ALAN`, `ACIL_GOZLEM` $\rightarrow$ `SARI_ALAN`, `YOGUN_BAKIM` / `YBU` $\rightarrow$ `GENEL_YBU`, `AMELIYATHANE` $\rightarrow$ `AMELIYATHANE_1`, `RESUSITASYON` $\rightarrow$ `KIRMIZI_ALAN`, `ECZANE` $\rightarrow$ `ECZANE_ROBOT_USSU`, `INME_UNITESI` / `NOROLOJI` $\rightarrow$ `NOROLOJI_INME`, `DAHILIYE` $\rightarrow$ `DAHILIYE_SERVISI`.

### A.4. Hazır Test Haritaları ve Programlama Arayüzü

**Tablo A.8 - `test_haritalarini_getir()` Test Haritası Paketi**

| Anahtar | Kurucu Fonksiyon | Açıklama |
| :--- | :--- | :--- |
| `varsayilan` | `varsayilan_graf_olustur()` | Normal işleyiş (30 düğüm, 39 bağlantı; `bagli_mi = True`). |
| `alternatif_guzergah` | `alternatif_guzergah_grafi_olustur()` | `ACIL_ASANSOR` servis dışı (37 bağlantı) ve `ZEMIN_ANA_HOL -> GENEL_ASANSOR_K0` yoğun (+40). |
| `baglantisiz_karantina` | `baglantisiz_karantina_grafi_olustur()` | A–B Blok arası 6 geçit kapalı (33 bağlantı); 9 B Blok düğümü izole. |

```python
from modules.modul1_ajan import test_haritalarini_getir

for ad, paket in test_haritalarini_getir().items():
    graf = paket["graf"]
    for baslangic, hedef in paket["ornek_rotalar"]:
        var_mi = graf.ulasilabilir_mi(baslangic, hedef)
        print(ad, baslangic, "->", hedef, "ulaşılabilir:", var_mi)
```
