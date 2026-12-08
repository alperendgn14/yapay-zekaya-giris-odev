# Akıllı Hastane ve Otonom Acil Müdahale Sistemi — Bütünleşik Teknik Rapor

**Ders:** ISE 315 - Yapay Zekaya Giriş  
**Konu:** Akıllı Hastane ve Otonom Acil Müdahale Sistemi  
**GitHub Deposu:** [https://github.com/alperendgn14/yapay-zekaya-giris-odev](https://github.com/alperendgn14/yapay-zekaya-giris-odev)  
**Proje Kök Belgesi:** `README.md`  

## Özet

Bu teknik rapor; acil servislerde klinik ön tanı, belirsiz vital bulguların bulanık puanlanması, kısıtlı hastane kaynaklarının rekabetçi paylaştırılması ve çok katlı yerleşke içi otonom sevk problemlerini tek platformda çözen **Akıllı Hastane ve Otonom Acil Müdahale Sistemi**nin mimarisini ve deneysel doğrulamasını sunmaktadır. Sistem harici yapay zeka veya görselleştirme kütüphanesi kullanılmadan saf Python ile sıfırdan geliştirilmiştir. Mimari; 2 bloklu, 3 katlı, 30 düğümlü ve 39 bağlantılı hastane grafı ile PEAS ajan modelini (Modül 1), sıfırdan veri yapılarıyla beş rota arama algoritmasını — BFS, DFS, UCS, Greedy ve $A^*$ (Modül 2), sıfır toplamlı Minimax ve $\alpha-\beta$ budama tabanlı kaynak tahsisini (Modül 3), 22 IF-THEN kurallı ileri zincirleme/Modus Ponens çıkarım motorunu (Modül 4), 11 kurallı Mamdani bulanık mantık triyaj denetleyicisini (Modül 5) ve Tkinter karar destek arayüzünü merkezi bir orkestratör (`SistemOrtak`) altında birleştirir. Canlı doğrulamalarda $A^*$ algoritması UCS ile aynı optimal transfer maliyetini (`111.0`) %30–%53 daha az düğüm genişleterek bulmuş, Alfa-Beta budama ise karar kalitesini bozmadan ortalama %63.58 (en yüksek %64.29) düğüm tasarrufu sağlamıştır.

## Ekip Görev Dağılımı ve Dosya Sorumluluk Tablosu

| No | İsim Soyisim | Öğrenci No | Görev / Rol | Sorumlu Olduğu Dosya(lar) | Çalışma Dalı | Sorumluluk Kapsamı |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Muhammet Alperen Doğan** | `B241200010` | Proje Koordinatörü ve Sistem Mimarı | `models.py`, `ortak.py`, `main.py`, `test_senaryolari.py` | `main` | Ortak veri sınıfları, modüller arası veri akışı, PR denetimi |
| **2** | **Metehan Şahin** | `B251200353` | Ajan ve Durum Uzayı Modelleme (PEAS) | `modules/modul1_ajan.py` | `feat/modul1-ajan-graf` | PEAS analizi, ortam özellikleri ve hastane grafı $G=(V,E)$ |
| **3** | **Hüseyin Sahillioğulları** | `B241200063` | Bilgisiz Arama Algoritmaları | `modules/modul2_bilgisiz.py` | `feat/modul2-bilgisiz` | `OPEN`/`CLOSED` listeleriyle BFS, DFS ve UCS |
| **4** | **Ahmed Al-shakaa** | `B221200566` | Bilgili Arama Algoritmaları | `modules/modul2_bilgili.py` | `feat/modul2-bilgili` | Manhattan & SLD sezgisel fonksiyonları $h(n)$, Greedy ve $A^*$ |
| **5** | **Eren Utku Çakar** | `B241200056` | Rekabetçi Arama ve Minimax | `modules/modul3_minimax.py` | `feat/modul3-minimax` | Sıfır toplamlı kaynak paylaşım oyun ağacı ve Minimax |
| **6** | **Yavuz Selim Erim** | `B241200024` | Alfa-Beta Budama ve Performans | `modules/modul3_alfabeta.py` | `feat/modul3-alfabeta` | Statik değerlendirme, $\alpha-\beta$ budama ve tasarruf analizi |
| **7** | **Said Abou Allail** | `B221200571` | Mantıksal Bilgi Tabanı | `modules/modul4_kurallar.py` | `feat/modul4-bilgi-tabani` | Tıbbi olgular, 22 IF-THEN kuralı ve çakışma öncelikleri |
| **8** | **Agah Faruk Küçük** | `B241200004` | Çıkarım Motoru ve Açıklama | `modules/modul4_cikarim.py` | `feat/modul4-cikarim` | İleri zincirleme motoru ve neden-sonuç açıklama izleri |
| **9** | **Yusuf İslam Kaya** | `B241200030` | Bulanık Mantık Modelleme | `modules/modul5_fuzzy.py` | `feat/modul5-fuzzy` | Üçgen/yamuk üyelik, Mamdani çıkarımı ve Centroid |
| **10** | **Zehra Ebrar Erbağ** | `B241200043` | Grafik Arayüz, Entegrasyon ve Test | `gui/app.py` | `feat/gui-entegrasyon` | Canlı demo arayüzü, karşılaştırma tabloları ve test |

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
* **Ek A. Hastane Yerleşkesi Kat Planları, Dikey Geçişler ve Graf Entegrasyon Arayüzü**

---

## Giriş

Acil servis operasyonları; klinik bulgulara dayalı hızlı ön tanı koyma, keskin eşiklerle ayrılamayan vital değerleri önceliklendirme, sınırlı yoğun bakım yatağı/ameliyathane kapasitesini acil ve planlı vakalar arasında dengeli paylaştırma ve hastayı çok katlı bina içinde en düşük maliyetle ilgili birime ulaştırma süreçlerinden oluşur. Bu proje, söz konusu zinciri tek bir yöntemle çözmek yerine her alt problemi doğasına en uygun yapay zeka tekniğiyle modelleyen **hibrit ve çoklu ajanlı bir karar destek sistemi** sunmaktadır: sembolik mantık (Modül 4) gerekçeli ön tanı üretir, bulanık mantık (Modül 5) sürekli bulgulardan `0–100` aciliyet skoru hesaplar, rekabetçi arama (Modül 3) kaynak çatışmasını Minimax ve $\alpha-\beta$ budama ile çözer, graf arama (Modül 1–2) 3 katlı yerleşkede beş algoritmayı kıyaslar ve çekirdek orkestratör ile arayüz tüm katmanları gerçek zamanlı olarak birleştirir.

---

## 1. Sistem Mimarisi, Ortak Veri Modelleri ve Merkezi Orkestrasyon

> **Sorumlu Üye:** Muhammet Alperen Doğan (1. Üye, `B241200010`) | **Kaynak Dosyalar:** `main.py`, `models.py`, `ortak.py`, `test_senaryolari.py`

### 1.1. Katmanlı Çekirdek Mimari

On kişilik ekip çalışmasında birleştirme çakışmalarını ve döngüsel bağımlılıkları önlemek amacıyla sistemin omurgası üç ayrı çekirdek katmana bölünmüştür: bağımlılıksız veri sözleşmesi (`models.py`, 84 satır), dört aşamalı merkezi orkestratör (`ortak.py`, 49 satır) ve bileşim kökü giriş noktası (`main.py`, 17 satır).

```text
+=======================================================================+
|  GİRİŞ KATMANI: main.py (Composition Root) -> gui/app.py | CLI Test  |
+===================================+===================================+
                                    v
+=======================================================================+
|  ORKESTRATÖR: ortak.py — SistemOrtak.vaka_analiz_et(hasta)            |
|  Adım 1: Modül 4 (cikarim_yap)         -> hedef_birim, on_tanilar     |
|  Adım 2: Modül 5 (bulanik_triyaj)      -> aciliyet_puani (0-100)      |
|  Adım 3: Modül 3 (kaynak_tahsis_et)    -> atanan_birim, budama_orani  |
|  Adım 4: Modül 2 (5 Arama Algoritması) -> list[AramaSonucu]           |
+===================================+===================================+
                                    v
+=======================================================================+
|  VERİ SÖZLEŞMESİ: models.py (Sıfır Dış Bağımlılık, 7 Temel Sınıf)     |
|  Hasta | HastaneDurumu | CikarimSonucu | BulanikSonuc | KaynakKarari  |
|  Dugum | AramaSonucu                                                  |
+=======================================================================+
```

### 1.2. Ortak Veri Modelleri (`models.py`)

`models.py` hiçbir proje dosyasını içe aktarmaz; tüm modüllerin veri alışverişini standartlaştıran yedi veri aktarım sınıfını (*DTO*) tanımlar.

**Tablo 1.1 - `models.py` Sınıf Envanteri ve Modüller Arası Rolü**

| Sınıf | Temel Nitelikler | Üretici / Tüketici | Özel Mekanizma |
| :--- | :--- | :--- | :--- |
| `Hasta` | `hasta_id`, `ad_soyad`, `yas`, `ates`, `nabiz`, `buyuk_tansiyon`, `kucuk_tansiyon`, `agri_seviyesi`, `gogus_agrisi`, `tahlil_sonuclari`, `bulundugu_konum` | `test_senaryolari.py`, `gui/app.py` $\rightarrow$ Modül 4, Modül 5, `ortak.py` | `tahlil_sonuclari` sözlüğü (`troponin`, `ckmb`, `wbc`) Modül 4 ve Modül 5'e girdi sağlar. |
| `HastaneDurumu` | `bos_ybu_yatagi`, `bos_ameliyathane`, `musait_cerrahi_ekip`, `planli_ameliyat_sayisi` | `test_senaryolari.py`, `gui/app.py` $\rightarrow$ Modül 3, `ortak.py` | `kopyala()` metodu $O(1)$ sürede izole kopya üretir. |
| `CikarimSonucu` | `on_tanilar`, `hedef_birim`, `aciklama_izleri` | Modül 4 $\rightarrow$ `ortak.py`, Modül 3, GUI | Tekrarsız ön tanılar ve adım adım Modus Ponens izleri. |
| `BulanikSonuc` | `aciliyet_puani`, `risk_seviyesi`, `uyelik_degerleri` | Modül 5 $\rightarrow$ `ortak.py`, Modül 3, GUI | `0–100` skor, risk etiketi ve üyelik aktivasyonları. |
| `KaynakKarari` | `tahsis_edildi_mi`, `atanan_birim`, `fayda_puani`, `minimax_dugum_sayisi`, `alfabeta_dugum_sayisi`, `budama_orani` | Modül 3 $\rightarrow$ `ortak.py`, Modül 2, GUI | Kurucuda `_hesapla_budama_orani()` otomatik çalışır. |
| `Dugum` | `dugum_id`, `ad`, `x`, `y`, `kat` | Modül 1 $\rightarrow$ Modül 2, GUI | `(x, y, kat)` üçlüsü $h(n)$ ve 3 katlı harita çiziminde kullanılır. |
| `AramaSonucu` | `algoritma_adi`, `rota`, `toplam_maliyet`, `genisletilen_dugum_sayisi`, `islem_suresi_ms` | Modül 2 $\rightarrow$ `ortak.py`, GUI | 5 algoritmanın ortak kıyaslama şeması. |

`KaynakKarari` sınıfı, Alfa-Beta budama tasarruf yüzdesini kurucu içinde sıfıra bölme korumasıyla otomatik hesaplar:

$$
\text{Budama Oranı (\%)} =
\begin{cases}
0.0, & N_{\text{MM}} = 0 \\
\operatorname{round}\!\left(\dfrac{N_{\text{MM}} - N_{\text{AB}}}{N_{\text{MM}}} \times 100,\; 2\right), & N_{\text{MM}} > 0
\end{cases}
$$

* **Değişkenler:** $N_{\text{MM}}$ (`minimax_dugum_sayisi`), standart Minimax'ın ziyaret ettiği toplam düğüm sayısını; $N_{\text{AB}}$ (`alfabeta_dugum_sayisi`), Alfa-Beta budamanın ziyaret ettiği düğüm sayısını; $(N_{\text{MM}} - N_{\text{AB}})$ ise budanarak tasarruf edilen düğüm adedini temsil eder.

Aşağıdaki `HastaneDurumu.kopyala()` metodu, Minimax dallanmasında ve GUI tekil simülasyonlarında gerçek hastane kaynak sayaçlarının istemsiz bozulmasını önleyen savunmacı kopyalama işlemini gerçekleştirir:

```python
# Amaç: Oyun ağacı dallanmasında veya GUI analizinde mevcut kapasiteyi bozmadan kopya üretmek
def kopyala(self):
    return HastaneDurumu(
        self.bos_ybu_yatagi,        # Mevcut boş yoğun bakım yatağı sayısı (int)
        self.bos_ameliyathane,      # Mevcut boş ameliyathane salonu sayısı (int)
        self.musait_cerrahi_ekip,   # Operasyona hazır cerrahi ekip sayısı (int)
        self.planli_ameliyat_sayisi # Sırada bekleyen planlı ameliyat sayısı (int)
    )
```

### 1.3. Merkezi Orkestratör (`ortak.py`) ve Giriş Noktası (`main.py`)

`SistemOrtak` (**Facade / Orchestrator**), dışarıdan bağımlılık enjeksiyonuyla aldığı `self.graf` (`HastaneGrafi`) ve `self.durum` (`HastaneDurumu`) üzerinde beş yapay zeka modülünü dört aşamalı deterministik boru hattında koşturur. Aşağıdaki kod bloğu tüm modüller arasındaki veri akışını ve karar birleştirmesini göstermektedir:

```python
# Amaç: Tek bir hasta nesnesini 5 yapay zeka modülünden geçirip GUI/CLI için birleşik paket döndürmek
def vaka_analiz_et(self, hasta: Hasta):
    cikarim_sonucu = cikarim_yap(hasta)                  # Adım 1 (Modül 4): Ön tanılar ve hedef_birim
    bulanik_sonuc = bulanik_triyaj_hesapla(hasta)        # Adım 2 (Modül 5): 0-100 aciliyet_puani ve risk

    kaynak_karari = kaynak_tahsis_et(                    # Adım 3 (Modül 3): Sembolik + bulanık çıktı birleşimi
        hastane_durumu=self.durum,                       # Anlık hastane kapasitesi (onayda yerinde güncellenir)
        aciliyet_puani=bulanik_sonuc.aciliyet_puani,     # Mamdani/Centroid skoru
        hedef_birim=cikarim_sonucu.hedef_birim           # Çıkarım motorunun önerdiği klinik birim
    )

    baslangic = hasta.bulundugu_konum                    # Hastanın başlangıç düğümü (örn. "ACIL_GIRIS")
    hedef = kaynak_karari.atanan_birim                   # Dolu birime rota çizmemek için Modül 3'ün nihai kararı
    arama_sonuclari = [                                  # Adım 4 (Modül 2): Aynı hedef için 5 algoritma kıyaslaması
        bfs_ara(self.graf, baslangic, hedef),
        dfs_ara(self.graf, baslangic, hedef),
        ucs_ara(self.graf, baslangic, hedef),
        greedy_ara(self.graf, baslangic, hedef),
        a_star_ara(self.graf, baslangic, hedef),
    ]
    return {"hasta": hasta, "cikarim": cikarim_sonucu, "bulanik": bulanik_sonuc,
            "kaynak": kaynak_karari, "arama_sonuclari": arama_sonuclari}
```

* **Uç Durum Koruması:** Kapasite tamamen tükendiğinde `hedef = None` olur; `HastaneGrafi.id_duzenle(None)` boş dize (`""`) döndürdüğünden beş arama fonksiyonu hata vermeden boş rota (`rota=[]`, `toplam_maliyet=inf`) üretir. `kaynak_tahsis_et()` onaylanan vakalarda `self.durum` sayaçlarını yerinde eksiltir; bu durum CLI (`python test_senaryolari.py`) ardışık simülasyonunda gerçekçi tükenme sağlarken, GUI her analizden önce `kopyala()` alarak tekil değerlendirmeyi izole eder.
* **Başlatma Akışı (`main.py`):** Alt modülleri doğrudan içe aktarmayan bileşim köküdür. `if __name__ == "__main__":` koruması altında sırasıyla (1) `varsayilan_graf_olustur()`, (2) `ornek_hastane_durumu_getir()`, (3) `test_vakalarini_getir()`, (4) `SistemOrtak(graf, hastane_durumu)` ve (5) `arayuzu_baslat(koordinator, test_vakalari)` adımlarını çalıştırır.

---

## 2. Ajan Mimarisi (PEAS), Ortam Analizi ve Durum Uzayı Grafı (Modül 1)

> **Sorumlu Üye:** Metehan Şahin (2. Üye, `B251200353`) | **Kaynak Dosya:** `modules/modul1_ajan.py` | **Kat Planları:** Ek A

### 2.1. Çoklu Alt Ajan Mimarisi ve PEAS Analizi

Her aşamanın sensörleri, eylemleri ve performans ölçütleri farklı olduğundan sistem üç alt ajana bölünmüştür. Aşağıdaki tabloda geçen canlı hasta monitörü, LiDAR/RFID ve fiziksel robot hareketleri kavramsal tasarım karşılıkları olup, çalışan Python prototipinde `Hasta`, `HastaneDurumu` ve `HastaneGrafi` verileriyle simüle edilmektedir.

**Tablo 2.1 - Bütünleşik Sistem ve Üç Alt Ajanın PEAS Analizi**

| Ajan ve Tipi | P — Performans Ölçütü | E — Ortam | A — Eyleyiciler | S — Sensörler |
| :--- | :--- | :--- | :--- | :--- |
| **Genel Sistem** *(Çoklu Ajan)* | Kritik vakayı doğru birime en kısa sürede ulaştırma, kaynak faydası, açıklanabilirlik. | 3 katlı/2 bloklu yerleşke, vital/tahlil verisi, kapasite ve koridor trafiği. | Ön tanı/triyaj, kaynak tahsisi, planlı erteleme, rota üretimi. | `Hasta`, `HastaneDurumu`, `HastaneGrafi` *(kavramsal: monitör, RFID/LiDAR)*. |
| **1. Triyaj & Klinik Karar** *(Model + Fayda Hibrit, M4–5)* | Kritik vakayı kaçırmama, tutarlı ön tanı, gerçek riske uyan `0–100` skor, gerekçe izi. | Triyaj masası; vital/tahlil verileri, kesin kurallar ve bulanık aralıklar. | Ön tanı listesi, risk etiketi, hedef birim seçimi, açıklama izi. | `Hasta` vital ve tahlil alanları *(kavramsal: EKG, ateş/tansiyon, lab)*. |
| **2. Kaynak Koordinasyon** *(Fayda + Rekabetçi, M3)* | Yüksek klinik fayda skoru, acil–planlı dengesi, yüksek $\alpha-\beta$ budama (%). | Boş YBÜ, ameliyathane, ekip, planlı yük ve `MAX`/`MIN` rekabeti. | Tahsis onayı/reddi, yedek havuza yönlendirme, planlı erteleme. | `HastaneDurumu`, `aciliyet_puani`, `hedef_birim`. |
| **3. Transfer Robotu** *(Hedef + Maliyet Duyarlı, M1–2)* | Hedefe ulaşma, en düşük $g(n)$ maliyeti, sıfır sedye/steril ihlali, az düğüm genişletme. | 30 düğümlü, 39 bağlantılı graf $G=(V,E)$, 3 asansör, 2 personel merdiveni. | Sedye/steril filtreli geçerli komşu geçişleri (`komsulari_getir`). | Başlangıç/hedef ID, `(x, y, kat)`, kenar maliyetleri ve kısıtlar. |

### 2.2. Ortam Karakterizasyonu (`ortam_karakterizasyonunu_getir`)

1. **Kısmi Gözlemlenebilir** *(Rota alt problemi: Tam Gözlemlenebilir)*: İç patolojiler ve anlık koridor trafiği tam görülmez; ancak sabit haritada tüm düğüm ve maliyetler bilinir.
2. **Stokastik** *(Rota alt problemi: Deterministik)*: Hasta durumu ve asansör arızaları belirsizdir; sabit maliyetli graf araması deterministiktir.
3. **Ardışık (*Sequential*)**: Bir yatak tahsisi sonraki vakaların kapasitesini, seçilen birim ise rota süresini etkiler.
4. **Dinamik** *(Rota alt problemi: Statik)*: Gerçek hastane sürekli değişir; yazılımda arama anında graf sabittir, dinamiklik `koridor_yogunlugu_guncelle()`, `asansor_gecikmesi_uygula()` ve `asansor_arizasi_uygula()` ile simüle edilir.
5. **Çoklu Ajan (İşbirlikçi + Rekabetçi)** *(Rota alt problemi: Tek Ajanlı)*: Triyaj ve Robot işbirlikçi, Modül 3'te Acil ve Planlı yönetim rekabetçidir.
6. **Hibrit Durum Uzayı (Ayrık + Sürekli)** ve **Kısmen Bilinen Ortam** *(Rota alt problemi: Bilinen)*.

### 2.3. Durum Uzayı Grafı $G = (V, E)$ ve Maliyet Koruması

Yerleşke 2 blok (A Blok: Acil, Tanı, YBÜ, Klinik Servisler; B Blok: Laboratuvar, Cerrahi, Eczane) ve 3 katta toplam **30 düğüm** (12 yaprak klinik birim + 18 koridor/hol/köprü/asansör) ile **39 çift yönlü bağlantı** (37 sedye uygun, 2 personel acil merdiveni) içerir. İki blok 3 katta toplam 6 geçitle bağlanır.

Kenar maliyeti ve $A^*$ kabul edilebilirlik alt sınırı şu şekilde tanımlanır:

$$
c(u, v) = d_{\text{fiziksel}}(u, v) + e(u, v), \qquad c(u, v) \ge |x_u - x_v| + |y_u - y_v| + 10 \cdot |\text{kat}_u - \text{kat}_v|
$$

* **Değişkenler:** $c(u, v)$, $u$ ve $v$ düğümleri arası toplam geçiş maliyetini; $d_{\text{fiziksel}}(u, v)$, iki nokta arası fiziksel mesafeyi; $e(u, v)$, kalabalık yoğunluğu, steril kapı veya asansör bekleme ek maliyetini; $(x_u, y_u, \text{kat}_u)$ ve $(x_v, y_v, \text{kat}_v)$ düğüm koordinatlarını; $10$ katsayısı ise en hızlı asansör (`ACIL_ASANSOR`) için kat başı taban maliyeti ifade eder.

**5 Bileşenli Durum Uzayı Formülasyonu:** *Başlangıç Durumu* hastanın giriş noktası (`ACIL_GIRIS` vb.); *Eylemler* `komsulari_getir(dugum_id, sadece_sedye_uygun=True, steril_izin=True)` ile filtrelenen geçerli geçişler; *Geçiş Modeli* çift yönlü komşu düğüm aktarımı; *Hedef Testi* düğümün `KaynakKarari.atanan_birim` ile eşleşmesi; *Yol Maliyeti* $g(n) = \sum c(u, v)$ toplamıdır. `HastaneGrafi` sınıfı `kenar_ekle()`, `dugum_ekle()` ve `sezgisel_uygunluk_kontrolu(kat_carpani=10)` metotlarıyla alt sınır kuralını hem güncel hem varsayılan maliyette denetler ve `varsayilan`, `alternatif_guzergah` (37 kenar, `ACIL_ASANSOR` kapalı) ile `baglantisiz_karantina` (33 kenar, B Blok izole) test haritalarını sunar.

---

## 3. Bilgisiz Arama Algoritmaları: BFS, DFS ve UCS (Modül 2A)

> **Sorumlu Üye:** Hüseyin Sahillioğulları (3. Üye, `B241200063`) | **Kaynak Dosya:** `modules/modul2_bilgisiz.py`

### 3.1. Sıfırdan Veri Yapıları ve `OPEN` / `CLOSED` Mekanizması

Harici kuyruk veya yığın kütüphaneleri (`deque`, `heapq`) kullanılmadan üç `OPEN` veri yapısı sıfırdan geliştirilmiştir:
* **`Kuyruk` (FIFO — BFS):** Başlangıç okuma göstergesi (`_bas`) kullanarak `pop(0)` kaynaklı $O(n)$ kaydırmayı önler ve amortize $O(1)$ sürede çalışır.
* **`Yigin` (LIFO — DFS):** İteratif derinlik araması için $O(1)$ ekleme/çıkarma sunar; komşular `reversed()` ile eklenerek soldan sağa standart ziyaret sırası korunur.
* **`OncelikKuyrugu` (İkili Min-Heap — UCS, Greedy ve $A^*$):** `_yukari_tasi()` ve `_asagi_tasi()` metotlarıyla $O(\log V)$ sürede en küçük maliyetli `(g_maliyet, sira_no, dugum_id)` kaydını verir (`sira_no` eşit maliyetlerde determinizm sağlar).

Tüm algoritmalar `closed_kumesi` ($O(1)$ döngü koruması) ve `closed_listesi` (genişletme sırası) tutar; `genisletilen_dugum_sayisi = len(closed_listesi)` olarak ölçülür. UCS'de hedef testi düğüm `OPEN`'dan **çıkarıldığı anda** yapılır; tüm kenarlar pozitif ($c(u, v) > 0$) olduğundan en düşük maliyetli yol garanti edilir.

**Tablo 3.1 - Bilgisiz Arama Algoritmalarının Teorik Karşılaştırması**

| Özellik | BFS (`bfs_ara`) | DFS (`dfs_ara`) | UCS (`ucs_ara`) |
| :--- | :-: | :-: | :-: |
| **`OPEN` Yapısı / Ölçüt** | `Kuyruk` / En az adım | `Yigin` / En derin dal | `OncelikKuyrugu` / En küçük $g(n)$ |
| **Tamlık / Optimalite** | Evet / Yalnızca birim maliyet | Evet (`CLOSED`) / Hayır | Evet / **Evet** ($c(u,v) > 0$) |
| **Zaman / Bellek** | $O(V + E)$ / $O(V)$ | $O(V + E)$ / $O(V + E)$ | $O((V + E)\log V)$ / $O(V + E)$ |

### 3.2. Deneysel Test Sonuçları

Algoritmalar 3 test haritasında (`sadece_sedye_uygun=True`, `steril_izin=True`) ve varsayılan graftaki tüm $30 \times 30 = 900$ düğüm çiftinde doğrulanmıştır.

**Tablo 3.2 - Üç Test Haritasında BFS, DFS ve UCS Karşılaştırması**

| Test Haritası | Rota (`Başlangıç -> Hedef`) | Algoritma | Maliyet $g(n)$ | Adım | Genişletilen | Süre (ms) |
| :--- | :--- | :-: | :-: | :-: | :-: | :-: |
| **Varsayılan** | `acil_giris -> KARDIYOLOJI_YBU` | BFS / DFS / **UCS** | 167 / 363 / **111** | **5** / 16 / 6 | 24 / 23 / 20 | 0.135 / 0.182 / 0.094 |
| **Varsayılan** | `acil_giris -> AMELIYATHANE_1` | BFS / DFS / **UCS** | 153 / 354 / **134** | **5** / 16 / 6 | 27 / 26 / 28 | 0.138 / 0.179 / 0.108 |
| **Varsayılan** | `acil_giris -> DAHILIYE_SERVISI` | BFS / DFS / **UCS** | 184 / **132** / **132** | **6** / 7 / 7 | 30 / 29 / 26 | 0.127 / 0.128 / 0.097 |
| **Alternatif** | `acil_giris -> KARDIYOLOJI_YBU` | BFS / DFS / **UCS** | 207 / 331 / **181** | **5** / 12 / 7 | 23 / 24 / 25 | 0.102 / 0.140 / 0.092 |
| **Alternatif** | `acil_giris -> NOROLOJI_INME` | BFS / DFS / **UCS** | 233 / 227 / **195** | **6** / 8 / 7 | 29 / 14 / 29 | 0.124 / 0.090 / 0.101 |
| **Karantina** | `acil_giris -> KARDIYOLOJI_YBU` | BFS / DFS / **UCS** | 167 / 191 / **111** | **5** / 10 / 6 | 17 / 16 / 16 | 0.152 / 0.173 / 0.100 |
| **Karantina** | `acil_giris -> AMELIYATHANE_1` | BFS / DFS / UCS | `inf` / `inf` / `inf` | 0 | 21 / 21 / 21 | 0.083 / 0.077 / 0.082 |

* **Temel Bulgu:** `ACIL_GIRIS -> KARDIYOLOJI_YBU` rotasında BFS 5 adımlı ancak kalabalık `GENEL_ASANSOR` hattıyla `167` maliyet üretirken, UCS 6 adımlı `ACIL_ASANSOR` hattıyla maliyeti `111`'e indirmiştir (%33.5 tasarruf). Personel merdivenleri açıldığında (`sadece_sedye_uygun=False`) UCS maliyeti `85`'e inmiş; karantina ve `steril_izin=False` durumlarında izole hedefler çökmeden `inf` olarak raporlanmıştır.

---

## 4. Bilgili (Sezgisel) Arama Algoritmaları: Greedy ve $A^*$ (Modül 2B)

> **Sorumlu Üye:** Ahmed Al-shakaa (4. Üye, `B221200566`) | **Kaynak Dosya:** `modules/modul2_bilgili.py`

### 4.1. Sezgisel Fonksiyonlar $h(n)$ ve Kabul Edilebilirlik

Modül 2B, `OncelikKuyrugu` veri yapısını paylaşarak **Greedy Best-First Search** ($f(n) = h(n)$) ve **$A^*$** ($f(n) = g(n) + h(n)$) algoritmalarını iki sezgisel metrikle işletir:

$$
h_M(n) = |x_n - x_h| + |y_n - y_h| + |\text{kat}_n - \text{kat}_h| \cdot 10, \qquad
h_{\text{SLD}}(n) = \sqrt{(x_n - x_h)^2 + (y_n - y_h)^2} + |\text{kat}_n - \text{kat}_h| \cdot 10
$$

* **Değişkenler:** $n$ mevcut düğümü, $h$ hedef düğümü; $(x_n, y_n, \text{kat}_n)$ ve $(x_h, y_h, \text{kat}_h)$ düğümlerin 2B düzlem koordinatlarını ve kat numaralarını; $10$ (`KAT_CARPANI`) en ucuz asansörün (`ACIL_ASANSOR`) kat başı maliyetini; $h_M(n)$ dik açılı Manhattan tahminini, $h_{\text{SLD}}(n)$ ise kuş uçuşu (Öklid) tahminini temsil eder.

Modül 1'deki her kenar maliyeti alt sınırdan büyük veya eşit olduğundan her iki sezgisel de **kabul edilebilir** ($h(n) \le h^*(n)$) ve **tutarlıdır**. Örnek olarak `ACIL_GIRIS -> KARDIYOLOJI_YBU` için $h_M = 37$, $h_{\text{SLD}} = 32.56$ ve gerçek en düşük maliyet $h^* = 111$'dir; `AMELIYATHANE_1` için $h_M = 67$, $h_{\text{SLD}} = 56.57$ ve $h^* = 134$'tür.

* **Algoritma Farkı:** Greedy yalnızca $h(n)$ değerine göre `(h, sira_no, dugum_id)` sıralaması yapar; hızlıdır ancak optimalite garanti etmez (zaman $O((V+E)\log V)$, bellek $O(V)$). $A^*$ ise `(f, h, sira_no, dugum_id)` önceliğiyle $f(n) = g(n) + h(n)$ değerini minimize eder, daha ucuz yol bulduğunda `g_degeri` ve `ebeveyn` kaydını günceller ve tutarlı sezgisel sayesinde optimal yolu garanti eder (zaman $O((V+E)\log V)$, bellek $O(V+E)$).

Aşağıdaki `a_star_ara()` çekirdek döngüsü, `OPEN` öncelik kuyruğundan en düşük $f(n)$ değerine sahip düğümü çekip hedef testini yapar ve komşu maliyetlerini günceller:

```python
# Amaç: A* algoritması ile f(n) = g(n) + h(n) önceliğine göre en düşük maliyetli rotayı bulmak
while not open_listesi.bos_mu():
    _, _, _, mevcut = open_listesi.cikar()       # OPEN (min-heap) içinden en küçük f(n) düğümünü al
    if mevcut in closed_kumesi:                  # Daha önce optimal maliyetle genişletilmiş kopyayı atla
        continue
    closed_kumesi.add(mevcut)                    # Düğümü CLOSED kümesine ekleyerek döngüyü önle
    closed_sirasi.append(mevcut)                 # Genişletilen düğüm sayısı ve sırasını kaydet
    if mevcut == hedef:                          # Hedef testi OPEN'dan çıkarken yapılır (optimalite şartı)
        return _sonuc_olustur(algoritma_adi, _rotayi_olustur(ebeveyn, hedef), g_degeri[hedef], ...)
    for komsu, maliyet in graf.komsulari_getir(mevcut, sadece_sedye_uygun, steril_izin):
        yeni_g = g_degeri[mevcut] + maliyet      # mevcut üzerinden komşuya birikimli g(n) maliyeti
        if komsu not in closed_kumesi and yeni_g < g_degeri.get(komsu, float("inf")):
            g_degeri[komsu] = yeni_g             # Daha ucuz yol bulunduysa g(n) ve ebeveyn kaydını güncelle
            ebeveyn[komsu] = mevcut
            h = sezgisel_hesapla(graf, komsu, hedef, sezgisel)  # Hedefe tahmini kalan maliyet h(n)
            open_listesi.ekle((yeni_g + h, h, sira_no, komsu))  # (f, h, sıra, düğüm) demetini OPEN'a ekle
```

### 4.2. Deneysel Test Sonuçları

**Tablo 4.1 - Üç Test Haritasında Greedy ve $A^*$ Sonuçları (UCS Referanslı)**

| Test Haritası | Rota | Algoritma | Maliyet $g(n)$ | Adım | Genişletilen | Süre (ms) |
| :--- | :--- | :-: | :-: | :-: | :-: | :-: |
| **Varsayılan** | `acil_giris -> KARDIYOLOJI_YBU` | UCS (referans) | 111 | 6 | 20 | — |
| | | Greedy (Manhattan / SLD) | 111 / 111 | 6 / 6 | 10 / 10 | 0.1277 / 0.1221 |
| | | **$A^*$** (Manhattan / SLD) | **111** / **111** | 6 / 6 | 14 / 14 | 0.1425 / 0.1573 |
| **Varsayılan** | `acil_giris -> AMELIYATHANE_1` | UCS (referans) | 134 | 6 | 28 | — |
| | | Greedy (Manhattan / SLD) | 153 / 153 | 5 / 5 | 8 / 9 | 0.1535 / 0.1006 |
| | | **$A^*$** (Manhattan / SLD) | **134** / **134** | 6 / 6 | 13 / 18 | 0.1860 / 0.2059 |
| **Varsayılan** | `acil_giris -> DAHILIYE_SERVISI` | UCS (referans) | 132 | 7 | 26 | — |
| | | Greedy (Manhattan / SLD) | 205 / 184 | 6 / 6 | 10 / 9 | 0.1163 / 0.0987 |
| | | **$A^*$** (Manhattan / SLD) | **132** / **132** | 7 / 7 | 16 / 17 | 0.1506 / 0.1632 |
| **Alternatif** | `acil_giris -> KARDIYOLOJI_YBU` | UCS (referans) | 181 | 7 | 25 | — |
| | | Greedy (Manhattan / SLD) | 207 / 207 | 5 / 5 | 13 / 13 | 0.1468 / 0.1203 |
| | | **$A^*$** (Manhattan / SLD) | **181** / **181** | 7 / 7 | 17 / 19 | 0.1573 / 0.1641 |
| **Alternatif** | `acil_giris -> NOROLOJI_INME` | UCS (referans) | 195 | 7 | 29 | — |
| | | Greedy (Manhattan / SLD) | 233 / 233 | 6 / 6 | 17 / 16 | 0.1514 / 0.1729 |
| | | **$A^*$** (Manhattan / SLD) | **195** / **195** | 7 / 7 | 22 / 24 | 0.2216 / 0.2082 |
| **Karantina** | `acil_giris -> KARDIYOLOJI_YBU` | UCS / Greedy / **$A^*$** (M / SLD) | 111 / 111 / **111** | 6 | 16 / 10 / 13 | — / 0.1061 / 0.1242 |
| **Karantina** | `acil_giris -> AMELIYATHANE_1` | UCS (referans) | `inf` (Yol yok) | 0 | 21 | — |
| | | Greedy (Manhattan / SLD) | `inf` / `inf` | 0 / 0 | 21 / 21 | 0.1556 / 0.1977 |
| | | **$A^*$** (Manhattan / SLD) | `inf` / `inf` | 0 / 0 | 21 / 21 | 0.1507 / 0.1540 |
| **Karantina** | `acil_giris -> ECZANE_ROBOT_USSU` | UCS (referans) | `inf` (Yol yok) | 0 | 21 | — |
| | | Greedy (Manhattan / SLD) | `inf` / `inf` | 0 / 0 | 21 / 21 | 0.1830 / 0.1490 |
| | | **$A^*$** (Manhattan / SLD) | `inf` / `inf` | 0 / 0 | 21 / 21 | 0.1557 / 0.1550 |

* **Bulgular:** $A^*$ her rotada UCS ile birebir aynı optimal maliyeti bulurken çok daha az düğüm genişletmiştir (ör. `AMELIYATHANE_1` için `28` yerine Manhattan ile `13`, SLD ile `18` düğüm). Greedy ise yol bulunan 6 rotanın 4'ünde optimalden pahalı yola girmiş (`153` vs `134`, `205` vs `132`); bu nedenle GUI haritasında varsayılan olarak $A^*$ rotası gösterilmektedir.

---

## 5. Rekabetçi Arama ve Minimax ile Kaynak Paylaşımı (Modül 3A)

> **Sorumlu Üye:** Eren Utku Çakar (5. Üye, `B241200056`) | **Kaynak Dosya:** `modules/modul3_minimax.py`

### 5.1. Sıfır Toplamlı Oyun Modeli ve Bağımsız Kaynak Havuzları

Kısıtlı hastane kapasitesinin (YBÜ yatağı, ameliyathane, cerrahi ekip) paylaştırılması, bir tarafın kazancının diğerinin kaybına eşit olduğu ($U_{\text{MAX}} + U_{\text{MIN}} = 0$) iki oyunculu sıralı bir sıfır toplamlı oyun olarak `OyunDurumu` sınıfında modellenmiştir:
* **MAX Oyuncusu (Acil Triyaj Masası):** Acil hastayı hedef birime yerleştirmeyi, ana havuz doluysa ayrı kaynak havuzuna sahip yedek birime yönlendirmeyi veya yalnızca kritik cerrahi vakada planlı operasyonu erteleyerek klinik faydayı maksimize etmeyi hedefler.
* **MIN Oyuncusu (Planlı Operasyon Yönetimi):** Boş ameliyathane ve YBÜ yataklarını planlı ameliyatlara rezerve ederek elektif operasyonların iptalini önlemeyi amaçlar.

**Bağımsız Havuzlar ve Öngörü Katmanları:** YBÜ birimleri (`KARDIYOLOJI_YBU`, `GENEL_YBU`, `NOROLOJI_INME`) ortak `bos_ybu_yatagi` havuzunu, ameliyathaneler (`AMELIYATHANE_1`, `AMELIYATHANE_2`) ortak `bos_ameliyathane` havuzunu kullanır. Ana havuz doluysa aynı sayaca değil ayrı yedek havuza geçilir (YBÜ/Ameliyathane $\rightarrow$ `KIRMIZI_ALAN` ekip havuzu; `NOROLOJI_INME` $\rightarrow$ `DAHILIYE_SERVISI`). `PLANLI_ERTELE` hamlesi yalnızca salon dolu, `musait_cerrahi_ekip > 0`, `planli_ameliyat_sayisi > 0` ve `aciliyet_puani >= 75.0` ise açılır. Kök katmanı (`adim = 0`) ilk tahsis kararını verirken, tek derinlikler (`adim = 1, 3`) `MIN`'in planlı rezervasyonlarını, çift derinlikler (`adim = 2, 4`) ise `MAX`'ın ek kritik vaka karşılama (`ek_acil_karsilanan`) veya kaçırma (`ek_acil_kacirilan`) durumlarını simüle eder.

**Tablo 5.1 - Oyun Katmanlarına Göre Üretilen Hamleler ve Kaynak Etkisi**

| Katman / Sıra | Hamle Etiketi | Koşul | `HastaneDurumu` Etkisi |
| :--- | :--- | :--- | :--- |
| `adim=0` (`MAX`) | `DOGRUDAN_TAHSIS:<B>` | Ana kaynak havuzu müsaitse | `tahsis_edildi_mi = True`; ana havuz $-1$. |
| `adim=0` (`MAX`) | `ALTERNATIF_TAHSIS:<A>` | Ana havuz dolu, yedek havuz müsaitse | `alternatif_mi = True`; yedek havuz $-1$. |
| `adim=0` (`MAX`) | `PLANLI_ERTELE:<B>` | Ameliyathane dolu, `ekip>0`, `planli>0`, `aciliyet>=75` | `ertelenen += 1`, `planli -= 1`, `ekip -= 1`. |
| `adim=0` (`MAX`) | `REDDET_BEKLET` | Her durumda pasif seçenek | `tahsis_edildi_mi = False`, `atanan = None`. |
| `adim=1,3` (`MIN`) | `PLANLI_AMELIYAT_BASLAT` / `YBU_REZERVE` / `BEKLE` | Kalan planlı yük ve boş kapasiteye göre | `planli -= 1` ve ilgili salon/ekip/YBÜ $-1$. |
| `adim=2,4` (`MAX`) | `EK_ACIL_YBU` / `EK_ACIL_CERRAHI` / `MAX_BEKLE` | Kalan YBÜ veya salon + ekip kapasitesine göre | `ek_acil_karsilanan += 1` veya `kacirilan += 1`. |

### 5.2. Minimax Algoritması ve Bağımsız Doğrulama

`minimax_hesapla()` fonksiyonu tüm dalları budamasız tarayarak $O(b^d)$ zaman ve $O(b \cdot d)$ bellek karmaşıklığıyla optimum kararı ve `sayac["dugum_sayisi"]` değerini üretir:

$$
\text{Minimax}(s, d) = \begin{cases}
\text{Eval}(s), & \text{eğer } d \le 0 \text{ veya } \text{OyunBittiMi}(s) \\
\max_{a \in \text{Hamleler}(s)} \text{Minimax}(\text{Sonuc}(s, a), d - 1), & \text{eğer } \text{Sira}(s) = \text{MAX} \\
\min_{a \in \text{Hamleler}(s)} \text{Minimax}(\text{Sonuc}(s, a), d - 1), & \text{eğer } \text{Sira}(s) = \text{MIN}
\end{cases}
$$

* **Değişkenler:** $s$ mevcut `OyunDurumu` düğümünü, $d$ kalan arama derinliğini (`derinlik = 4`), $a$ mevcut durumda uygulanabilecek geçerli hamleyi, $\text{Sonuc}(s, a)$ hamle sonrası `HastaneDurumu.kopyala()` ile üretilen yeni çocuk durumu, $\text{Eval}(s)$ yaprak düğüm fayda skorunu ve $b$ ortalama dallanma faktörünü ($1 \le b \le 4$) gösterir.

Bağımsız testlerde (`HastaneDurumu(1, 1, 2, 3)`, `yedek_statik_degerlendir`, `d=4`) `H-001` (`kardiyoloji_ybu`, 92.0) 35 düğümle `KARDIYOLOJI_YBU` (149.60) almış; YBÜ dolduktan sonra gelen `H-004` (`GENEL_YBU`, 88.0) ayrı ekip havuzlu `KIRMIZI_ALAN` birimine (122.40, 21 düğüm) yönlendirilmiştir. Sıfır ekipte (`0,0,0,2`, 95.0) ve düşük aciliyette (`0,0,2,2`, 20.0) planlı ameliyatın ertelenmediği ve `birim_id_duzenle()` normalizasyonunun sorunsuz çalıştığı doğrulanmıştır.

---

## 6. Alfa-Beta Budama, Statik Değerlendirme ve Performans Analizi (Modül 3B)

> **Sorumlu Üye:** Yavuz Selim Erim (6. Üye, `B241200024`) | **Kaynak Dosya:** `modules/modul3_alfabeta.py`

### 6.1. Statik Değerlendirme Fonksiyonu (`statik_degerlendir`)

`modules/modul3_alfabeta.py`, Bölüm 5'teki aynı `OyunDurumu` ağacı üzerinde **Alfa-Beta Budama** ve entegre **Statik Değerlendirme Fonksiyonunu** çalıştırır. Yaprak düğümlerde ($d \le 0$ veya `oyun_bitti_mi() == True`) klinik fayda skoru şu formülle hesaplanır:

$$
\text{Eval}(s) = S_{\text{tahsis}}(s) - C_{\text{alternatif}}(s) - C_{\text{planlı}}(s) + R_{\text{rezerv}}(s)
$$

* **Değişkenler:** $S_{\text{tahsis}}(s)$, acil vakanın kabul ($+\text{aciliyet} \times w$) veya ret ($-\text{aciliyet} \times w \times 1.35$) puanını; $w$, bulanık aciliyet puanına göre risk katsayısını ($\ge 80 \Rightarrow 2.0$, $\ge 55 \Rightarrow 1.4$, $\ge 30 \Rightarrow 1.0$, $< 30 \Rightarrow 0.6$); $C_{\text{alternatif}}(s)$, yedek havuza yönlendirme cezasını (`12.0`); $C_{\text{planlı}}(s)$, ertelenen planlı ameliyat (`65.0` $\times$ adet) ve bekleyen planlı yük (`6.0` $\times$ adet) cezasını; $R_{\text{rezerv}}(s)$, serbest kaynak tamponunu (`+10.0` YBÜ, `+12.0` ameliyathane, `+8.0` ekip) ve ileri katman (`adim >= 2`) ek acil öngörü dengesini (`+28.0` karşılanan, `-12.0` kaçırılan) temsil eder.

**Tablo 6.1 - `statik_degerlendir()` Bileşenleri ve Ağırlıkları**

| Bileşen | Koşul | Skor Etkisi | Gerekçe |
| :--- | :--- | :-: | :--- |
| Doğrudan Tahsis / Ret | `tahsis_edildi_mi == True / False` | $+\text{aciliyet}\cdot w$ / $-\text{aciliyet}\cdot w \cdot 1.35$ | Kritik hastanın birimine yerleştirilmesi (`MAX`) ve reddin cezalandırılması. |
| Alternatif Birim | `alternatif_mi == True` | $-12.0$ | Ana birim boşken yedek havuzun gereksiz kullanımını önleme. |
| Planlı İptal / Bekleyen Yük | `ertelenen_planli` / `planli_ameliyat_sayisi` | $-65.0$ / $-6.0$ (adet başı) | Planlı operasyonların yalnızca kritik eşikte iptal edilmesi (`MIN`). |
| İleri Katman Öngörüsü | `ek_acil_karsilanan` / `ek_acil_kacirilan` | $+28.0$ / $-12.0$ | $d \ge 2$ katmanlarında gelecek kritik başvurulara kapasite koruma. |
| Kaynak Rezervi | Boş YBÜ / Ameliyathane / Ekip | $+10.0$ / $+12.0$ / $+8.0$ | Sonraki acil vakalar için serbest tampon bırakma. |

### 6.2. Alfa-Beta Budama ve Performans Karşılaştırması

`alfabeta_hesapla()` fonksiyonu, sonucu etkilemeyeceği kesinleşen dalları taramadan keserek en iyi sıralamada zaman karmaşıklığını $O(b^d)$'den $O(b^{d/2})$'ye indirir (bellek $O(b \cdot d)$):

$$
\text{AlphaBeta}(s, d, \alpha, \beta) = \begin{cases}
\text{Eval}(s), & \text{eğer } d \le 0 \text{ veya } \text{OyunBittiMi}(s) \\
\max_{a} \text{AlphaBeta}(\text{Sonuc}(s, a), d-1, \alpha, \beta) \quad (\beta \le \alpha \text{ ise kes}), & \text{eğer } \text{Sira}(s) = \text{MAX} \\
\min_{a} \text{AlphaBeta}(\text{Sonuc}(s, a), d-1, \alpha, \beta) \quad (\beta \le \alpha \text{ ise kes}), & \text{eğer } \text{Sira}(s) = \text{MIN}
\end{cases}
$$

* **Değişkenler:** $\alpha$, `MAX` oyuncusunun kök düğümden itibaren garanti altına aldığı en yüksek alt sınırı (başlangıç $-\infty$); $\beta$, `MIN` oyuncusunun kabul etmeye razı olduğu en düşük üst sınırı (başlangıç $+\infty$) ifade eder. `beta <= alfa` oluştuğunda döngü `break` ile sonlandırılır ve yalnızca geride taranmamış kardeş dal varsa (`kalan_dal > 0`) `budanan_dal` sayacı artırılır.

Aşağıdaki `alfabeta_hesapla()` bloğu, `MAX` katmanında $\alpha$ sınırının güncellenmesini ve $\beta \le \alpha$ sağlandığında kalan kardeş dalların budanmasını göstermektedir:

```python
# Amaç: MAX düğümünde en yüksek faydalı çocuk durumu seçmek ve beta <= alfa oluşunca dalları budamak
en_yuksek_puan = float("-inf")                       # MAX için başlangıç en iyi skor alt sınırı
for idx, cocuk in enumerate(olasi_durumlar):         # cocuk: olasi_hamleleri_getir() ile üretilen alt durum
    puan, _ = alfabeta_hesapla(cocuk, derinlik - 1, alfa, beta, False, degerlendir_fonk, sayac)
    if puan > en_yuksek_puan:                        # Daha yüksek fayda veren hamle bulunduysa güncelle
        en_yuksek_puan, en_iyi_cocuk = puan, cocuk
    if en_yuksek_puan > alfa:                        # MAX'ın garanti ettiği en iyi alt sınırı (alfa) yükselt
        alfa = en_yuksek_puan
    if beta <= alfa:                                 # Beta kesmesi: üstteki MIN bu dala asla izin vermez
        kalan_dal = toplam_cocuk - 1 - idx           # Taranmadan elenen kardeş dal sayısı
        if kalan_dal > 0:
            sayac["budanan_dal"] += kalan_dal        # Gerçek budama istatistiğini kaydet
        break
```

**Tablo 6.2 - Tekil Vaka Profillerinde Minimax ve Alfa-Beta Performansı (`HastaneDurumu(2, 1, 2, 3)`, `d = 4`)**

| Test Vakası | Aciliyet | Hedef Birim | MM / AB Skoru | MM Düğüm | AB Düğüm | Budanan | Tasarruf |
| :--- | :-: | :--- | :-: | :-: | :-: | :-: | :-: |
| `Vaka-1` (Akut Mİ) | 92.0 | `KARDIYOLOJI_YBU` | `208.0 / 208.0` | 56 | 20 | 36 | **%64.29** |
| `Vaka-2` (İç Kanama) | 96.0 | `AMELIYATHANE_1` | `216.0 / 216.0` | 46 | 17 | 29 | **%63.04** |
| `Vaka-3` (Enfeksiyon) | 58.0 | `DAHILIYE_SERVISI` | `111.2 / 111.2` | 63 | 23 | 40 | **%63.49** |
| `Vaka-4` (Poliklinik) | 20.0 | `YESIL_ALAN` | `42.0 / 42.0` | 63 | 23 | 40 | **%63.49** |

**Tablo 6.3 - Ardışık Kriz Simülasyonu (`HastaneDurumu(1, 1, 2, 3)`, `d = 4`, `kaynak_tahsis_et`)**

| Vaka | İstenen Birim | Aciliyet | Tahsis | Atanan Birim | Fayda | Düğüm (MM $\to$ AB) | Tasarruf | Kalan (Y/A/E/P) |
| :--- | :--- | :-: | :-: | :--- | :-: | :-: | :-: | :-: |
| `H-001` | `kardiyoloji_ybu` | 92.0 | `True` | `KARDIYOLOJI_YBU` | 168.0 | $35 \to 14$ | **%60.00** | 0/1/2/3 |
| `H-002` | `KARDIYOLOJI_YBU` | 89.0 | `True` | `KIRMIZI_ALAN` | 142.0 | $21 \to 12$ | **%42.86** | 0/1/1/3 |
| `H-003` | `GENEL_YBU` | 85.0 | `True` | `KIRMIZI_ALAN` | 140.0 | $15 \to 9$ | **%40.00** | 0/1/0/3 |
| `H-004` | `AMELIYATHANE_1` | 95.0 | `False` | `None` | -274.5 | $5 \to 5$ | **%0.00** | 0/1/0/3 |

* **Doğrulama:** Tekil vakalarda Minimax ve Alfa-Beta **birebir aynı skorları** üretmiş, ortalama **%63.58** düğüm tasarrufu sağlanmıştır. Ardışık kriz testinde YBÜ dolduğunda `H-002` ve `H-003` ekip havuzlu `KIRMIZI_ALAN`'a atanmış, ekip tükendiğinde `H-004` güvenli biçimde reddedilmiştir.

---

## 7. Mantıksal Bilgi Tabanı ve IF-THEN Kural Tasarımı (Modül 4A)

> **Sorumlu Üye:** Said Abou Allail (7. Üye, `B221200571`) | **Kaynak Dosya:** `modules/modul4_kurallar.py`

### 7.1. Sembolik Olgular ve Eşik Değerleri

`olgulari_cikar(hasta)` fonksiyonu, `Hasta` ölçümlerini eşik sabitleriyle karşılaştırıp tekrarsız bir olgu kümesi (`set`) üretir. Laboratuvar tahlilleri `type(deger) in (int, float)` ile denetlenerek Python'da `int` alt sınıfı olan `True`/`False` değerlerinin sayısal tahlil kabul edilmesi engellenir. Herhangi bir yüksek tahlil `anormal_tahlil` olgusunu üretir; belirti olgularının hiçbiri yoksa `risk_bulgusu_yok` eklenir.

**Tablo 7.1 - Sembolik Tıbbi Olgular ve Üretilme Koşulları**

| Olgu | Koşul | Olgu | Koşul |
| :--- | :--- | :--- | :--- |
| `ates_var` | `ates >= 38.0` $^\circ\text{C}$ | `siddetli_agri` / `orta_agri` | `agri >= 8` / `5 <= agri < 8` |
| `tasikardi` / `bradikardi` | `nabiz > 100` / `nabiz < 50` (+`nabiz_anormal`) | `gogus_agrisi` / `ileri_yas` | `gogus_agrisi==True` / `yas >= 65` |
| `hipertansiyon` | Sistolik `>= 140` veya diyastolik `>= 90` | `troponin_yuksek` | Sayısal `troponin >= 0.04` (+`anormal_tahlil`) |
| `hipertansif_kriz` | Sistolik `>= 180` veya diyastolik `>= 120` | `ckmb_yuksek` / `lokositoz` | Sayısal `ckmb > 5` / `wbc > 11000` (+`anormal_tahlil`) |
| `hipotansiyon` | Sistolik `< 90` mmHg | `risk_bulgusu_yok` | Hiçbir belirti olgusu üretilmemişse |

### 7.2. 22 IF-THEN Kuralı ve Çakışma Çözümü

Kurallar sabit `if` blokları yerine sözlük listesi (`id`, `kosullar`, `sonuc`, `oncelik`, `tani`, `hedef_birim`, `aciklama`) halinde tutulur; böylece çıkarım motoru kuralları okuyup gerekçelendirebilir. Birden fazla karar kuralı tetiklendiğinde `cakisma_coz()` sırasıyla (1) en yüksek `oncelik`, (2) en fazla koşul sayısı (*özgüllük*) ve (3) tanımlanma sırasına göre kazananı seçer.

**Tablo 7.2 - Mantıksal Bilgi Tabanı (Ara Kurallar `K01`–`K05`, Karar Kuralları `K06`–`K22`)**

| ID | IF Koşulları (VE) | THEN Sonuç / Ön Tanı | Hedef Birim | Öncelik |
| :-: | :--- | :--- | :--- | :-: |
| **K01–K05** | `ates_var`$\land$`lokositoz` $\to$ `enfeksiyon` (K01); `enfeksiyon`$\land$`tasikardi` $\to$ `sirs` (K02); `gogus_agrisi`$\land$`troponin_yuksek` (K03) / `ckmb_yuksek` (K04) $\to$ `akut_koroner_sendrom`; `hipertansif_kriz`$\land$`ileri_yas` $\to$ `inme_riski` (K05) | Ara sembolik olgular | — | — |
| **K06 / K07** | `akut_koroner_sendrom` / `bradikardi`$\land$`hipotansiyon` | Akut Koroner Sendrom / Hemodinamik İnstabilite | `KARDIYOLOJI_YBU` / `KIRMIZI_ALAN` | 100 / 98 |
| **K08 / K09** | `sirs`$\land$`hipotansiyon` / `siddetli_agri`$\land$`tasikardi`$\land$`hipotansiyon` | Septik Şok Şüphesi / İç Kanama Şüphesi | `GENEL_YBU` / `AMELIYATHANE_1` | 95 / 90 |
| **K10 / K11** | `inme_riski` / `hipotansiyon` | İnme Şüphesi / Hipotansiyon | `NOROLOJI_INME` / `KIRMIZI_ALAN` | 85 / 80 |
| **K21 / K12** | `hipertansif_kriz` / `sirs` | Hipertansif Kriz / SIRS-Sistemik Enfeksiyon | `KIRMIZI_ALAN` / `DAHILIYE_SERVISI` | 75 / 70 |
| **K13 / K14** | `enfeksiyon` / `gogus_agrisi` | Akut Enfeksiyon / Göğüs Ağrısı - EKG/Troponin Takibi | `DAHILIYE_SERVISI` / `SARI_ALAN` | 50 / 45 |
| **K22 / K15** | `anormal_tahlil` / `siddetli_agri` | Anormal Tahlil Takibi / Şiddetli Ağrı | `SARI_ALAN` / `SARI_ALAN` | 42 / 40 |
| **K16–K19** | `ates_var` (35), `nabiz_anormal` (30), `orta_agri` (30), `hipertansiyon` (25) | Ateş / Nabız / Orta Ağrı / Hipertansiyon Takibi | `SARI_ALAN` | 35–25 |
| **K20** | `risk_bulgusu_yok` | Ayaktan Poliklinik Muayenesi | `YESIL_ALAN` | 0 |

---

## 8. Çıkarım Motoru, İleri Zincirleme ve Açıklanabilirlik (Modül 4B)

> **Sorumlu Üye:** Agah Faruk Küçük (8. Üye, `B241200004`) | **Kaynak Dosya:** `modules/modul4_cikarim.py`

### 8.1. Modus Ponens ve İleri Zincirleme Mekanizması

`cikarim_yap(hasta)` Prolog kütüphanesi kullanmadan önermesel mantığın **Modus Ponens** kuralını ileri zincirleme (*forward chaining*) döngüsüyle uygular:

$$
(P_1 \land P_2 \land \dots \land P_n) \rightarrow Q,\qquad P_1, P_2, \dots, P_n \text{ doğruysa } Q \text{ çıkarılır.}
$$

* **Değişkenler:** $P_1, \dots, P_n$, bir kuralın `kosullar` (`IF`) listesindeki sembolik tıbbi olguları; $\land$, tüm koşulların aynı anda çalışma kümesinde bulunma zorunluluğunu (`all(k in olgular for k in kural["kosullar"])`); $Q$ ise koşullar sağlandığında çalışma kümesine eklenen `sonuc` (`THEN`) olgusunu temsil eder.

Döngü her turda henüz çalışmamış (`kural["id"] not in calisan_kurallar`) uygun kuralları bulur, sonuçlarını çalışma kümesine ekler, `_kural_izini_olustur(kural)` ile gerekçe izini kaydeder ve yeni kural tetiklenmeyene (sabit nokta) dek devam eder. Örneğin `H-002` vakasında Tur 1'de `K01` (`ates_var` + `lokositoz` $\to$ `enfeksiyon`), Tur 2'de `K02` (`enfeksiyon` + `tasikardi` $\to$ `sirs`), Tur 3'te ise `K12` (`sirs` $\to$ `DAHILIYE_SERVISI`, öncelik `70`) çalışır.

Aşağıdaki `cikarim_yap()` döngüsü, sembolik çalışma kümesi üzerinde Modus Ponens ve ileri zincirleme mekanizmasını gerçekleştirmektedir:

```python
# Amaç: Başlangıç olgularından yeni olgular türeterek uygulanabilir kural kalmayana dek ileri zincirleme yapmak
while True:
    uygun_kurallar = [                                     # Henüz çalışmamış ve tüm IF koşulları sağlanan kurallar
        k for k in kurallar
        if k["id"] not in calisan_kurallar and all(kosul in olgular for kosul in k["kosullar"])
    ]
    if not uygun_kurallar:                                 # Yeni tetiklenen kural yoksa sabit noktaya ulaşıldı
        break
    for kural in uygun_kurallar:
        calisan_kurallar.add(kural["id"])                  # Aynı kuralın tekrar çalışmasını önle
        olgular.add(kural["sonuc"])                        # THEN sonucunu çalışma kümesine ekle (Modus Ponens)
        aciklama_izleri.append(_kural_izini_olustur(kural))# Neden-sonuç gerekçesini açıklama izine kaydet
        if kural["hedef_birim"] is not None:               # Karar kuralı ise çakışma çözümü listesine ekle
            tetiklenen_karar_kurallari.append(kural)
```

### 8.2. Açıklanabilirlik ve Odaklı Doğrulama

Tetiklenen tüm karar kurallarının ön tanıları tekrarsız biçimde `on_tanilar` listesinde toplanır; `hedef_birim` ise yalnızca `cakisma_coz()` kazananından alınır. `aciklama_izleri` listesi başlangıç olgularını, çalışan kuralların neden-sonuç metinlerini ve öncelik çözümlemesini saklar.

**Tablo 8.1 - Çıkarım Motoru Doğrulama Senaryoları**

| Senaryo | Tetiklenen Kurallar | Kazanan (Öncelik) | Hedef Birim |
| :--- | :--- | :-: | :--- |
| `H-001` (Ali Veli — Akut Koroner Sendrom) | `K03`, `K04`, `K14`, `K15`, `K16`, `K17`, `K19`, `K22`, `K06` | `K06` (100) | `KARDIYOLOJI_YBU` |
| `H-002` (Ayşe Demir — SIRS) | `K01`, `K16`, `K17`, `K18`, `K22`, `K02`, `K13`, `K12` | `K12` (70) | `DAHILIYE_SERVISI` |
| `H-003` (Mehmet Kaya — Risksiz) | `K20` | `K20` (0) | `YESIL_ALAN` |
| Hipertansif kriz / İzole yüksek troponin / Boolean `True` tahlil | `K21` / `K22` / `K20` (`K22` tetiklenmez) | `75` / `42` / `0` | `KIRMIZI` / `SARI` / `YESIL_ALAN` |

---

## 9. Bulanık Mantık (Mamdani) Triyaj Denetleyicisi (Modül 5)

> **Sorumlu Üye:** Yusuf İslam Kaya (9. Üye, `B241200030`) | **Kaynak Dosya:** `modules/modul5_fuzzy.py`

### 9.1. Üyelik Fonksiyonları ve Dilsel Kümeler

Vital bulgulardaki sınır belirsizliğini (`37.9°C` vs `38.1°C`) keskin eşik sıçraması olmadan modellemek amacıyla `ucgen_uyelik` (orta/geçiş kümeleri) ve `yamuk_uyelik` (omuz noktaları $a=b$ veya $c=d$ dahil uç kümeler) sıfırdan tanımlanmıştır:

$$
\mu_{\text{üçgen}}(x; a, b, c) = \begin{cases} 1, & x = b \\ 0, & x \le a \text{ veya } x \ge c \\ \dfrac{x - a}{b - a}, & a < x < b \\ \dfrac{c - x}{c - b}, & b < x < c \end{cases}, \qquad
\mu_{\text{yamuk}}(x; a, b, c, d) = \begin{cases} 1, & b \le x \le c \\ 0, & x \le a \text{ veya } x \ge d \\ \dfrac{x - a}{b - a}, & a < x < b \\ \dfrac{d - x}{d - c}, & c < x < d \end{cases}
$$

* **Değişkenler:** $x$ ölçülen sayısal klinik girdiyi (veya $0\text{--}100$ çıktı skoru eksenini); $a$ ve $c$ (yamukta $a$ ve $d$) üyeliğin sıfır olduğu alt taban sınırlarını; $b$ üçgenin tepe noktasını; $[b, c]$ aralığı ise yamuğun üyelik derecesinin $1.0$ olduğu üst tavan platosunu temsil eder.

**Tablo 9.1 - Girdi ($V = 6$) ve Çıktı Değişkenlerinin Dilsel Kümeleri**

| Değişken (Birim) | Dilsel Kümeler ve Köşe Noktaları | Tip |
| :--- | :--- | :--- |
| **Ateş** ($^\circ\text{C}$) | Düşük $[30, 30, 35.5, 36.2]$, Normal $[36.0, 36.8, 37.6]$, Yüksek $[37.3, 38.3, 39.3]$, Kritik $[38.8, 39.5, 43, 43]$ | Yamuk & Üçgen |
| **Nabız** (/dk) | Düşük $[20, 20, 50, 60]$, Normal $[55, 75, 100]$, Yüksek $[90, 115, 135]$, Kritik $[125, 145, 220, 220]$ | Yamuk & Üçgen |
| **Büyük / Küçük Tansiyon** (mmHg) | Büyük: D $[40,40,85,95]$, N $[90,115,135]$, Y $[130,150,175]$, K $[165,185,260,260]$; Küçük: D $[20,20,55,65]$, N $[60,75,88]$, Y $[85,95,110]$, K $[105,115,160,160]$ | Yamuk & Üçgen |
| **Ağrı (`0–10`) / Troponin** (ng/mL) | Ağrı: Hafif $[0,0,2,4]$, Orta $[3,5,7]$, Şiddetli $[6,8,10,10]$; Troponin: Normal $[0,0,0.03,0.05]$, Yüksek $[0.04,0.1,5,5]$ | Yamuk & Üçgen |
| **Aciliyet Puanı** (`0–100`) | Düşük $[0, 0, 20, 35]$, Orta $[25, 45, 65]$, Yüksek $[55, 72, 88]$, Kritik $[80, 90, 100, 100]$ | Yamuk & Üçgen |

### 9.2. Mamdani Çıkarımı (`K1`–`K11`) ve Centroid Durulaştırma

`mamdani_cikarim()` 11 klinik kuralı `min` ($\land$) ve `max` ($\lor$) operatörleriyle işletir. Kritik bulgu baskın olduğunda ($\alpha_{\text{kritik}} \ge 0.7$) alt kümelerin ağırlık merkezini aşağı çekmesini önlemek amacıyla $\alpha_{\text{orta}} = 0.0$ ve $\alpha_{\text{yuksek}} = \min(\alpha_{\text{yuksek}}, 0.15)$ sınırlandırması uygulanır.

**Tablo 9.2 - Mamdani Bulanık Kuralları (`K1`–`K11`)**

| Kural | IF Koşulu | THEN | Operatör / Ağırlık |
| :-: | :--- | :-: | :--- |
| **K1 / K2** | Tüm temel vital normal $\land$ ağrı hafif / Ateş yüksek $\lor$ ağrı orta | `dusuk` / `orta` | `min` / `max` |
| **K3–K6** | Nabız Y$\land$B.Tansiyon Y (K3); Ağrı şiddetli (K4); Ateş Y$\land$Nabız Y (K5); K.Tansiyon Y (K6) | `yuksek` | `min` / doğrudan / `min*0.65` / doğrudan |
| **K7 / K8** | Herhangi kritik vital (K7); Hipotermi (`ates` düşük) $\lor$ hipotansiyon $\lor$ bradikardi (K8) | `kritik` | `max` |
| **K9 / K10** | Göğüs ağrısı $\land$ (nabız Y/K $\lor$ ağrı O/Ş) (K9); Yaş $\ge 65 \land$ (ateş/tansiyon Y $> 0.4$) (K10) | `kritik`+`yuksek` / `yuksek` | `max` + `0.5` taban / `0.75` sabit |
| **K11** | Boolean olmayan sayısal `troponin > 0.04` ng/mL | `kritik` | Yamuk üyelik derecesi |

Kırpılmış çıktı kümeleri birleştirilip $[0, 100]$ aralığında $\Delta x = 0.5$ adımıyla ($N = 201$ nokta) **Centroid** durulaştırması uygulanır ($O(1)$ sabit zaman/bellek):

$$
\mu_{\text{birleşik}}(x) = \max_{k \in \{\text{dusuk, orta, yuksek, kritik}\}} \min\!\left(\alpha_k,\; \mu_{\text{çıktı}, k}(x)\right), \qquad
z^* = \frac{\sum_{x=0}^{100} x \cdot \mu_{\text{birleşik}}(x)}{\sum_{x=0}^{100} \mu_{\text{birleşik}}(x)}
$$

* **Değişkenler:** $k$ dört çıktı risk kümesinden her birini, $\alpha_k$ ilgili kümenin kurallardan gelen maksimum ateşleme gücünü, $\mu_{\text{çıktı}, k}(x)$ $k$ kümesinin $x$ skorundaki üyeliğini, $\mu_{\text{birleşik}}(x)$ zarf yüksekliğini ve $z^*$ `[0.0, 100.0]` aralığına kırpılmış nihai aciliyet puanını temsil eder (`payda == 0` ise `50.0`). Risk sınıfları: $<30$ `Düşük`, $<55$ `Orta`, $<80$ `Yüksek`, $\ge 80$ `Kritik`.

Aşağıdaki `centroid_hesapla()` fonksiyonu, kırpılmış Mamdani çıktı kümelerinin sayısal integral ile ağırlık merkezini (`0–100`) hesaplamaktadır:

```python
# Amaç: Mamdani çıktı kümelerinin birleşik alanından Centroid (ağırlık merkezi) ile kesin 0-100 puanı üretmek
pay, payda, x = 0.0, 0.0, 0.0                       # pay: ∑(x·μ(x)), payda: ∑μ(x), x: 0..100 örnekleme noktası
while x <= 100.0:                                   # 0.5 adım aralığıyla toplam 201 örnekleme noktası taranır
    mu_x = 0.0                                      # x noktasındaki birleşik üyelik zarfı yüksekliği
    for etiket, alpha in kesilmis_kumeler.items():  # etiket: dusuk/orta/yuksek/kritik, alpha: kural ateşleme gücü
        if alpha > 0:
            mu_x = max(mu_x, min(alpha, cikti_uyeligi(x, etiket)))  # Mamdani min-kırpma ve max-birleştirme
    pay += x * mu_x                                 # Moment (ağırlıklı skor) toplamını güncelle
    payda += mu_x                                   # Toplam alan (üyelik toplamı) paydasını güncelle
    x += 0.5
return 50.0 if payda == 0 else round(max(0.0, min(100.0, pay / payda)), 2)  # Sıfıra bölme ve [0,100] koruması
```

**Tablo 9.3 - `bulanik_triyaj_hesapla()` Canlı Doğrulama Sonuçları**

| Vaka | Vital (Ateş / Nabız / Tansiyon / Ağrı) | Ek Bulgu | Puan ($z^*$) | Risk | Aktif Kümeler ($\alpha$) |
| :--- | :--- | :--- | :-: | :-: | :--- |
| **H-001 (Ali Veli, 64Y)** | $39.1^\circ\text{C}$ / 132 / 165–100 / 9 | Göğüs ağrısı, Troponin `0.8` | **87.73** | `Kritik` | `kritik: 1.00`, `yuksek: 0.15` |
| **H-002 (Ayşe Demir, 42Y)** | $38.0^\circ\text{C}$ / 104 / 135–85 / 5 | Troponin Normal | **53.47** | `Orta` | `orta: 1.00`, `yuksek: 0.36` |
| **H-003 (Mehmet Kaya, 24Y)** | $36.8^\circ\text{C}$ / 76 / 115–75 / 2 | Troponin Normal | **14.08** | `Düşük` | `dusuk: 0.96` |
| **Sınır (Hipotermi / Şok)** | $32.0^\circ\text{C}$ / 48 / 80–50 / 3 | Göğüs ağrısı Yok | **92.35** | `Kritik` | `kritik: 1.00` |

---

## 10. Grafik Arayüz (GUI), Sistem Entegrasyonu ve Uçtan Uca Test

> **Sorumlu Üye:** Zehra Ebrar Erbağ (10. Üye, `B241200043`) | **Kaynak Dosya:** `gui/app.py`

### 10.1. Arayüz Bileşenleri ve 3 Katlı Harita Ölçeklemesi

Harici görselleştirme kütüphanesi kullanılmadan `tkinter`/`ttk` ile kurulan `HastaneArayuzu`; sol komuta panelinde hazır/rastgele vaka seçimi, klinik/tahlil alanları ve kaynak sayaçlarını (`Spinbox`), sağ üstte üç dinamik karar özet kartını (Triyaj, Kaynak/Budama, Ön Tanı/İzler), altta ise iki sekmeli `Notebook` bileşenini (*5'li Algoritma Karşılaştırma Tablosu* ve *3 Katlı Sevk Haritası*) sunar. `_formu_oku()` tip doğrulaması yapar; `_sonuc_hesapla()` `kopyala()` ile yan etkisiz simülasyon yürütür; `atanan_birim = None` ve `inf` maliyetleri hata üretmeden kullanıcıya bildirilir.

Dikey asansör şaftları her katta aynı $(x, y)$ koordinatını paylaştığından düğümlerin üst üste binmesini önlemek için `Canvas` yatayda üç kat paneline ($k \in \{0, 1, 2\}$) bölünmüş ve doğrusal min-maks normalizasyonu uygulanmıştır:

$$
X_{\text{ekran}} = x_{1}^{(k)} + p_x + \frac{x - x_{\min}^{(k)}}{\max\!\left(1,\; x_{\max}^{(k)} - x_{\min}^{(k)}\right)} \cdot \left(x_{2}^{(k)} - x_{1}^{(k)} - 2p_x\right), \quad
Y_{\text{ekran}} = y_{1} + \left(1 - \frac{y - y_{\min}^{(k)}}{\max\!\left(1,\; y_{\max}^{(k)} - y_{\min}^{(k)}\right)}\right) \cdot \left(y_{2} - y_{1}\right)
$$

* **Değişkenler:** $(x, y)$ düğümün ham graf koordinatlarını; $k \in \{0,1,2\}$ kat indeksini; $x_{\min}^{(k)}, x_{\max}^{(k)}, y_{\min}^{(k)}, y_{\max}^{(k)}$ ilgili kattaki en küçük ve en büyük graf koordinatlarını; $x_1^{(k)}, x_2^{(k)}, y_1, y_2$ kat panelinin piksel sınırlarını; $p_x$ yatay kenar boşluğunu; $(X_{\text{ekran}}, Y_{\text{ekran}})$ ise piksel konumunu gösterir ($1 - \text{oran}_y$ terslemesi $y=0$ girişini alt cepheye, $y=42$ asansörleri üst cepheye yerleştirir).

### 10.2. Uçtan Uca 5 Modül Entegrasyon Test Sonuçları

**Tablo 10.1 - Referans Test Vakalarında 5 Modül Uçtan Uca Doğrulama (GUI Modu: Taze Kapasite `1/1/2/3`)**

| Vaka | Modül 4 (Ana Ön Tanı $\to$ Hedef) | Modül 5 (Puan / Risk) | Modül 3 (Atanan, Fayda, MM$\to$AB, Tasarruf) | Modül 2 (`A*` Maliyet / Düğüm) |
| :--- | :--- | :-: | :-: | :-: |
| **H-001 (Ali Veli, 64Y)** | Akut Koroner Sendrom $\to$ `KARDIYOLOJI_YBU` | `87.73` (*Kritik*) | `KARDIYOLOJI_YBU`, `159.46`, `35 -> 14` (**%60.00**) | `111.0` (`14`) |
| **H-002 (Ayşe Demir, 42Y)** | SIRS / Enfeksiyon $\to$ `DAHILIYE_SERVISI` | `53.47` (*Orta*) | `DAHILIYE_SERVISI`, `77.47`, `49 -> 20` (**%59.18**) | `132.0` (`16`) |
| **H-003 (Mehmet Kaya, 24Y)** | Poliklinik Muayenesi $\to$ `YESIL_ALAN` | `14.08` (*Düşük*) | `YESIL_ALAN`, `32.45`, `49 -> 20` (**%59.18**) | `32.0` (`3`) |

**Tablo 10.2 - Ardışık CLI Yürütmesi (`python test_senaryolari.py`) ve 5'li Rota Kıyaslaması (`H-001`)**

| CLI Ardışık Sıra | Puan / Risk | Atanan Birim | MM $\to$ AB (Tasarruf) | Kalan (Y/A/E/P) | | `H-001` Arama Alg. | Maliyet $g(n)$ | Genişletilen | Optimal |
| :--- | :-: | :--- | :-: | :-: | :-: | :--- | :-: | :-: | :-: |
| 1. `H-001` | `87.73` (*Kritik*) | `KARDIYOLOJI_YBU` | `35 -> 14` (**%60.00**) | `0/1/2/3` | | **BFS / DFS** | `167` / `363` | `24` / `23` | Hayır |
| 2. `H-002` | `53.47` (*Orta*) | `DAHILIYE_SERVISI` | `21 -> 12` (**%42.86**) | `0/1/2/3` | | **UCS** | **`111`** | `20` | **Evet** |
| 3. `H-003` | `14.08` (*Düşük*) | `YESIL_ALAN` | `21 -> 12` (**%42.86**) | `0/1/2/3` | | **Greedy / $A^*$ (M)** | `111` / **`111`** | `10` / **`14`** | Hayır / **Evet** |

---

## 11. Genel Mimari Değerlendirme, Sınırlılıklar ve Geliştirme Önerileri

1. **Klinik Prototip Sınırı:** Sistem eğitim amaçlı simülasyon ve kural/eşik prototipidir; gerçek tıbbi tanı yerine geçmez.
2. **Çekirdek Sözleşme (`models.py`):** `HastaneDurumu` docstring ifadesi kaynak kapasitelerini yansıtacak biçimde güncellenebilir; `@dataclass` ile tip denetimi ve `tahlil_sonuclari` için savunmacı sözlük kopyalaması eklenebilir.
3. **Orkestratör ve Giriş (`ortak.py`, `main.py`):** `atanan_birim is None` durumunda kısa devre koruması, `vaka_analiz_et()` için parametrik `sezgisel`/`derinlik` ayarları, `--cli` bayrağı ve grafik ekran bulunmayan ortamlar için `tk.TclError` geri dönüşü eklenebilir.
4. **Genişletilebilir Bulanık Girdiler (`modul5_fuzzy.py`):** `troponin` (`K11`) entegrasyonu başarıyla tamamlanmış olup, ileri sürümlerde `wbc` ve `ckmb` tahlilleri de bulanıklaştırma katmanına dahil edilebilir.

---

## Kaynakça

1. Russell, S., & Norvig, P. (2020). *Artificial Intelligence: A Modern Approach* (4th ed.). Pearson.
2. Hart, P. E., Nilsson, N. J., & Raphael, B. (1968). A formal basis for the heuristic determination of minimum cost paths. *IEEE Trans. Systems Science and Cybernetics*, 4(2), 100–107.
3. Knuth, D. E., & Moore, R. W. (1975). An analysis of alpha-beta pruning. *Artificial Intelligence*, 6(4), 293–326.
4. Zadeh, L. A. (1965). Fuzzy sets. *Information and Control*, 8(3), 338–353.
5. Mamdani, E. H., & Assilian, S. (1975). An experiment in linguistic synthesis with a fuzzy logic controller. *Int. J. Man-Machine Studies*, 7(1), 1–13.
6. Buchanan, B. G., & Shortliffe, E. H. (1984). *Rule-Based Expert Systems: The MYCIN Experiments*. Addison-Wesley.

---

## Ek A. Hastane Yerleşkesi Kat Planları, Dikey Geçişler ve Graf Entegrasyon Arayüzü

> **Sorumlu Üye:** Metehan Şahin (2. Üye, `B251200353`) | **Kaynak Dosya:** `modules/modul1_ajan.py`

### A.1. Bina İskeleti ve Üç Katlı Yerleşke Şemaları

Aşağıdaki ASCII kat planları, 30 düğümlü ve 39 bağlantılı hastane grafının tüm kat içi koridor maliyetlerini ve blok geçişlerini görsel olarak özetlemektedir:

```text
=== BİNA İSKELETİ ===
+----------------------------------+             +---------------------------+
|             A BLOK               |             |          B BLOK           |
| KAT 2: Noroloji/Inme, Dahiliye   |<--- (45) -->| KAT 2: Eczane Robot Ussu  |
|   | (Acil 10)    | (Genel 26)    |             |   | (B Asansor 14)        |
| KAT 1: Kardiyoloji & Genel YBU   |<== KOPRU ==>| KAT 1: Ameliyathane 1 & 2 |
|   | (Acil 10)    | (Genel 26)    |  (19 / 34)  |   | (B Asansor 14)        |
| KAT 0: Acil Giris, Triyaj, Tani  |<-(42/36/40)>| KAT 0: Laboratuvar        |
+----------------------------------+             +---------------------------+

=== KAT 0 — ZEMİN KAT (13 Düğüm, 15 Koridor) ===
                        [RADYOLOJI]  [ACIL_ASANSOR_K0]     [GENEL_ASANSOR_K0]
                             |28             |22                   |28
  [KIRMIZI_ALAN] --20-- [ACIL_TRANSFER_KORIDORU] --35-- [ZEMIN_ANA_HOL] --40-- [B_ASANSOR_K0]
                             |17      |15                |68         |36              |35
                        [SARI_ALAN]   |                  |   [B_SERVIS_KORIDORU_K0] --+
                               [TRIYAJ_MASASI]           |          |10
                                 |20  |42   |12          |    [LABORATUVAR]
                        [YESIL_ALAN]  |  [ACIL_GIRIS] ---+
                                      +-------> [B_SERVIS_KORIDORU_K0]

=== KAT 1 — YOĞUN BAKIM & CERRAHİ (10 Düğüm, 10 Koridor) ===
  [ACIL_ASANSOR_K1] --29--+                     +--22-- [GENEL_ASANSOR_K1]
                          v                     v
                     [YBU_KORIDORU_K1] --36-- [GECIS_KOPRUSU_K1] --19-- [B_ASANSOR_K1]
                       |23        |23                 |34                     |15
            [KARDIYOLOJI_YBU] [GENEL_YBU]             +--- [STERIL_KORIDOR_K1] --+
                                                              |16          |16
                                                      [AMELIYATHANE_1] [AMELIYATHANE_2]

=== KAT 2 — KLİNİK SERVİSLER & ECZANE (7 Düğüm, 6 Koridor) ===
  [ACIL_ASANSOR_K2] --39-- [SERVIS_KORIDORU_K2] --12-- [GENEL_ASANSOR_K2]
                             |33         |24       |45
                      [NOROLOJI_INME] [DAHILIYE]  [B_ASANSOR_K2] --15-- [ECZANE_ROBOT_USSU]
```

### A.2. Dikey Geçişler, Kat Özeti ve Takma Adlar

**Tablo A.1 - Dikey Geçişler (8 Bağlantı) ve Kat Bazlı Düğüm Dağılımı (30 Düğüm)**

| Geçiş / Kat Bileşeni | Düğümler ve Koordinat Özeti `(x, y)` | Maliyet | Sedye |
| :--- | :--- | :-: | :-: |
| Acil / B Blok / Genel Asansör | `ACIL_ASANSOR (15,42)` / `B_ASANSOR (80,26)` / `GENEL_ASANSOR (45,42)` (`K0↔K1↔K2`) | 10 / 14 / 26 | Evet |
| Personel Acil Merdiveni 1 & 2 | `ACIL_TRANSFER_KORIDORU ↔ YBU_KORIDORU_K1` (35); `ZEMIN_ANA_HOL ↔ YBU_KORIDORU_K1` (30) | 35 / 30 | Hayır |
| Kat 0 Klinik/Giriş (13 düğüm) | `ACIL_GIRIS (20,0)`, `TRIYAJ (20,12)`, `KIRMIZI (5,22)`, `SARI (30,20)`, `YESIL (5,8)`, `RADYOLOJI (5,38)`, `LAB (60,4)` | — | — |
| Kat 1 Kritik Birim (10 düğüm) | `KARDIYOLOJI_YBU (25,22)`, `GENEL_YBU (45,22)`, `AMELIYATHANE_1 (65,12)`, `AMELIYATHANE_2 (95,12)` | — | — |
| Kat 2 Servis Birim (7 düğüm) | `NOROLOJI_INME (25,22)`, `DAHILIYE_SERVISI (55,22)`, `ECZANE_ROBOT_USSU (80,12)` | — | — |

**Takma Adlar (`id_duzenle`):** Küçük/büyük harf ve Türkçe karakterler otomatik düzeltilir (`acil_giris` $\to$ `ACIL_GIRIS`). Kısa adlar: `POLIKLINIK` $\to$ `YESIL_ALAN`, `ACIL_GOZLEM` $\to$ `SARI_ALAN`, `YBU`/`YOGUN_BAKIM` $\to$ `GENEL_YBU`, `AMELIYATHANE` $\to$ `AMELIYATHANE_1`, `RESUSITASYON` $\to$ `KIRMIZI_ALAN`, `ECZANE` $\to$ `ECZANE_ROBOT_USSU`, `NOROLOJI`/`INME_UNITESI` $\to$ `NOROLOJI_INME`, `DAHILIYE` $\to$ `DAHILIYE_SERVISI`.

### A.3. Hazır Test Haritaları Programlama Arayüzü

Aşağıdaki Python örneği, Modül 1'deki üç hazır senaryo haritasını (`varsayilan`, `alternatif_guzergah`, `baglantisiz_karantina`) tek döngüde yükleyip rota erişilebilirliğini arama öncesinde doğrulamayı gösterir:

```python
# Amaç: Üç hazır test haritasındaki örnek rotaların ulaşılabilirliğini (BFS erişim kontrolü) denetlemek
from modules.modul1_ajan import test_haritalarini_getir

for senaryo_adi, paket in test_haritalarini_getir().items():  # senaryo_adi: harita anahtarı, paket: graf + örnek rotalar
    graf = paket["graf"]                                      # İlgili senaryoya ait HastaneGrafi örneği
    for baslangic, hedef in paket["ornek_rotalar"]:           # Test edilecek (başlangıç_id, hedef_id) çiftleri
        var_mi = graf.ulasilabilir_mi(baslangic, hedef)       # İki düğüm arasında geçerli sedye yolu var mı? (bool)
        print(senaryo_adi, baslangic, "->", hedef, "ulaşılabilir:", var_mi)
```
