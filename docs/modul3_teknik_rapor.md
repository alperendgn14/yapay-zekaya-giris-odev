# Modül 3 - minimax_teknik_rapor

Ders: ISE 315 - Yapay Zekaya Giriş  
Konu: Akıllı Hastane ve Otonom Acil Müdahale Sistemi (Modül 3: Kritik Kaynak Dağıtımı ve Minimax Algoritması)  
Hazırlayan: Eren Utku Çakar (5. Üye - Rekabetçi Arama & Minimax Sorumlusu)  
Öğrenci No: B241200056
Kod: [modules/modul3_minimax.py](../modules/modul3_minimax.py)  
Ortak Modül Entegrasyonu: [modules/modul3_alfabeta.py](../modules/modul3_alfabeta.py)

## 1. Teknik Rapor - Modül 3 (Minimax)

### 1.1. Modülün Amacı ve Sistem Akışındaki Yeri

Acil servise başvuran bir hastanın klinik triyaj değerlendirmesi tamamlandıktan sonra, kısıtlı hastane kapasitesinin (yoğun bakım yatağı, ameliyathane, cerrahi ekip) acil vakalar ile önceden planlanmış operasyonlar arasında paylaştırılması `SistemOrtak.vaka_analiz_et(hasta)` akışı içinde Modül 3 tarafından yürütülür.

Modül 3 iki aşamalı bir iş bölümüyle yapılandırılmıştır:

1. **Oyun Ağacı ve Minimax Çekirdeği (`modules/modul3_minimax.py` - 5. Üye):** Gelen vakanın hedef birimini ve bulanık aciliyet puanını `HastaneDurumu` kaynak sayaçlarıyla birleştirerek iki oyunculu sıfır toplamlı oyun ağacını (`OyunDurumu`) kurar. Budama yapmadan tüm dalları tarayan saf **Minimax** algoritması (`minimax_hesapla`) ile optimum tahsis kararını ve gezilen toplam düğüm sayısını üretir.
2. **Alfa-Beta Budama ve Statik Değerlendirme (`modules/modul3_alfabeta.py` - 6. Üye):** `OyunDurumu` ağacı üzerinde $\alpha-\beta$ budama prosedürünü ve yaprak düğümler için statik değerlendirme fonksiyonunu işleterek gereksiz dalları eler ve elde edilen budama tasarruf oranını (%) `KaynakKarari` nesnesine yansıtır.

```text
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
   - Ayni agacta Alfa-Beta budama         - Bos YBU / Ameliyathane dusumu
   - Dugum tasarruf orani (%)             - Modul 2 rota aramasina hedef
```

### 1.2. İki Oyunculu Sıfır Toplamlı Oyun Modellemesi

Hastanede kriz anlarında aynı anda sınırlı kaynaklara erişmek isteyen çatışan birimler, bir tarafın kazancının diğer tarafın kaybına eşit olduğu ($U_{\text{MAX}} + U_{\text{MIN}} = 0$) iki oyunculu sıralı (sequential) ve deterministik bir sıfır toplamlı oyun olarak modellenmiştir:

* **MAX Oyuncusu (Acil Vaka Triyaj Masası):** Hayati tehlikesi veya yüksek aciliyet puanı bulunan acil hastaları bekletmeden uygun klinik birime yerleştirmeyi, ana birim doluysa alternatif uygun birime yönlendirmeyi veya kritik cerrahi vakalarda planlı operasyonu erteleyerek klinik fayda skorunu **maksimize** etmeyi hedefler.
* **MIN Oyuncusu (Planlı Operasyon Yönetimi):** Önceden randevusu verilmiş elektif/planlı ameliyatların iptal edilmesini önlemeyi, boş ameliyathane ve yoğun bakım yataklarını planlı operasyonlara tahsis ederek acil birimin kaynak üzerindeki baskısını (MAX skorunu) **minimize** etmeyi hedefler.

#### 5 Bileşenli Oyun Ağacı Problem Formülasyonu

| Problem Bileşeni | Kaynak Paylaşımı Oyun Uzayı Tanımı |
| :--- | :--- |
| Başlangıç Durumu (Initial State) | Kök düğümdür (`adim = 0`, `sira = "MAX"`). Hastanedeki anlık boş kapasiteyi (`HastaneDurumu`), hastanın kanonik `hedef_birim` talebini ve `0-100` arası `aciliyet_puani` değerini taşır. |
| Oyuncular ve Eylemler (Players & Actions) | Sırası gelen oyuncunun (`MAX` veya `MIN`) mevcut kapasiteye göre yapabileceği geçerli tahsis, alternatif yönlendirme, planlı erteleme veya bekleme aksiyonlarıdır (`olasi_hamleleri_getir()`). |
| Geçiş Modeli (Transition Model) | Seçilen hamleye göre `HastaneDurumu.kopyala()` üzerinden bağımsız bir durum kopyası oluşturulur, ilgili kaynak sayacı düşülür ve hamle sırası karşı oyuncuya (`"MAX"` $\leftrightarrow$ `"MIN"`) devredilir. |
| Bitiş Testi (Terminal Test) | Arama ağacında maksimum derinlik sınırına (`derinlik = 4`) ulaşıldığında veya `oyun_bitti_mi()` metodu tüm kritik kaynakların ve bekleyen planlı ameliyatların tükendiğini doğruladığında yaprak düğüme varılır. |
| Fayda Fonksiyonu (Utility / Eval) | Yaprak düğümdeki klinik fayda skorunu hesaplar (`yedek_statik_degerlendir` veya 6. üyenin `statik_degerlendir` fonksiyonu). Acil tahsis pozitif, alternatif yönlendirme ve planlı operasyon erteleme maliyetleri negatif ağırlıkla puanlanır. |

### 1.3. Oyun Ağacı Dallanma Yapısı ve Hamle Üretimi

`OyunDurumu.olasi_hamleleri_getir()` metodu, oyun ağacının kök katmanı (`adim = 0`) ile ileriye dönük öngörü katmanlarını (`adim >= 1`) klinik gerçekliğe uygun biçimde birbirinden ayırır:

* **Kök Düğüm Kararları (`adim = 0`, `MAX`):** Sisteme yeni giren acil hasta için verilecek gerçek zamanlı tahsis kararını belirler. Doğrudan hedef birim doluysa `ALTERNATIF_BIRIMLER` haritası üzerinden eşdeğer klinik birime yönlendirme (`KARDIYOLOJI_YBU` $\leftrightarrow$ `GENEL_YBU`, `NOROLOJI_INME` $\rightarrow$ `GENEL_YBU`, `AMELIYATHANE_1` $\leftrightarrow$ `AMELIYATHANE_2`, `DAHILIYE_SERVISI` $\rightarrow$ `SARI_ALAN`) denenir. Planlı operasyon erteleme hamlesi ise yalnızca ameliyathane taleplerinde (`AMELIYATHANE_1`, `AMELIYATHANE_2`) ve boş salon kalmadığında aktifleşir.
* **İleriye Dönük Öngörü Katmanları (`adim >= 1`, `MIN` ve `MAX`):** İlk tahsis kararının hastanedeki gelecek operasyon yükünü nasıl etkileyeceğini simüle eden *lookahead* ufkudur. Tek derinliklerde (`adim = 1, 3`) Planlı Operasyon Yönetimi (`MIN`) eldeki boş ameliyathane veya YBÜ yatağını planlı ameliyatlara kapatmaya çalışırken; çift derinliklerde (`adim = 2, 4`) Acil Triyaj Masası (`MAX`) olası yeni kritik vakalar için kaynak ayırma senaryolarını değerlendirir.

#### Oyun Katmanlarına Göre Üretilen Hamleler ve Kaynak Etkisi

| Katman / Sıra | Hamle Etiketi (`son_hamle`) | Tetiklenme Koşulu | `HastaneDurumu` Üzerindeki Etkisi |
| :--- | :--- | :--- | :--- |
| `adim = 0` (`MAX`) | `DOGRUDAN_TAHSIS:<BIRIM>` | İstenen birimde yeterli yatak/salon ve cerrahi ekip varsa. | `tahsis_edildi_mi = True`; ilgili birim kaynağı $1$ azaltılır. |
| `adim = 0` (`MAX`) | `ALTERNATIF_TAHSIS:<ALT>` | Hedef birime ait yedek birimde boş kapasite varsa. | `alternatif_mi = True`; yedek birimin kaynağı $1$ azaltılır. |
| `adim = 0` (`MAX`) | `PLANLI_ERTELE:<BIRIM>` | Ameliyathane talebi varsa, salon doluysa ve `planli_ameliyat_sayisi > 0` ise. | `ertelenen_planli += 1`, `planli_ameliyat_sayisi -= 1`; acil ameliyat onaylanır. |
| `adim = 0` (`MAX`) | `REDDET_BEKLET` | Her durumda geçerli pasif seçenek (kapasite yetersiz veya aciliyet düşükse). | `tahsis_edildi_mi = False`, `atanan_birim = None`; kaynak tüketilmez. |
| `adim = 1, 3` (`MIN`) | `PLANLI_AMELIYAT_BASLAT` | `planli_ameliyat_sayisi > 0`, `bos_ameliyathane > 0`, `musait_cerrahi_ekip > 0`. | `planli_ameliyat_sayisi`, `bos_ameliyathane` ve `musait_cerrahi_ekip` $1$ azalır. |
| `adim = 1, 3` (`MIN`) | `PLANLI_YBU_REZERVE` | `planli_ameliyat_sayisi > 0` ve `bos_ybu_yatagi > 0`. | `planli_ameliyat_sayisi` ve `bos_ybu_yatagi` $1$ azalır. |
| `adim = 1, 3` (`MIN`) | `MIN_BEKLE` | Her `MIN` turunda geçerli bekleme hamlesi. | Kapasite değişmeden sıra `MAX` oyuncusuna geçer. |
| `adim = 2, 4` (`MAX`) | `EK_ACIL_YBU` / `EK_ACIL_CERRAHI` / `MAX_BEKLE` | Kalan YBÜ veya ameliyathane + cerrahi ekip kapasitesine göre. | Olası ek acil vaka yükü simüle edilerek kaynak sayaçları güncellenir. |

### 1.4. Minimax Algoritması, Statik Değerlendirme ve Karmaşıklık Analizi

`minimax_hesapla()` fonksiyonu, derinlik öncelikli (DFS) özyinelemeli yapıyla oyun ağacının yaprak düğümlerine kadar iner ve yapraklarda hesaplanan puanları yukarı doğru taşır:

$$\text{Minimax}(s, d) = \begin{cases} \text{Eval}(s), & \text{eğer } d = 0 \text{ veya } \text{OyunBittiMi}(s) \\ \max_{a \in \text{Hamleler}(s)} \text{Minimax}(\text{Sonuc}(s, a), d - 1), & \text{eğer } \text{Sira}(s) = \text{MAX} \\ \min_{a \in \text{Hamleler}(s)} \text{Minimax}(\text{Sonuc}(s, a), d - 1), & \text{eğer } \text{Sira}(s) = \text{MIN} \end{cases}$$

* **Klinik Ağırlıklı Statik Değerlendirme (`yedek_statik_degerlendir`):** Yaprak düğümlerdeki puanlama; hastanın `0-100` arası bulanık aciliyet puanına göre belirlenen klinik risk katsayısı ($w = 1.8$ için $\ge 75$, $w = 1.3$ için $\ge 50$, $w = 1.0$ için $\ge 25$, $w = 0.7$ için $< 25$) üzerinden hesaplanır. Tahsis onaylandığında $+(\text{aciliyet} \times w)$ eklenirken, reddedildiğinde $-(\text{aciliyet} \times w \times 1.3)$ ceza uygulanır. Alternatif birim yönlendirmesi $-10.0$, ertelenen her planlı ameliyat $-35.0$, bekleyen her planlı ameliyat $-6.0$ puan düşürürken; hastanede kalan serbest YBÜ yatağı ($+10.0$), boş ameliyathane ($+12.0$) ve cerrahi ekip ($+8.0$) güvenlik tamponu olarak skora eklenir.
* **6. Üye ($\alpha-\beta$ Budama) Entegrasyonu:** `minimax_hesapla` fonksiyonu dışarıdan değerlendirme fonksiyonu (`degerlendir_fonk`) alacak biçimde parametrik tasarlanmıştır ve ziyaret edilen her düğümde `sayac["dugum_sayisi"]` değerini $1$ artırır. Böylece `modul3_alfabeta.py` dosyası aynı `OyunDurumu` ağacı ve aynı değerlendirme fonksiyonu üzerinde çalışarak `KaynakKarari._hesapla_budama_orani()` metoduyla kesin budama tasarrufunu hesaplayabilir.
* **Zaman ve Bellek Karmaşıklığı:** Ortalama dallanma faktörü $b$ (mevcut hamle uzayında $1 \le b \le 4$) ve arama derinliği $d$ (`derinlik = 4`) olmak üzere; saf Minimax budama yapmadığı için tüm yapraklara inerek $O(b^d)$ zaman karmaşıklığı ve özyineleme yığınında yalnızca aktif yolu tuttuğu için $O(b \cdot d)$ bellek karmaşıklığı sergiler.

### 1.5. Deneysel Test Senaryoları ve Bulgular

Modülün ardışık vaka yükü altındaki karar tutarlılığını ve kapasite sınırlarını doğrulamak amacıyla; başlangıç durumu `bos_ybu_yatagi = 1`, `bos_ameliyathane = 1`, `musait_cerrahi_ekip = 2` ve `planli_ameliyat_sayisi = 3` olan hastanede, `derinlik = 4` ile dört ardışık vaka test edilmiştir:

#### Tablo 3.1 - Ardışık Kriz Senaryosu Minimax Test Sonuçları (`derinlik = 4`)

| Vaka Kodu ve Profili | İstenen Birim | Aciliyet Puanı | Tahsis (`tahsis_edildi_mi`) | Atanan Birim (`atanan_birim`) | Fayda Puanı | Gezilen Düğüm | İşlem Süresi (ms) | Kalan Kapasite (YBÜ / Amel. / Ekip / Planlı) |
| :--- | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: |
| `H-001` (Kritik - Ali Veli) | `kardiyoloji_ybu` | 92.0 | `True` | `KARDIYOLOJI_YBU` | 161.60 | 45 | 0.2404 | 0 / 1 / 2 / 3 |
| `H-002` (Orta - Ayşe Demir) | `DAHILIYE_SERVISI` | 54.0 | `True` | `DAHILIYE_SERVISI` | 66.20 | 31 | 0.1294 | 0 / 1 / 2 / 3 |
| `H-003` (Düşük - Mehmet Kaya) | `YESIL_ALAN` | 18.0 | `True` | `YESIL_ALAN` | 8.60 | 21 | 0.0864 | 0 / 1 / 2 / 3 |
| `H-004` (Ek Kritik Vaka) | `GENEL_YBU` | 88.0 | `False` | `None` | -209.92 | 11 | 0.0709 | 0 / 1 / 2 / 3 |

* **Kanonik ID Dönüşümü ve Kritik Tahsis (`H-001`):** Küçük harfle gelen `kardiyoloji_ybu` girdisi `birim_id_duzenle()` ile `KARDIYOLOJI_YBU` biçimine çevrilmiş; 92.0 aciliyet puanlı kritik vaka için hastanede mevcut olan tek YBÜ yatağı tahsis edilmiş ve 45 düğüm 0.2404 ms içinde taranmıştır.
* **Dinamik Dallanma Daralması (`H-002` ve `H-003`):** İlk vaka sonrasında `bos_ybu_yatagi = 0` olduğu için sonraki aramalarda yoğun bakım rezervasyonu içeren alt dallar otomatik olarak elenmiş; taranan düğüm sayısı önce 31'e, ardından 21'e düşmüştür. Dahiliye Servisi ve Yeşil Alan yoğun bakım yatağı kilitlemediği için bu iki vaka doğrudan onaylanmıştır.
* **Kapasite Sınırı ve Negatif Kaynak Koruması (`H-004`):** Yoğun bakım yatakları tamamen doluyken gelen dördüncü kritik vaka için sistem hem hedef birim (`GENEL_YBU`) hem de alternatif birim (`KARDIYOLOJI_YBU`) kapasitesini denetlemiş; boş yatak bulunmadığı için sayaçları eksi değerlere düşürmeden talebi reddetmiş (`Tahsis: False`, `Atanan: None`) ve 11 düğüm gezerek 0.0709 ms sürede karar üretmiştir.

### 1.6. `modules/modul3_minimax.py` Kod Yapısı ve Fonksiyonların Görevleri

Kod dosyası herhangi bir harici yapay zeka kütüphanesi kullanılmadan, modüler ve test edilebilir biçimde yapılandırılmıştır:

* **Import ve yol koruması:** İşlem süresini mikrosaniye hassasiyetinde ölçmek için `time` modülü kullanılmıştır. Dosya hem proje kök dizininden (`main.py`, `test_senaryolari.py`) hem de doğrudan `modules/modul3_minimax.py` üzerinden tek başına çalıştırıldığında `models.HastaneDurumu` ve `models.KaynakKarari` sınıflarına erişebilsin diye `try / except ImportError` bloğu içinde proje kök klasörü `sys.path` başına eklenmiştir.
* **Birim eşleştirme sabitleri ve `birim_id_duzenle(birim_id)`:** `BIRIM_TAKMA_ADLARI`, `ALTERNATIF_BIRIMLER`, `AMELIYATHANE_BIRIMLERI` ve `YBU_BIRIMLERI` yapılarıyla klinik birimlerin kaynak tüketim kuralları ve yedek birimleri tanımlanmıştır. `birim_id_duzenle()` fonksiyonu Türkçe karakterleri (`ç, ğ, ı, İ, ö, ş, ü`) ASCII karşılıklarına dönüştürerek ve takma adları çözümleyerek Modül 1'deki `HastaneGrafi` düğüm kimlikleriyle tam uyum sağlar.
* **`OyunDurumu` sınıfı (`__init__`, `oyun_bitti_mi`, `_kaynak_musait_mi`, `_kaynak_dus`, `olasi_hamleleri_getir`):** Oyun ağacındaki her bir düğümün durum bilgisini saklar. `_kaynak_musait_mi()` ameliyathaneler için hem salon hem cerrahi ekip varlığını, YBÜ birimleri için yatak varlığını, `KIRMIZI_ALAN` için ekip varlığını kontrol ederken; poliklinik ve gözlem birimlerinin kritik kaynak kilitlememesini sağlar. `olasi_hamleleri_getir()` her yeni çocuk düğümde `HastaneDurumu.kopyala()` çağırarak kardeş dallar arasında referans bozulmasını önler.
* **`yedek_statik_degerlendir(durum)`:** Modül tek başına test edildiğinde veya 6. üyenin fonksiyonu henüz bağlanmadığında yaprak düğümleri sıfır toplamlı mantıkla puanlar.
* **`minimax_hesapla(durum, derinlik, maximizing_mi, degerlendir_fonk=None, sayac=None)`:** Saf Minimax özyinelemesini yürütür; `maximizing_mi=True` iken en yüksek puanlı çocuk düğümü, `False` iken en düşük puanlı çocuk düğümü seçer ve `sayac["dugum_sayisi"]` üzerinden toplam ziyaret edilen düğüm sayısını kaydeder.
* **`kaynak_tahsis_et(hastane_durumu, aciliyet_puani, hedef_birim, derinlik=4)`:** `SistemOrtak.vaka_analiz_et()` çağrı imzasıyla uyumlu giriş noktasıdır. Kök `OyunDurumu` nesnesini oluşturup `minimax_hesapla()` sonucuna göre onaylanan vakalarda gerçek `HastaneDurumu` sayaçlarını günceller ve standart `KaynakKarari` nesnesi döndürür.
