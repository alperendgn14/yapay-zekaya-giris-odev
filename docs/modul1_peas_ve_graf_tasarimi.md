# Modül 1: Ajan Mimarisi (PEAS), Ortam Analizi ve Hastane Grafı

Hazırlayan: Metehan Şahin (Ajan ve Durum Uzayı Modelleme)
Öğrenci No: B251200353
Kod dosyası: [modules/modul1_ajan.py](../modules/modul1_ajan.py)
Teknik rapor: [docs/modul1_teknik_rapor.md](modul1_teknik_rapor.md)
Dal: `feat/modul1-ajan-graf`

Bu doküman Modül 1 kapsamında hazırlanan PEAS tablolarını, ortam analizini, 30 düğüm ve 39 bağlantılı hastane yerleşke grafını ve modül entegrasyon arayüzünü özetlemektedir.

## 1. Sistem Mimarisi ve Alt Ajanlar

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

## 2. PEAS Tabloları

Aşağıdaki tablolarda geçen canlı hasta monitörü, LiDAR/RFID algılayıcıları ve fiziksel robot hareketleri kavramsal akıllı hastane tasarımını ifade eder. Çalışan Python prototipinde ise bu algılayıcılar ve fiziksel hareketler örnek `Hasta` / `HastaneDurumu` verileri ve güncellenen graf kenar maliyetleri üzerinden simüle edilmektedir.

### 2.0. Sistem Geneli Özet (`sistem_genel_peas_getir`)
Ajan Tipi: Çoklu Ajan Mimarisi (`SistemOrtak.vaka_analiz_et`)

| Bileşen | Tanım (Hastane Karşılığı) | Seçim Gerekçesi |
| :--- | :--- | :--- |
| P (Performans Ölçütü) | Kritik hastaları doğru birime en kısa sürede ve yüksek doğrulukla ulaştırmak, kısıtlı yatak/ameliyathane kullanımında faydayı artırmak ve verilen kararları açıklanabilir üretmek. | Acilde vakayı geciktirmek ya da yanlış servise yollamak büyük risk taşır. Başarıyı sadece hızla değil doğruluk ve açıklanabilirlikle birlikte ölçmek gerekir. |
| E (Ortam) | Acil servis, 3 katlı ve 2 bloklu hastane yerleşkesi, anlık boş yatak ve ekip kapasitesi, hastaların vital/tahlil verileri ve koridor trafiği. | Kararları hem tıbbi bulgular hem boş yatak/ekip durumu hem de bina içi fiziksel trafik etkilediği için ortam bu üç katmanı kapsar. |
| A (Eyleyiciler) | Ön tanı ve triyaj etiketi atama, yatak/ameliyathane tahsis kararı verme, planlı operasyonu koruma ya da erteleme, transfer robotu için rota çıkarma. | Sistem dışarıyı sadece uyarı basarak değil, klinik yönlendirme, kaynak ayırma ve robot hareketi başlatarak etkiler. |
| S (Sensörler) | Simülasyonda: `Hasta` ve `HastaneDurumu` nesne alanları, `HastaneGrafi` düğüm/maliyet verileri. (Kavramsal donanım karşılığı: vital monitörler, laboratuvar sistemleri, kaynak doluluk ekranları, konum/engel sensörleri ve asansör durum sinyali.) | Doğru karar verebilmek için hasta cihazlarından, hastane kaynak sisteminden ve koridor algılayıcılarından aynı anda veri gelmelidir. |

### 2.1. Akıllı Triyaj ve Klinik Karar Ajanı
Ajan Tipi: Model Tabanlı + Fayda Tabanlı Hibrit Ajan (`cikarim_yap`, `bulanik_triyaj_hesapla`)

| Bileşen | Tanım (Hastane Karşılığı) | Seçim Gerekçesi |
| :--- | :--- | :--- |
| P (Performans Ölçütü) | Kritik vakaları (kırmızı alan) kaçırmadan yakalama, ön tanıların tahlillerle tutarlı olması, 0-100 bulanık puanın gerçek riske uyması ve adım adım gerekçe üretebilme. | Ağır hastayı düşük riskli diye yeşil alana almak en tehlikeli hatadır. Doktorun güvenmesi için kararın gerekçesi de görünmelidir. |
| E (Ortam) | Acil triyaj masası; hastanın vital bulguları, tahlil sonuçları, tıbbi kurallar ve keskin sınırı olmayan semptom aralıkları (`Hasta`, `CikarimSonucu`, `BulanikSonuc`). | 37.9 ile 38.1 derece ateş arasında keskin bir sınır yoktur. Ortam hem kesin IF-THEN kuralları hem bulanık aralıklar içerir. |
| A (Eyleyiciler) | Ön tanı listesi çıkarma, risk seviyesi (`düşük/orta/yüksek/kritik`) belirleme, hedef klinik birim seçme ve neden-sonuç açıklama izi oluşturma. | Bu ajan fiziksel taşıma yapmaz; sonraki adımları tetikleyecek klinik karar ve öncelik etiketi üretir. |
| S (Sensörler) | Simülasyonda: `Hasta` sınıfındaki ateş, nabız, tansiyon, ağrı, göğüs ağrısı ve tahlil alanları. (Kavramsal donanım karşılığı: ateş ölçer, EKG/nabız monitörü, tansiyon cihazı ve laboratuvar analizörleri.) | `models.py` içindeki `Hasta` sınıfında tutulan ateş, nabız, tansiyon ve tahlil alanları doğrudan bu sensörlere karşılık gelir. |

### 2.2. Acil Müdahale ve Kaynak Koordinasyon Ajanı
Ajan Tipi: Fayda Tabanlı ve Rekabetçi Ajan (`minimax_hesapla`, `kaynak_tahsis_et`)

| Bileşen | Tanım (Hastane Karşılığı) | Seçim Gerekçesi |
| :--- | :--- | :--- |
| P (Performans Ölçütü) | Kısıtlı YBÜ yatağı, ameliyathane ve cerrahi ekip dağıtımında yüksek fayda skoru üretme; kritik hastayı bekletmeden planlı ameliyatları dengede tutma ve Alfa-Beta ile yüksek budama oranı (%) yakalama. | Her talebe onay verilemez; acil hasta ile planlı operasyon arasında denge kurulmalı ve oyun ağacı gereksiz dallardan arınmalıdır. |
| E (Ortam) | Anlık boş YBÜ yatağı, boş ameliyathane, müsait cerrahi ekip sayısı, planlı operasyon yükü ve Acil Triyaj Masası ile Planlı Operasyon Yönetimi arasındaki rekabet (`HastaneDurumu`, `KaynakKarari`). | Modül 3 sıfır toplamlı iki oyunculu problem olduğu için ortamın odağı kısıtlı `HastaneDurumu` kaynakları üzerindeki çatışmadır. |
| A (Eyleyiciler) | Yatak veya ameliyathane tahsisini onaylama ya da reddetme, alternatif uygun birime yönlendirme, gerekirse planlı ameliyatı erteleme. | Kaynak yöneticisinin sahaya etkisi sadece birim atama ve ameliyat takvimini güncelleme kararlarıdır. |
| S (Sensörler) | Simülasyonda: `HastaneDurumu` kaynak sayaçları, `BulanikSonuc.aciliyet_puani` ve `CikarimSonucu.hedef_birim` girdileri. (Kavramsal donanım karşılığı: hastane kaynak yönetim ve ameliyat takvimi sistemi.) | Tahsis yaparken hem eldeki boş yatak sayısını hem de gelen vakanın aciliyet derecesini bilmek zorundadır. |

### 2.3. Otonom Sedye ve İlaç Transfer Robotu
Ajan Tipi: Hedef Tabanlı + Maliyet Duyarlı Ajan (`HastaneGrafi`, Modül 2 arama fonksiyonları)

| Bileşen | Tanım (Hastane Karşılığı) | Seçim Gerekçesi |
| :--- | :--- | :--- |
| P (Performans Ölçütü) | Başlangıçtan hedef birime ulaşma başarısı, en düşük toplam geçiş maliyeti g(n) (birim: eşdeğer transfer süresi/puanı = mesafe + yoğunluk + asansör), sıfır sedye/steril kural ihlali ve A* ile daha az düğüm genişletme. | En az düğüm geçen yol kalabalıksa hastayı geciktirir. O yüzden hem eşdeğer transfer süresi/puanı g(n), hem kural uyumu hem genişletilen düğüm sayısı ölçülmelidir. |
| E (Ortam) | 2 bloklu ve 3 katlı akıllı hastane yerleşke grafı G=(V,E); ayrı transfer koridorları, zemin ana holü, 1. kat geçiş köprüsü, 3 ayrı asansör çekirdeği ve 2 personel acil merdiveni. | Hastaneler tek katlı düz bir grid değildir; klinik odalardan ayrı transfer koridorları, bloklar arası köprü, asansörler ve steril hatlar bulunur. |
| A (Eyleyiciler) | Simülasyonda: geçerli komşu düğüm seçimi ve sedye/steril kısıtlı rota üretimi (`sadece_sedye_uygun`, `steril_izin` filtreleriyle). (Kavramsal donanım: robot sürüş/dönüş eyleyicileri ve kartlı kapı geçiş isteği.) | Graf katmanında geçerli geçiş seçimleri `komsulari_getir()` filtreleriyle kısıtlanır; fiziksel motor ve kartlı kapı kontrolü kavramsal katmandadır. |
| S (Sensörler) | Simülasyonda: başlangıç/hedef düğüm ID'si, `HastaneGrafi` koordinatları `(x, y, kat)`, kenar maliyetleri ve kısıt bayrakları. (Kavramsal donanım: RFID/beacon iç konum, koridor LiDAR'ı ve asansör arıza/doluluk sinyali.) | Gerçek binada GPS çekmeyeceği için RFID/LiDAR/asansör sensörleri kavramsal olarak tanımlanmış, yazılımda ise graf verileriyle simüle edilmiştir. |

## 3. Ortam Özellikleri

| Ortam Özelliği | Değerlendirme | Gerekçe |
| :--- | :--- | :--- |
| Gözlemlenebilirlik | Kısmi Gözlemlenebilir (Partially Observable \| Rota Alt Problemi: Tam Gözlemlenebilir) | Sensörler vital bulguları ve boş yatak sayısını okur; ancak tam tetkik çıkmadan iç patolojiler, hastanenin anlık koridor yoğunluğu veya yoldaki yeni ambulanslar tümüyle görülemez (anlık yoğunluğun tam görülememesi kısmi gözlemlenebilirliğe örnektir). Sabit haritada ise tüm düğümler, geçişler ve maliyetler görülebildiği için rota arama alt problemi tam gözlemlenebilir kabul edilir. |
| Belirlenebilirlik | Stokastik (Stochastic \| Rota Alt Problemi: Deterministik) | Hastanın durumu müdahaleye rağmen kötüleşebilir, asansör arızalanabilir ya da aynı anda birden fazla acil gelebilir. Aynı karar her seferinde aynı sonucu garantilemez. Sabit maliyetli graf araması kendi içinde deterministik bir alt problemdir. |
| Karar Bağlılığı | Ardışık (Sequential) | Şimdi verilen bir YBÜ yatağı ya da ameliyathane tahsisi sonraki vakaların kullanabileceği kaynağı azaltır, seçilen birim sonraki rota süresini etkiler. Kararlar birbirinden kopuk değildir. |
| Zaman Değişimi | Dinamik (Rota Alt Problemi: Statik) | Gerçek hastane ajan hesaplama yaparken bile değiştiği için dinamiktir. Ancak yazılımda arama sırasında graf sabit olduğundan Modül 1-2 rota bulma alt problemi statiktir; dinamiklik aramalar arası `koridor_yogunlugu_guncelle()`, `asansor_gecikmesi_uygula()` ve `asansor_arizasi_uygula()` ile simüle edilir. |
| Ajan Yapısı | Çoklu Ajan (İşbirlikçi + Rekabetçi \| Rota Alt Problemi: Tek Ajanlı) | Bütün sistemde Triyaj Ajanı ile Transfer Robotu işbirlikçi, Modül 3'te Acil Triyaj Masası ile Planlı Operasyon Yönetimi rekabetçidir. Yalnızca graf üzerinde rota arama alt problemi ise tek ajanlı (Single-Agent) çözülür. |
| Durum Uzayı Yapısı (Ek) | Hibrit (Ayrık + Sürekli) | Odalar ve yatak sayıları ayrık; ateş, nabız, tansiyon ve süre süreklidir. Modül 5'te bulanık mantık kurmamızın sebebi de budur. |
| Ortam Bilgisi (Ek) | Kısmen Bilinen (Partially Known \| Rota Alt Problemi: Bilinen) | Sabit haritada kat planı, düğüm geçişleri ve yol maliyetleri baştan tanımlıdır ve tamamen bilinir (rota alt problemi bilinen ortamdır). Hastane genelinde ise klinik müdahale eyleminin hastayı kesin iyileştirme veya kötüleştirme olasılığı, yoğun saatlerde asansör çağırma veya koridor kullanımının gecikme olasılık dağılımı ve acil kaynak tahsisinin planlı ameliyatları erteleme olasılığı baştan tam bilinmediği için genel ortam kısmen bilinen kabul edilir. |

## 4. Hastane Graf Tasarımı ve Kat Planları (2 Blok, 3 Kat, 30 Düğüm, 39 Bağlantı)

Grafı kurarken hastane birimlerini gerçekçi bir yerleşke düzenine oturttum. A Blok acil, yoğun bakım ve klinik servisleri; B Blok ise laboratuvar, ameliyathaneler ve eczane robot üssünü tutuyor. Klinik ve servis odaları transfer koridoru gibi kullanılmasın diye 12 klinik birimin tamamı (`KIRMIZI_ALAN`, `SARI_ALAN`, `YESIL_ALAN`, `RADYOLOJI`, `LABORATUVAR`, `KARDIYOLOJI_YBU`, `GENEL_YBU`, `AMELIYATHANE_1`, `AMELIYATHANE_2`, `NOROLOJI_INME`, `DAHILIYE_SERVISI`, `ECZANE_ROBOT_USSU`) ayrı koridor/hol düğümlerine tek kapıdan bağlanır.

İki blok birbirine tüm 3 katta toplam 6 geçitle bağlanır: Kat 0'da 3 koridor (`TRIYAJ_MASASI <-> B_SERVIS_KORIDORU_K0`, `ZEMIN_ANA_HOL <-> B_SERVIS_KORIDORU_K0`, `ZEMIN_ANA_HOL <-> B_ASANSOR_K0`), Kat 1'de `GECIS_KOPRUSU_K1` üzerinden 2 bağlantı (`B_ASANSOR_K1` ve `STERIL_KORIDOR_K1`) ve Kat 2'de 1 servis koridoru (`SERVIS_KORIDORU_K2 <-> B_ASANSOR_K2`).

### 4.1. Bina ve Blok İskeleti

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

### 4.2. Kat 0 - Zemin Kat (Acil Servis, Triyaj ve Tanı | 13 Düğüm, 15 Koridor)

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

### 4.3. Kat 1 - 1. Kat (Yoğun Bakım ve Cerrahi | 10 Düğüm, 10 Koridor)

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

### 4.4. Kat 2 - 2. Kat (Klinik Servisler ve Eczane Robot Üssü | 7 Düğüm, 6 Koridor)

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

### 4.5. Dikey Geçişler (3 Asansör Şaftı + 2 Personel Merdiveni | 8 Bağlantı)

| Geçiş Türü | Bağlanan Düğümler | Maliyet | Sedye Uygun mu? | Açıklama |
| :--- | :--- | :---: | :---: | :--- |
| Acil Sedye Asansörü | `ACIL_ASANSOR_K0 <-> K1 <-> K2` | 10 / kat | Evet | Kırmızı Kod öncelikli hızlı sedye asansörü |
| B Blok Cerrahi/Servis Asansörü | `B_ASANSOR_K0 <-> K1 <-> K2` | 14 / kat | Evet | Ameliyathane, laboratuvar ve eczane hattı |
| Genel Hasta/Ziyaretçi Asansörü | `GENEL_ASANSOR_K0 <-> K1 <-> K2` | 26 / kat | Evet | Ziyaretçi yoğunluğundan dolayı yavaş |
| Personel Acil Merdiveni 1 | `ACIL_TRANSFER_KORIDORU <-> YBU_KORIDORU_K1` | 35 | Hayır | Sadece yaya personel için (`sadece_sedye_uygun=False`) |
| Personel Acil Merdiveni 2 | `ZEMIN_ANA_HOL <-> YBU_KORIDORU_K1` | 30 | Hayır | Sadece yaya personel için (`sadece_sedye_uygun=False`) |

Maliyet tasarımında `ACIL_GIRIS -> ZEMIN_ANA_HOL -> GENEL_ASANSOR` hattını adım sayısı az ama kalabalık ve yavaş olacak şekilde yüksek ağırlıklı bıraktım. Böylece sadece adım sayan BFS ve sadece düz mesafeye bakan Greedy kalabalığa takılırken, gerçek maliyete bakan UCS ile A* daha sakin ve hızlı rotalara yöneliyor.

## 5. Düğüm ve Koordinat Tabloları (30 Düğüm)

### Kat 0 - Zemin Kat (13 Düğüm)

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

### Kat 1 - 1. Kat (10 Düğüm)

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

### Kat 2 - 2. Kat (7 Düğüm)

| Düğüm ID | Birim Adı | `(x, y)` | Blok / Bölge |
| :--- | :--- | :---: | :--- |
| `ACIL_ASANSOR_K2` | Kırmızı Kod Sedye Asansörü (Kat 2) | `(15, 42)` | A Blok / kirmizi |
| `GENEL_ASANSOR_K2` | Genel Hasta/Ziyaretçi Asansörü (Kat 2) | `(45, 42)` | A Blok / gecis |
| `SERVIS_KORIDORU_K2` | 2. Kat Klinik Servis ve Transfer Koridoru | `(45, 34)` | A Blok / gecis |
| `NOROLOJI_INME` | Nöroloji ve Akut İnme Ünitesi | `(25, 22)` | A Blok / kritik |
| `DAHILIYE_SERVISI` | Dahiliye ve Enfeksiyon Servisi | `(55, 22)` | A Blok / servis |
| `B_ASANSOR_K2` | B Blok Cerrahi ve Servis Asansörü (Kat 2) | `(80, 26)` | B Blok / servis |
| `ECZANE_ROBOT_USSU` | Merkezi Eczane ve Otonom İlaç Robotu Üssü | `(80, 12)` | B Blok / servis |

### Takma Adlar (`id_duzenle`)

Küçük/büyük harf farkları (`acil_giris` -> `ACIL_GIRIS`) `id_duzenle()` içinde otomatik çözülüyor. Kısa ad olarak da şunlar tanımlı:
- `POLIKLINIK` -> `YESIL_ALAN`
- `ACIL_GOZLEM` -> `SARI_ALAN`
- `YOGUN_BAKIM`, `YBU` -> `GENEL_YBU`
- `AMELIYATHANE` -> `AMELIYATHANE_1`
- `RESUSITASYON` -> `KIRMIZI_ALAN`
- `ECZANE` -> `ECZANE_ROBOT_USSU`
- `INME_UNITESI`, `NOROLOJI` -> `NOROLOJI_INME`
- `DAHILIYE` -> `DAHILIYE_SERVISI`

## 6. Diğer Modüllerle Entegrasyon Arayüzü

- **Bilgisiz ve Bilgili Arama Modülleri (`modul2_bilgisiz.py`, `modul2_bilgili.py`):**
  `test_senaryolari.py` içindeki `acil_giris` ve `ACIL_GIRIS` gibi farklı yazımlar arama öncesinde `graf.id_duzenle(baslangic_id)` ve `graf.id_duzenle(hedef_id)` ile kanonik ID'ye dönüştürülür. `komsulari_getir(dugum_id)` varsayılan olarak sedyeye uygun yolları döndürür; yaya personel geçişleri için `sadece_sedye_uygun=False`, steril koridorları devre dışı bırakmak için ise `steril_izin=False` kullanılır.
- **Kural Tabanlı Sistem (`modul4_kurallar.py`, `modul4_cikarim.py`):** `hedef_birim` çıktısı olarak graf tablosundaki standart birim ID'leri (`KARDIYOLOJI_YBU`, `GENEL_YBU`, `AMELIYATHANE_1`, `NOROLOJI_INME`, `DAHILIYE_SERVISI`, `KIRMIZI_ALAN`, `SARI_ALAN`, `YESIL_ALAN`) kullanılır.
- **Rekabetçi Kaynak Tahsisi (`modul3_minimax.py`, `modul3_alfabeta.py`):** Yatak doluluğu durumunda `atanan_birim` alanı aynı standart birim ID'leriyle (`KIRMIZI_ALAN`, `SARI_ALAN`, `GENEL_YBU` vb.) eşleştirilir.
- **Grafik Arayüz (`gui/app.py`):** Arayüz, 3 katlı yerleşke haritasını çizmek ve giriş noktasını doğrulamak için doğrudan `varsayilan_graf_olustur()`, `dugum_idlerini_getir()`, `id_duzenle()`, `dugum_getir()`, `kata_gore_dugumler()` ve `tum_kenarlari_getir()` metotlarını kullanır; ayrıca `ajan_peas_tablosunu_getir()`, `ortam_karakterizasyonunu_getir()`, `kata_gore_kenarlar()`, `dikey_kenarlari_getir()`, `koridor_yogunlugu_guncelle()`, `asansor_arizasi_uygula()`, `asansor_gecikmesi_uygula()` ve `maliyetleri_sifirla()` metotları da kullanıma hazır API olarak sunulur.

### 6.1. Hazır Test Haritaları (`test_haritalarini_getir`)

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

## 7. A* İçin Sezgisel Kabul Edilebilirlik Notu

A*'ın en düşük maliyetli yolu kaçırmaması için `h(n) <= h*(n)` şartı sağlanmalıdır. Hazırlanan üç test haritasında her kenar maliyeti ortak alt sınır kuralına (`|Δx| + |Δy| + 10 * |Δkat| >= Öklid + 10 * |Δkat|`) uygun tutularak `sezgisel_uygunluk_kontrolu()` testinden geçirilmiştir. Ayrıca kod içinde `kenar_ekle(..., asgari_maliyet_kontrolu=True)` ve `dugum_ekle(..., uzerine_yaz=True)` bu ortak alt sınırı hem güncel maliyette hem `varsayilan_maliyet` üzerinde denetler; `0.001` tolerans nedeniyle kabul edilen kesirli maliyetleri de alt sınıra yükselterek saklar (`maliyet < alt_sinir` değerinin grafta kalmasını engeller). `koridor_yogunlugu_guncelle()` `asgari_maliyet` altına düşürmez ve `asansor_gecikmesi_uygula()` negatif gecikmeyi reddeder. Dolayısıyla A* optimumluk garantisi bu doğrulanmış haritalar ile korunan alt sınır kuralları üzerinde ve Modül 2'de `kat_carpani <= 10` seçildiği sürece geçerlidir.

## 8. `modules/modul1_ajan.py` Kod Parçalarının Açıklaması

Modülün içinde yazdığım her bölümün ne işe yaradığını kısaca özetledim:

- **Import ve yol ayarı (`try / except ImportError`):** BFS tabanlı erişim kontrollerinde kuyruğun başından hızlı eleman çekebilmek için `deque`, koordinat ve maliyetlerde sonlu sayı (`math.isfinite`) kontrolü için `math` kullandım. Dosyayı `main.py` yerine doğrudan `modules/modul1_ajan.py` olarak çalıştırdığımda Python üst klasördeki `models.py` dosyasını görmediği için `sys.path` listesine proje kök dizinini ekliyorum.
- **PEAS ve ortam fonksiyonları (`sistem_genel_peas_getir`, `ajan_peas_tablosunu_getir`, `ortam_karakterizasyonunu_getir`, `peas_ozetini_yazdir`):** İlk fonksiyon tüm sistemin özetini, ikincisi Triyaj, Kaynak ve Robot olmak üzere 3 alt ajanın ayrıntılı PEAS sözlüklerini ve seçim gerekçelerini döner (donanım sensörleri kavramsal tasarım, kod tarafı ise örnek veri simülasyonudur). Üçüncüsü 5 temel + 2 ek ortam özelliğini listeler, `peas_ozetini_yazdir` ise bunları döngüyle terminalde gösterir.
- **`HastaneGrafi.__init__` ve `id_duzenle`:** `dugumler` sözlüğünde `Dugum` nesnelerini, `komsuluk` içinde komşuları sıralı liste halinde, `dugum_detaylari` ve `kenar_detaylari` içinde de blok, bölge ve maliyet detaylarını tutuyorum. `id_duzenle()` küçük harfli, tireli, birden çok alt çizgili, çoklu boşluklu veya Türkçe karakterli düğüm adlarını tek formata çeker (yalnızca boşluk/alt çizgi/tire içeren girdiler boş `""` olur); takma ad izni açıksa kısa isimleri yalnızca hedef düğüm grafta varsa gerçek oda adına çevirir.
- **Düğüm ve kenar yönetimi (`_dugum_kopyala`, `_kenar_asgari_maliyeti`, `_alt_sinirla_dogrula`, `dugum_ekle`, `kenar_ekle`, `kenar_kaldir`):** `dugum_ekle(..., uzerine_yaz=False)` `Dugum` tipi ve boş olmayan `ad` kontrolünü yapar; boş ID, eksik/hatalı tipli koordinat veya kat değerini, izinsiz tekrarlanan ID'yi ve konum değiştiğinde bağlı kenarların hem güncel hem `varsayilan_maliyet` değerlerinde A* alt sınırını bozacak koordinat güncellemelerini grafa yazmadan `ValueError` ile engeller. Mevcut düğüm güncellenirken yalnızca çağrıda açıkça verilen metadata alanlarını değiştirir (yeni düğümde varsayılanları kullanır, `aciklama=""` verilince temizler) ve saklarken `_dugum_kopyala()` ile kopya alır. `kenar_ekle()`, koordinat güncellemesi ve `sezgisel_uygunluk_kontrolu()` aynı `_kenar_asgari_maliyeti` (`|Δx| + |Δy| + 10 * |Δkat|`) kuralını kullanır; denetim açıkken `0.001` tolerans nedeniyle kabul edilen kesirli maliyetler alt sınıra yükseltilerek saklanır. `kenar_kaldir()` ise komşuluk listesini bozmadan ilgili bağlantıyı siler.
- **Sorgu metotları (`dugum_getir`, `komsulari_getir`, `maliyet_getir`, `tum_dugumleri_getir`, `kata_gore_dugumler`, `dugum_detayi_getir`, `kenar_detayi_getir`, `tum_kenarlari_getir`, `kata_gore_kenarlar`, `dikey_kenarlari_getir`):** `dugum_getir()`, `tum_dugumleri_getir()` ve `kata_gore_dugumler()` iç veriyi korumak için `_dugum_kopyala()` ile kopya nesne döner. `komsulari_getir()` ve `maliyet_getir()` varsayılan sedye/steril filtrelerini destekler (`maliyet_getir()` varsayılanı tüm kenarlar için `False` tutularak geriye dönük uyumludur). `dikey_kenarlari_getir(sadece_sedye_uygun=False, steril_izin=True)` de aynı sedye ve steril filtrelerini destekler. `tum_kenarlari_getir()` yalnızca maliyet, `gecis_tipi` ve `sedye_uygun` yönünden birebir simetrik kenarları tek kayıt yapar.
- **Dinamik güncelleme metotları (`koridor_yogunlugu_guncelle`, `_gecerli_asansor_saftlari`, `asansor_arizasi_uygula`, `asansor_gecikmesi_uygula`, `maliyetleri_sifirla`):** `koridor_yogunlugu_guncelle()` ve `asansor_gecikmesi_uygula()` negatif değerleri reddeder, `varsayilan_maliyet` üstüne ekler ve `asgari_maliyet` altına indirmez. `_gecerli_asansor_saftlari()` ile yalnızca farklı katlar arasındaki tanımlı şaft adları (`ACIL_ASANSOR`, `GENEL_ASANSOR`, `B_ASANSOR`) kabul edilir; boş veya geçersiz adda `0` döner ve graf değişmez. Tam arıza durumunda `asansor_arizasi_uygula()` ilgili dikey şaftı tamamen kapatır (`kat_kaynak != kat_hedef` koşuluyla yalnızca dikey şaft kenarlarına etki eder ve etkilenen yönlü kenar sayısını döner); `maliyetleri_sifirla()` açık kenarların maliyetini başa alır.
- **Bağlılık ve sezgisel kontrolleri (`ulasilabilir_mi`, `ulasilamayan_dugumleri_getir`, `graf_bagli_mi`, `sezgisel_uygunluk_kontrolu`):** `deque` tabanlı BFS ile iki düğüm arasında yol olup olmadığını ve karantina gibi durumlarda izole kalan düğümleri bulur. `graf_bagli_mi(baslangic_id=None, ..., guclu_baglilik=True)` geçersiz bir başlangıç ID verildiğinde `False` döner, `None` ise `"ACIL_GIRIS"` veya ilk düğümden ileri ve ters BFS ile güçlü bağlılığı denetler. `sezgisel_uygunluk_kontrolu(kat_carpani=10)` geçersiz/negatif `kat_carpani` için `ValueError` verir ve tüm kenarlarda hem güncel maliyeti hem de `varsayilan_maliyet` değerini ortak `|Δx| + |Δy| + |Δkat| * kat_carpani` alt sınırına karşı doğrudan denetler.
- **Özet ve harita üreticiler (`graf_ozeti_getir`, `kat_planini_yazdir`, `varsayilan_graf_olustur`, `alternatif_guzergah_grafi_olustur`, `baglantisiz_karantina_grafi_olustur`, `test_haritalarini_getir`, `ornek_kullanim_goster`):** `graf_ozeti_getir()` `tum_kenarlari_getir()` üzerinden tutarlı düğüm/kenar sayısı çıkarır ve personel merdiveni sayımını `gecis_tipi == "personel_merdiveni"` üzerinden hesaplar. Harita üreticiler normal, `ACIL_ASANSOR` kapalı/yoğun ve B Blok karantinalı 3 senaryoyu kurar; `ornek_kullanim_goster()` eksik düğüm durumunda hata vermeden uyarı basar.
