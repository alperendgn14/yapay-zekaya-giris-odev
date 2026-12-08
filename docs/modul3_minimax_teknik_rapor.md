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

### 1.2. İki Oyunculu Sıfır Toplamlı Oyun Modellemesi

Hastanede kriz anlarında aynı anda sınırlı kaynaklara erişmek isteyen çatışan birimler, bir tarafın kazancının diğer tarafın kaybına eşit olduğu ($U_{\text{MAX}} + U_{\text{MIN}} = 0$) iki oyunculu sıralı (sequential) ve deterministik bir sıfır toplamlı oyun olarak modellenmiştir:

* **MAX Oyuncusu (Acil Vaka Triyaj Masası):** Hayati tehlikesi veya yüksek aciliyet puanı bulunan acil hastaları bekletmeden uygun klinik birime yerleştirmeyi, ana kaynak havuzu doluysa ayrı bir kaynak havuzuna bağlı alternatif birime yönlendirmeyi veya yalnızca kritik cerrahi vakalarda müsait ekip varsa planlı operasyonu erteleyerek klinik fayda skorunu **maksimize** etmeyi hedefler.
* **MIN Oyuncusu (Planlı Operasyon Yönetimi):** Önceden randevusu verilmiş elektif/planlı ameliyatların iptal edilmesini önlemeyi, boş ameliyathane ve yoğun bakım yataklarını planlı operasyonlara tahsis ederek acil birimin kaynak üzerindeki baskısını (MAX skorunu) **minimize** etmeyi hedefler.

#### Tablo 3.1 - 5 Bileşenli Oyun Ağacı Problem Formülasyonu

| Problem Bileşeni | Kaynak Paylaşımı Oyun Uzayı Tanımı |
| :--- | :--- |
| Başlangıç Durumu (Initial State) | Kök düğümdür (`adim = 0`, `sira = "MAX"`). Hastanedeki anlık boş kapasiteyi (`HastaneDurumu`), hastanın kanonik `hedef_birim` talebini ve `0-100` arası `aciliyet_puani` değerini taşır. |
| Oyuncular ve Eylemler (Players & Actions) | Sırası gelen oyuncunun (`MAX` veya `MIN`) mevcut kapasiteye göre yapabileceği geçerli tahsis, ayrı kaynak havuzuna alternatif yönlendirme, kritik vakada planlı erteleme veya bekleme aksiyonlarıdır (`olasi_hamleleri_getir()`). |
| Geçiş Modeli (Transition Model) | Seçilen hamleye göre `HastaneDurumu.kopyala()` üzerinden bağımsız bir durum kopyası oluşturulur, ilgili kaynak sayacı düşülür ve hamle sırası karşı oyuncuya (`"MAX"` $\leftrightarrow$ `"MIN"`) devredilir. |
| Bitiş Testi (Terminal Test) | Arama ağacında maksimum derinlik sınırına (`derinlik <= 0`) ulaşıldığında veya `oyun_bitti_mi()` metodu tüm kritik kaynakların ve bekleyen planlı ameliyatların tükendiğini doğruladığında yaprak düğüme varılır. |
| Fayda Fonksiyonu (Utility / Eval) | Yaprak düğümdeki klinik fayda skorunu hesaplar (`yedek_statik_degerlendir` veya 6. üyenin `statik_degerlendir` fonksiyonu). Acil tahsis ve ileri derinlikte karşılanan ek acil vakalar pozitif; alternatif yönlendirme, kaçırılan ek acil vaka ve planlı operasyon erteleme maliyetleri negatif ağırlıkla puanlanır. |

### 1.3. Oyun Ağacı Dallanma Yapısı ve Bağımsız Kaynak Havuzları

`OyunDurumu.olasi_hamleleri_getir()` metodu, oyun ağacının kök katmanı (`adim = 0`) ile ileriye dönük öngörü katmanlarını (`adim >= 1`) klinik gerçekliğe ve bağımsız kaynak havuzlarına uygun biçimde birbirinden ayırır:

* **Bağımsız Kaynak Havuzları ile Alternatif Yönlendirme:** Yoğun bakım birimlerinin tamamı (`KARDIYOLOJI_YBU`, `GENEL_YBU`, `NOROLOJI_INME`) ortak `bos_ybu_yatagi` havuzuna, ameliyathaneler (`AMELIYATHANE_1`, `AMELIYATHANE_2`) ise ortak `bos_ameliyathane` havuzuna bağlıdır. Ana havuz dolduğunda (`not ana_musait`) aynı dolu sayaca bakan bir birime yönlendirme yapılmaz; bunun yerine ayrı bir kaynak havuzuna bağlı yedek birimlere geçiş yapılır (`KARDIYOLOJI_YBU`, `GENEL_YBU`, `AMELIYATHANE_1`, `AMELIYATHANE_2` $\rightarrow$ `KIRMIZI_ALAN` ekip/monitör havuzu; `NOROLOJI_INME` $\rightarrow$ `DAHILIYE_SERVISI` servis yatak havuzu; `DAHILIYE_SERVISI` $\rightarrow$ `SARI_ALAN`).
* **Kritik Eşik ve Cerrahi Ekip Korumalı Planlı Erteleme:** `PLANLI_ERTELE` hamlesi yalnızca ameliyathane taleplerinde, salon doluyken (`bos_ameliyathane <= 0`), **müsait cerrahi ekip varken** (`musait_cerrahi_ekip > 0`), bekleyen planlı ameliyat bulunduğunda (`planli_ameliyat_sayisi > 0`) ve vaka **kritik eşiğin üzerindeyse** (`aciliyet_puani >= 75.0`) aktifleşir. Böylece sıfır cerrahi ekiple ameliyathane onayı verilmesi ve düşük aciliyetli vakaların planlı operasyonları iptal etmesi engellenir.
* **İleriye Dönük Öngörü Katmanları (`adim >= 1`, `MIN` ve `MAX`):** İlk tahsis kararının hastanedeki gelecek operasyon yükünü nasıl etkileyeceğini simüle eden *lookahead* ufkudur. Tek derinliklerde (`adim = 1, 3`) Planlı Operasyon Yönetimi (`MIN`) eldeki boş ameliyathane veya YBÜ yatağını planlı ameliyatlara kapatmaya çalışırken; çift derinliklerde (`adim = 2, 4`) Acil Triyaj Masası (`MAX`) gelecek olası kritik vakaları karşılama (`ek_acil_karsilanan`) veya kapasite yetersizliğinden kaçırma (`ek_acil_kacirilan`) durumlarını simüle eder.

#### Tablo 3.2 - Oyun Katmanlarına Göre Üretilen Hamleler ve Kaynak Etkisi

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

### 1.4. Minimax Algoritması, Statik Değerlendirme ve Karmaşıklık Analizi

`minimax_hesapla()` fonksiyonu, `derinlik <= 0` sınır kontrolü ve `durum.sira` tutarlılık doğrulamasıyla derinlik öncelikli (DFS) özyinelemeli aramayı yürütür:

$$\text{Minimax}(s, d) = \begin{cases} \text{Eval}(s), & \text{eğer } d \le 0 \text{ veya } \text{OyunBittiMi}(s) \\ \max_{a \in \text{Hamleler}(s)} \text{Minimax}(\text{Sonuc}(s, a), d - 1), & \text{eğer } \text{Sira}(s) = \text{MAX} \\ \min_{a \in \text{Hamleler}(s)} \text{Minimax}(\text{Sonuc}(s, a), d - 1), & \text{eğer } \text{Sira}(s) = \text{MIN} \end{cases}$$

* **Klinik Ağırlıklı Statik Değerlendirme (`yedek_statik_degerlendir`):** Yaprak düğümlerdeki puanlama; hastanın `0-100` arası bulanık aciliyet puanına göre belirlenen klinik risk katsayısı ($w = 1.8$ için $\ge 75$, $w = 1.3$ için $\ge 50$, $w = 1.0$ için $\ge 25$, $w = 0.7$ için $< 25$) üzerinden hesaplanır. Tahsis onaylandığında $+(\text{aciliyet} \times w)$ eklenirken, reddedildiğinde $-(\text{aciliyet} \times w \times 1.3)$ ceza uygulanır. Alternatif havuza yönlendirme $-12.0$, ertelenen her planlı ameliyat $-65.0$, bekleyen her planlı ameliyat $-6.0$ puan düşürür. İleri derinliklerde (`adim >= 2`) gelecek kritik vakaların karşılanması $+28.0 \times \text{ek\_acil\_karsilanan}$ ile ödüllendirilirken, kapasite yetersizliğinden kaçırılan vakalar $-12.0 \times \text{ek\_acil\_kacirilan}$ ile cezalandırılır. Kalan serbest YBÜ yatağı ($+10.0$), boş ameliyathane ($+12.0$) ve cerrahi ekip ($+8.0$) güvenlik tamponu olarak skora eklenir.
* **6. Üye ($\alpha-\beta$ Budama) Entegrasyonu:** `minimax_hesapla` fonksiyonu dışarıdan değerlendirme fonksiyonu (`degerlendir_fonk`) alacak biçimde parametrik tasarlanmıştır ve ziyaret edilen her düğümde `sayac["dugum_sayisi"]` değerini $1$ artırır. Böylece `modul3_alfabeta.py` dosyası aynı `OyunDurumu` ağacı ve aynı değerlendirme fonksiyonu üzerinde çalışarak `KaynakKarari._hesapla_budama_orani()` metoduyla kesin budama tasarrufunu hesaplayabilir.
* **Zaman ve Bellek Karmaşıklığı:** Ortalama dallanma faktörü $b$ (mevcut hamle uzayında $1 \le b \le 4$) ve arama derinliği $d$ (`derinlik = 4`) olmak üzere; saf Minimax budama yapmadığı için tüm yapraklara inerek $O(b^d)$ zaman karmaşıklığı ve özyineleme yığınında yalnızca aktif yolu tuttuğu için $O(b \cdot d)$ bellek karmaşıklığı sergiler.

### 1.5. Deneysel Test Senaryoları ve Sınır Durum Doğrulamaları

Modülün ardışık vaka yükü, ayrı yedek havuz kullanımı, sıfır ekip sınır durumu ve derinlik duyarlılığı `derinlik = 4` parametresiyle doğrulanmıştır:

#### Tablo 3.3 - Ardışık Kriz Senaryosu Minimax Test Sonuçları (`HastaneDurumu(1, 1, 2, 3)`, `derinlik = 4`)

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

### 1.6. `modules/modul3_minimax.py` Kod Yapısı ve Fonksiyonların Görevleri

Kod dosyası herhangi bir harici yapay zeka kütüphanesi kullanılmadan, modüler ve test edilebilir biçimde yapılandırılmıştır:

* **Import ve yol koruması:** İşlem süresini mikrosaniye hassasiyetinde ölçmek için `time` modülü kullanılmıştır. Dosya hem proje kök dizininden (`main.py`, `test_senaryolari.py`) hem de doğrudan `modules/modul3_minimax.py` üzerinden tek başına çalıştırıldığında `models.HastaneDurumu` ve `models.KaynakKarari` sınıflarına erişebilsin diye `try / except ImportError` bloğu içinde proje kök klasörü `sys.path` başına eklenmiştir.
* **Birim eşleştirme sabitleri ve `birim_id_duzenle(birim_id)`:** `BIRIM_TAKMA_ADLARI`, `ALTERNATIF_BIRIMLER`, `AMELIYATHANE_BIRIMLERI`, `YBU_BIRIMLERI` ve `KRITIK_ACILIYET_ESIGI = 75.0` sabitleriyle klinik birimlerin kaynak tüketim kuralları, ayrı yedek havuzları ve kritik erteleme sınırı tanımlanmıştır. `birim_id_duzenle()` fonksiyonu Türkçe karakterleri (`ç, ğ, ı, İ, ö, ş, ü`) ASCII karşılıklarına dönüştürerek ve takma adları çözümleyerek Modül 1'deki `HastaneGrafi` düğüm kimlikleriyle tam uyum sağlar.
* **`OyunDurumu` sınıfı (`__init__`, `oyun_bitti_mi`, `_kaynak_musait_mi`, `_kaynak_dus`, `olasi_hamleleri_getir`):** Oyun ağacındaki her bir düğümün durum bilgisini ve ileri derinlik sayaçlarını (`ek_acil_karsilanan`, `ek_acil_kacirilan`) saklar. `__init__` içinde `sira` geçerliliği denetlenir, `_kaynak_musait_mi()` ameliyathaneler için hem salon hem cerrahi ekip varlığını, YBÜ birimleri için yatak varlığını, `KIRMIZI_ALAN` için ekip varlığını kontrol ederken; poliklinik ve gözlem birimlerinin kritik kaynak kilitlememesini sağlar. `olasi_hamleleri_getir()` her yeni çocuk düğümde `HastaneDurumu.kopyala()` çağırarak kardeş dallar arasında referans bozulmasını önler.
* **`yedek_statik_degerlendir(durum)`:** Modül tek başına test edildiğinde veya 6. üyenin fonksiyonu henüz bağlanmadığında yaprak düğümleri klinik aciliyet ağırlığı, alternatif havuz maliyeti (`-12.0`), planlı operasyon erteleme cezası (`-65.0`), ileri derinlik acil vaka karşılama ödülü (`+28.0`) ve serbest kapasite tamponu üzerinden puanlar.
* **`minimax_hesapla(durum, derinlik, maximizing_mi=None, degerlendir_fonk=None, sayac=None)`:** `derinlik <= 0` ve `durum.sira` tutarlılık kontrolleriyle saf Minimax özyinelemesini yürütür; `maximizing_mi=True` iken en yüksek puanlı çocuk düğümü, `False` iken en düşük puanlı çocuk düğümü seçer ve `sayac["dugum_sayisi"]` üzerinden toplam ziyaret edilen düğüm sayısını kaydeder.
* **`kaynak_tahsis_et(hastane_durumu, aciliyet_puani, hedef_birim, derinlik=4)`:** `SistemOrtak.vaka_analiz_et()` çağrı imzasıyla uyumlu giriş noktasıdır. Kök `OyunDurumu` nesnesini oluşturup `minimax_hesapla()` sonucuna göre onaylanan vakalarda gerçek `HastaneDurumu` sayaçlarını günceller ve standart `KaynakKarari` nesnesi döndürür.

