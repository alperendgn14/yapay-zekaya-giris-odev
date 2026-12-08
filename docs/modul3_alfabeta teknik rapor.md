# Modül 3 - Teknik Rapor (Alfa-Beta Budama & Statik Değerlendirme)

Ders: ISE 315 - Yapay Zekaya Giriş  
Konu: Akıllı Hastane ve Otonom Acil Müdahale Sistemi (Modül 3: Alfa-Beta Budama, Statik Değerlendirme ve Performans Analizi)  
Hazırlayan: Yavuz Selim Erim (6. Üye - Alfa-Beta Budama & Statik Değerlendirme Sorumlusu)  
Kod: modul3_alfabeta.py
Çekirdek Ağaç Entegrasyonu: modul3_minimax.py

## 2. Teknik Rapor - Modül 3 (Alfa-Beta Budama)

### 2.1. Modülün Amacı ve Sistem Akışındaki Yeri

Acil servise başvuran hastalar için 5. üye tarafından kurulan iki oyunculu sıfır toplamlı oyun ağacı (`OyunDurumu`), derinlik sınırına ($d=4$) kadar budamasız tarandığında dallanma faktörüne bağlı olarak yüksek düğüm ziyaret maliyetine yol açmaktadır. `modules/modul3_alfabeta.py` modülü, aynı oyun ağacı ve aynı kaynak kısıtları üzerinde **Alfa-Beta Budama ($\alpha-\beta$ Pruning)** ve nihai **Statik Değerlendirme Fonksiyonunu** (`statik_degerlendir`) çalıştırarak optimal karar kalitesinden ödün vermeden arama uzayını daraltır.

Sistem akışında `SistemOrtak.vaka_analiz_et(hasta)` çağrısıyla tetiklenen nihai `kaynak_tahsis_et()` giriş noktası bu modül üzerinden çalışır; hem standart Minimax hem de Alfa-Beta düğüm sayılarını hesaplayarak budama tasarruf oranını (%) `KaynakKarari` veri modeline aktarır.

- **Girdi (`modul3_minimax.py`):** `OyunDurumu` kök ağacı ve kıyaslama için `minimax_hesapla()` düğüm sayısı.
- **Adım 1 (`statik_degerlendir()`):** Yaprak düğümlerde klinik fayda skorlaması hesaplanır.
- **Adım 2 (`alfabeta_hesapla()`):** $\beta \le \alpha$ kesmesi ve geride taranmamış kardeş dal kontrolü (`kalan_dal > 0`) ile gereksiz dallar budanır.
- **Adım 3 (`kaynak_tahsis_et()`):** Gerçek `HastaneDurumu` kapasitesi güncellenir ve `KaynakKarari` nesnesi Modül 2 rota aramasına aktarılır.
- **Çıktı Analizi (`performans_analizi_yap()`):** Düğüm tasarruf oranı (%) ve milisaniye (ms) cinsinden süre kıyaslaması üretilir.

### 2.2. Statik Değerlendirme Fonksiyonu (`statik_degerlendir`)

Oyun ağacında derinlik sınırına ($d \le 0$) veya kaynakların tamamen tükendiği yaprak düğümlere (`oyun_bitti_mi() == True`) ulaşıldığında mevcut hastane durumunun sıfır toplamlı klinik fayda skorunu hesaplamak için 4 bileşenli sezgisel (heuristic) değerlendirme fonksiyonu tasarlanmıştır:

$$\text{Eval}(s) = S_{\text{tahsis}}(s) - C_{\text{alternatif}}(s) - C_{\text{planlı}}(s) + R_{\text{rezerv}}(s)$$

1. **Acil Vaka Öncelik Katsayısı ve Tahsis Puanı ($S_{\text{tahsis}}$):** Hastanın `0-100` arası bulanık aciliyet puanına göre klinik risk ağırlığı ($w = 2.0$ için $\ge 80$, $w = 1.4$ için $\ge 55$, $w = 1.0$ için $\ge 30$, $w = 0.6$ için $< 30$) atanır. Vaka kabul edilirse $+(\text{aciliyet} \times w)$ puan eklenir; reddedilirse aciliyetle orantılı $-(\text{aciliyet} \times w \times 1.35)$ ceza uygulanır.
2. **Alternatif Birim Yönlendirme Cezası ($C_{\text{alternatif}}$):** Acil vaka kendi ana birimi dolu olduğunda ayrı kaynak havuzuna sahip yedek birime yönlendirilirse (`alternatif_mi == True`, örn. `KIRMIZI_ALAN` veya `DAHILIYE_SERVISI`), birim transfer ve uyum maliyeti olarak `-12.0` puan düşülür.
3. **Planlı Operasyon Koruma Cezası ($C_{\text{planlı}}$):** `MIN` oyuncusunun çıkarlarını korumak amacıyla, acil müdahale uğruna iptal edilen her planlı ameliyat için `-65.0` puan; sistemde bekleyen her planlı ameliyat yükü için ise `-6.0` puan ceza uygulanır. Böylece sistem yalnızca kritik risk bedeli bu cezayı aştığında ve cerrahi ekip müsait olduğunda planlı ameliyat erteleme hamlesini seçer.
4. **Kritik Kaynak Rezervi ve İleri Katman Öngörü Bonusu ($R_{\text{rezerv}}$):** Gelecekteki olası kritik başvurulara yanıt verebilmek amacıyla hastanede elde tutulan her serbest YBÜ yatağı `+10.0`, boş ameliyathane `+12.0` ve müsait cerrahi ekip `+8.0` puan güvenlik tamponu olarak skora eklenir. Ayrıca ileri derinlik katmanlarında (`adim >= 2`) karşılanabilen ek acil vakalar için `+28.0`, kaçırılan vakalar için `-12.0` puan öngörü dengesi uygulanır.

#### Statik Değerlendirme Bileşenleri ve Ağırlık Tablosu

| Değerlendirme Bileşeni | Durum / Koşul | Skor Etkisi | Klinik ve Oyun Kuramsal Gerekçe |
| :--- | :--- | :---: | :--- |
| Doğrudan Tahsis Kazancı | `tahsis_edildi_mi == True` ve `alternatif_mi == False` | $+\text{aciliyet} \times w$ | Acil hastanın kendi uzmanlık birimine bekletilmeden yerleştirilmesi (`MAX` hedefi). |
| Alternatif Birim Cezası | `tahsis_edildi_mi == True` ve `alternatif_mi == True` | $-12.0$ | Ana birim boşken yedek havuzun gereksiz işgal edilmesini önleme. |
| Vaka Reddetme Cezası | `tahsis_edildi_mi == False` | $-\text{aciliyet} \times w \times 1.35$ | Yüksek aciliyetli hastanın reddedilmesini ağır biçimde cezalandırma. |
| Planlı Ameliyat İptali | `ertelenen_planli > 0` | $-65.0 \times \text{ertelenen}$ | Elektif/planlı operasyonların yalnızca kritik durumlarda ertelenmesi (`MIN` hedefi). |
| Bekleyen Planlı Yük | `planli_ameliyat_sayisi > 0` | $-6.0 \times \text{bekleyen}$ | Hastane üzerindeki birikmiş operasyon yükünü dengeleme. |
| İleri Katman Acil Öngörüsü | `ek_acil_karsilanan` / `ek_acil_kacirilan` | $+28.0$ / $-12.0$ | Derinlik $d \ge 2$ katmanlarında gelecek kritik vaka kapasitesini koruma. |
| Kritik Kapasite Rezervi | Kalan YBÜ / Ameliyathane / Cerrahi Ekip | $+10.0$ / $+12.0$ / $+8.0$ | Sonraki acil vakalar için güvenlik rezervi bırakma. |

### 2.3. Alfa-Beta Budama Prosedürü ve Karmaşıklık Analizi

`alfabeta_hesapla()` fonksiyonu, Minimax araması sırasında iki sınır parametresi tutarak sonucu etkilemeyeceği matematiksel olarak kesinleşen dalları taramadan eler:

- $\alpha$ (**Alfa**): `MAX` oyuncusunun kök düğümden itibaren şu ana kadar garanti altına aldığı **en yüksek** puan alt sınırıdır (başlangıçta $-\infty$).
- $\beta$ (**Beta**): `MIN` oyuncusunun kök düğümden itibaren şu ana kadar kabul etmeye razı olduğu **en düşük** puan üst sınırıdır (başlangıçta $+\infty$).

$$\text{AlphaBeta}(s, d, \alpha, \beta) = \begin{cases} \text{Eval}(s), & \text{eğer } d \le 0 \text{ veya } \text{OyunBittiMi}(s) \\ \max_{a} \text{AlphaBeta}(\text{Sonuc}(s, a), d-1, \alpha, \beta) \quad (\beta \le \alpha \text{ ise kes}), & \text{eğer } \text{Sira}(s) = \text{MAX} \\ \min_{a} \text{AlphaBeta}(\text{Sonuc}(s, a), d-1, \alpha, \beta) \quad (\beta \le \alpha \text{ ise kes}), & \text{eğer } \text{Sira}(s) = \text{MIN} \end{cases}$$

- **Beta Kesmesi (`MAX` Düğümünde):** `MAX` oyuncusu bir çocuk düğümde $\alpha \ge \beta$ değerine ulaştığında, bir üst katmandaki `MIN` oyuncusu zaten daha düşük puanlı başka bir dala sahip olduğu için bu düğüme asla izin vermeyecektir. Döngü `break` ile sonlandırılır ve yalnızca geride taranmamış kardeş dal varsa (`kalan_dal > 0`) budama sayacı artırılır.
- **Alfa Kesmesi (`MIN` Düğümünde):** `MIN` oyuncusu bir çocuk düğümde $\beta \le \alpha$ değerine ulaştığında, bir üst katmandaki `MAX` oyuncusu zaten daha yüksek puanlı bir yolu garantilemiş durumdadır. Kalan kardeş dallar `break` ile budanır.
- **Zaman ve Bellek Karmaşıklığı:** Dallanma faktörü $b$ ve derinlik sınırı $d$ (`derinlik = 4`) olmak üzere; en kötü durumda (hamleler en kötü sırayla gelirse) $O(b^d)$, optimal hamle sıralamasında ise arama derinliğini etkin olarak yarıya indirerek $O(b^{d/2})$ zaman karmaşıklığına ulaşır. Bellek karmaşıklığı özyineleme yığınında yalnızca aktif dalı tuttuğu için $O(b \cdot d)$ seviyesindedir.

### 2.4. Deneysel Test Senaryoları ve Minimax vs. Alfa-Beta Karşılaştırması

Aynı başlangıç hastane kapasitesi (`bos_ybu_yatagi = 2`, `bos_ameliyathane = 1`, `musait_cerrahi_ekip = 2`, `planli_ameliyat_sayisi = 3`) ve derinlik sınırı (`derinlik = 4`) altında dört farklı klinik profil için saf Minimax ve Alfa-Beta budama algoritmaları karşılaştırılmıştır:

#### Tablo 3.2 - Tekil Vaka Profillerinde Minimax ve Alfa-Beta Performans Kıyaslaması (`derinlik = 4`)

| Test Vakası | Aciliyet Puanı | Hedef Birim | Minimax / Alfa-Beta Skoru | Minimax Düğüm | Alfa-Beta Düğüm | Budanan Düğüm | Düğüm Tasarrufu |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `Vaka-1` (Akut Miyokard İnfarktüsü) | 92.0 | `KARDIYOLOJI_YBU` | `246.0 / 246.0` | 80 | 34 | 46 | **%57.50** |
| `Vaka-2` (Acil İç Kanama - Cerrahi) | 96.0 | `AMELIYATHANE_1` | `254.0 / 254.0` | 60 | 25 | 35 | **%58.33** |
| `Vaka-3` (Orta Riskli Enfeksiyon) | 58.0 | `DAHILIYE_SERVISI` | `153.2 / 153.2` | 94 | 40 | 54 | **%57.45** |
| `Vaka-4` (Düşük Riskli Poliklinik) | 20.0 | `YESIL_ALAN` | `84.0 / 84.0` | 63 | 32 | 31 | **%49.21** |

#### Tablo 3.3 - Ardışık Kriz Simülasyonu (`kaynak_tahsis_et` Entegrasyon Testi)

Başlangıç kapasitesi `bos_ybu_yatagi = 1`, `bos_ameliyathane = 1`, `musait_cerrahi_ekip = 2`, `planli_ameliyat_sayisi = 3` iken ardışık gelen 4 kritik vaka test edilmiştir:

| Vaka Kodu ve Profili | İstenen Birim | Aciliyet Puanı | Tahsis (`tahsis_edildi_mi`) | Atanan Birim (`atanan_birim`) | Düğüm (MM $\rightarrow$ AB) | Budama Tasarrufu |
| :--- | :--- | :---: | :---: | :--- | :---: | :---: |
| `H-001` (Kritik - Kardiyoloji) | `kardiyoloji_ybu` | 92.0 | `True` | `KARDIYOLOJI_YBU` | $45 \rightarrow 19$ | **%57.78** |
| `H-002` (Kritik - İkinci YBÜ Talebi) | `KARDIYOLOJI_YBU` | 89.0 | `True` | `KIRMIZI_ALAN` | $33 \rightarrow 17$ | **%48.48** |
| `H-003` (Kritik - Üçüncü YBÜ Talebi) | `GENEL_YBU` | 85.0 | `True` | `KIRMIZI_ALAN` | $19 \rightarrow 12$ | **%36.84** |
| `H-004` (Kritik - Acil Ameliyat) | `AMELIYATHANE_1` | 95.0 | `False` | `None` | $7 \rightarrow 7$ | **%0.00** |

- **Optimalite Garantisi:** Tablo 3.2'deki tüm vakalarda Minimax ve Alfa-Beta algoritmaları **birebir aynı fayda skorunu** (`246.0`, `254.0`, `153.2`, `84.0`) üretmiştir. Bu sonuç, Alfa-Beta budamanın karar kalitesini bozmayan tam (exact) bir optimizasyon olduğunu doğrulamaktadır.
- **Arama Uzayı Tasarrufu:** Tekil vaka senaryolarında ziyaret edilen düğüm sayısı **%49.21 ile %58.33** arasında azalmış, ortalama **%55.62** düğüm tasarrufu elde edilmiştir.
- **Ayrı Yedek Havuz ve Kapasite Daralması:** Ardışık kriz testinde `H-001` sonrasında `bos_ybu_yatagi = 0` olmasına rağmen `H-002` ve `H-003` vakaları ayrı kaynak havuzuna sahip alternatif birim (`KIRMIZI_ALAN`) üzerinden ekip kapasitesi kullanılarak kabul edilmiş; `H-004` vakasında ise cerrahi ekip tamamen tükendiği için ameliyathane salonu boş olmasına rağmen tahsis güvenli biçimde reddedilmiştir (`None`).

### 2.5. `modules/modul3_alfabeta.py` Kod Yapısı ve Fonksiyonların Görevleri

Modül harici yapay zeka kütüphanesi kullanmadan, `modul3_minimax.py` ve `models.py` bileşenleriyle tam uyumlu biçimde yapılandırılmıştır:

- **Import ve Yol Koruması:** Süre ölçümleri için `time` modülü kullanılmıştır. Hem proje kök dizininden (`main.py`, `ortak.py`, `test_senaryolari.py`) hem de `modules/` alt klasöründen tek başına çalıştırıldığında `models` ve `modules.modul3_minimax` modüllerine erişebilmesi için `try / except ImportError` bloğu ile proje kök dizini `sys.path` listesine eklenmiştir.
- **`statik_degerlendir(durum)`:** `OyunDurumu` yaprak düğümlerinde aciliyet katsayısı, doğrudan/alternatif tahsis durumu, ertelenen/bekleyen planlı ameliyat yükü, ileri katman acil vaka öngörüsü ve kalan kritik kaynak rezervlerini birleştirerek sıfır toplamlı klinik fayda puanını döndürür.
- **`alfabeta_hesapla(durum, derinlik, alfa, beta, maximizing_mi, degerlendir_fonk=None, sayac=None)`:** `OyunDurumu` üzerinde `derinlik <= 0` ve `durum.sira` tutarlılık kontrollerini yaparak $\alpha$ ve $\beta$ sınırlarını günceller; `beta <= alfa` koşulunda geride kalan kardeş dal varsa (`kalan_dal > 0`) erken kesme uygulayarak `sayac["dugum_sayisi"]` ve `sayac["budanan_dal"]` istatistiklerini kaydeder.
- **`kaynak_tahsis_et(hastane_durumu, aciliyet_puani, hedef_birim, derinlik=4)`:** `SistemOrtak.vaka_analiz_et()` entegrasyon arayüzüdür. Aynı kök düğüm üzerinde hem `minimax_hesapla()` hem `alfabeta_hesapla()` çalıştırır; onaylanan vakalarda gerçek `HastaneDurumu` sayaçlarını günceller ve Minimax/Alfa-Beta düğüm sayılarını içeren `KaynakKarari` nesnesini döndürür.
- **`performans_analizi_yap(hastane_durumu, aciliyet_puani, hedef_birim, derinlik=4)`:** Teknik rapor ve sunum kıyaslamaları için her iki algoritmanın fayda skorunu, gezilen düğüm sayısını, budanan dal adedini, tasarruf yüzdesini ve milisaniye cinsinden çalışma sürelerini sözlük (`dict`) yapısında üretir.
