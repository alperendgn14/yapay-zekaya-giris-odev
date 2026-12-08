# Modül 1 - Teknik Rapor

Ders: ISE 315 - Yapay Zekaya Giriş
Konu: Akıllı Hastane ve Otonom Acil Müdahale Sistemi (Modül 1: Ajan Mimarisi, PEAS ve Durum Uzayı)
Hazırlayan: Metehan Şahin (2. Üye - Ajan ve Durum Uzayı Modelleme)
Öğrenci No: B251200353
Kod: [modules/modul1_ajan.py](../modules/modul1_ajan.py)
Ek Şema ve Tablolar: [docs/modul1_peas_ve_graf_tasarimi.md](modul1_peas_ve_graf_tasarimi.md)

## 1. Teknik Rapor - Modül 1

### 1.1. Sistem Mimarisi ve Alt Ajanlar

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

### 1.2. PEAS Analizi ve Gerekçeleri

PEAS tablolarında yer alan canlı hasta monitörü, LiDAR, RFID ve fiziksel sedye/robot hareketleri akıllı hastane mimarisinin kavramsal bileşenleridir. Çalışan Python prototipinde ise bu algılayıcılar ve fiziksel hareketler örnek `Hasta` / `HastaneDurumu` verileri ve güncellenen graf maliyetleri üzerinden simüle edilmektedir.

#### Tablo 1.1 - Bütünleşik Sistem Özeti (`sistem_genel_peas_getir`)

| Bileşen | Tanım | Seçim Gerekçesi |
| :--- | :--- | :--- |
| P (Performans Ölçütü) | Kritik hastaları doğru birime en kısa sürede ve yüksek doğrulukla ulaştırmak, kısıtlı yatak/ameliyathane kullanımında faydayı artırmak ve verilen kararları açıklanabilir üretmek. | Acilde vakayı geciktirmek ya da yanlış servise yollamak büyük risk taşır. Başarıyı sadece hızla değil doğruluk ve açıklanabilirlikle birlikte ölçmek gerekir. |
| E (Ortam) | Acil servis, 3 katlı ve 2 bloklu hastane yerleşkesi, anlık boş yatak ve ekip kapasitesi, hastaların vital/tahlil verileri ve koridor trafiği. | Kararları hem tıbbi bulgular hem boş yatak/ekip durumu hem de bina içi fiziksel trafik etkilediği için ortam bu üç katmanı kapsar. |
| A (Eyleyiciler) | Ön tanı ve triyaj etiketi atama, yatak/ameliyathane tahsis kararı verme, planlı operasyonu koruma ya da erteleme, transfer robotu için rota çıkarma. | Sistem dışarıyı sadece uyarı basarak değil, klinik yönlendirme, kaynak ayırma ve robot hareketi başlatarak etkiler. |
| S (Sensörler) | Simülasyonda: `Hasta` ve `HastaneDurumu` nesne alanları, `HastaneGrafi` düğüm/maliyet verileri. (Kavramsal donanım karşılığı: vital monitörler, laboratuvar sistemleri, kaynak doluluk ekranları, konum/engel sensörleri ve asansör durum sinyali.) | Doğru karar verebilmek için hasta cihazlarından, hastane kaynak sisteminden ve koridor algılayıcılarından aynı anda veri gelmelidir. |

#### Tablo 1.2 - Akıllı Triyaj ve Klinik Karar Ajanı (Model + Fayda Tabanlı Hibrit)

| Bileşen | Tanım | Seçim Gerekçesi |
| :--- | :--- | :--- |
| P (Performans Ölçütü) | Kritik vakaları (kırmızı alan) kaçırmadan yakalama, ön tanıların tahlillerle tutarlı olması, 0-100 bulanık puanın gerçek riske uyması ve adım adım gerekçe üretebilme. | Ağır hastayı düşük riskli diye yeşil alana almak en tehlikeli hatadır. Doktorun güvenmesi için kararın gerekçesi de görünmelidir. |
| E (Ortam) | Acil triyaj masası; hastanın vital bulguları, tahlil sonuçları, tıbbi kurallar ve keskin sınırı olmayan semptom aralıkları (`Hasta`, `CikarimSonucu`, `BulanikSonuc`). | 37.9 ile 38.1 derece ateş arasında keskin bir sınır yoktur. Ortam hem kesin IF-THEN kuralları hem bulanık aralıklar içerir. |
| A (Eyleyiciler) | Ön tanı listesi çıkarma, risk seviyesi (`düşük/orta/yüksek/kritik`) belirleme, hedef klinik birim seçme ve neden-sonuç açıklama izi oluşturma. | Bu ajan fiziksel taşıma yapmaz; sonraki adımları tetikleyecek klinik karar ve öncelik etiketi üretir. |
| S (Sensörler) | Simülasyonda: `Hasta` sınıfındaki ateş, nabız, tansiyon, ağrı, göğüs ağrısı ve tahlil alanları. (Kavramsal donanım karşılığı: ateş ölçer, EKG/nabız monitörü, tansiyon cihazı ve laboratuvar analizörleri.) | `models.py` içindeki `Hasta` sınıfında tutulan ateş, nabız, tansiyon ve tahlil alanları doğrudan bu sensörlere karşılık gelir. |

#### Tablo 1.3 - Acil Müdahale ve Kaynak Koordinasyon Ajanı (Fayda Tabanlı ve Rekabetçi)

| Bileşen | Tanım | Seçim Gerekçesi |
| :--- | :--- | :--- |
| P (Performans Ölçütü) | Kısıtlı YBÜ yatağı, ameliyathane ve cerrahi ekip dağıtımında yüksek fayda skoru üretme; kritik hastayı bekletmeden planlı ameliyatları dengede tutma ve Alfa-Beta ile yüksek budama oranı (%) yakalama. | Her talebe onay verilemez; acil hasta ile planlı operasyon arasında denge kurulmalı ve oyun ağacı gereksiz dallardan arınmalıdır. |
| E (Ortam) | Anlık boş YBÜ yatağı, boş ameliyathane, müsait cerrahi ekip sayısı, planlı operasyon yükü ve Acil Triyaj Masası ile Planlı Operasyon Yönetimi arasındaki rekabet (`HastaneDurumu`, `KaynakKarari`). | Modül 3 sıfır toplamlı iki oyunculu problem olduğu için ortamın odağı kısıtlı `HastaneDurumu` kaynakları üzerindeki çatışmadır. |
| A (Eyleyiciler) | Yatak veya ameliyathane tahsisini onaylama ya da reddetme, alternatif uygun birime yönlendirme, gerekirse planlı ameliyatı erteleme. | Kaynak yöneticisinin sahaya etkisi sadece birim atama ve ameliyat takvimini güncelleme kararlarıdır. |
| S (Sensörler) | Simülasyonda: `HastaneDurumu` kaynak sayaçları, `BulanikSonuc.aciliyet_puani` ve `CikarimSonucu.hedef_birim` girdileri. (Kavramsal donanım karşılığı: hastane kaynak yönetim ve ameliyat takvimi sistemi.) | Tahsis yaparken hem eldeki boş yatak sayısını hem de gelen vakanın aciliyet derecesini bilmek zorundadır. |

#### Tablo 1.4 - Otonom Sedye ve İlaç Transfer Robotu (Hedef Tabanlı + Maliyet Duyarlı)

| Bileşen | Tanım | Seçim Gerekçesi |
| :--- | :--- | :--- |
| P (Performans Ölçütü) | Başlangıçtan hedef birime ulaşma başarısı, en düşük toplam geçiş maliyeti g(n) (birim: eşdeğer transfer süresi/puanı = mesafe + yoğunluk + asansör), sıfır sedye/steril kural ihlali ve A* ile daha az düğüm genişletme. | En az düğüm geçen yol kalabalıksa hastayı geciktirir. O yüzden hem eşdeğer transfer süresi/puanı g(n), hem kural uyumu hem genişletilen düğüm sayısı ölçülmelidir. |
| E (Ortam) | 2 bloklu ve 3 katlı akıllı hastane yerleşke grafı G=(V,E); ayrı transfer koridorları, zemin ana holü, 1. kat geçiş köprüsü, 3 ayrı asansör çekirdeği ve 2 personel acil merdiveni. | Hastaneler tek katlı düz bir grid değildir; klinik odalardan ayrı transfer koridorları, bloklar arası köprü, asansörler ve steril hatlar bulunur. |
| A (Eyleyiciler) | Simülasyonda: geçerli komşu düğüm seçimi ve sedye/steril kısıtlı rota üretimi (`sadece_sedye_uygun`, `steril_izin` filtreleriyle). (Kavramsal donanım: robot sürüş/dönüş eyleyicileri ve kartlı kapı geçiş isteği.) | Graf katmanında geçerli geçiş seçimleri `komsulari_getir()` filtreleriyle kısıtlanır; fiziksel motor ve kartlı kapı kontrolü kavramsal katmandadır. |
| S (Sensörler) | Simülasyonda: başlangıç/hedef düğüm ID'si, `HastaneGrafi` koordinatları `(x, y, kat)`, kenar maliyetleri ve kısıt bayrakları. (Kavramsal donanım: RFID/beacon iç konum, koridor LiDAR'ı ve asansör arıza/doluluk sinyali.) | Gerçek binada GPS çekmeyeceği için RFID/LiDAR/asansör sensörleri kavramsal olarak tanımlanmış, yazılımda ise graf verileriyle simüle edilmiştir. |

### 1.3. Ortam Karakterizasyonu (`ortam_karakterizasyonunu_getir`)

1. **Gözlemlenebilirlik - Kısmi Gözlemlenebilir (Partially Observable | Rota Alt Problemi: Tam Gözlemlenebilir):** Sensörler vital bulguları ve boş yatak sayısını okur; ancak tam tetkik çıkmadan iç patolojiler, hastanenin anlık koridor yoğunluğu veya yoldaki yeni ambulanslar tümüyle görülemez (anlık yoğunluğun tam görülememesi kısmi gözlemlenebilirliğe örnektir). Sabit haritada ise tüm düğümler, geçişler ve maliyetler görülebildiği için rota arama alt problemi tam gözlemlenebilir kabul edilir.
2. **Belirlenebilirlik - Stokastik (Stochastic | Rota Alt Problemi: Deterministik):** Hastanın durumu müdahaleye rağmen kötüleşebilir, asansör arızalanabilir ya da aynı anda birden fazla acil gelebilir. Aynı karar her seferinde aynı sonucu garantilemez. Sabit maliyetli graf araması kendi içinde deterministik bir alt problemdir.
3. **Karar Bağlılığı - Ardışık (Sequential):** Şimdi verilen bir YBÜ yatağı ya da ameliyathane tahsisi sonraki vakaların kullanabileceği kaynağı azaltır, seçilen birim sonraki rota süresini etkiler. Kararlar birbirinden kopuk değildir.
4. **Zaman Değişimi - Dinamik (Rota Alt Problemi: Statik):** Gerçek hastane ajan hesaplama yaparken bile değiştiği için dinamiktir. Ancak yazılımda arama sırasında graf sabit olduğundan Modül 1-2 rota bulma alt problemi statiktir; dinamiklik aramalar arası `koridor_yogunlugu_guncelle()`, `asansor_gecikmesi_uygula()` ve `asansor_arizasi_uygula()` ile simüle edilir.
5. **Ajan Yapısı - Çoklu Ajan (İşbirlikçi + Rekabetçi | Rota Alt Problemi: Tek Ajanlı):** Bütün sistemde Triyaj Ajanı ile Transfer Robotu işbirlikçi, Modül 3'te Acil Triyaj Masası ile Planlı Operasyon Yönetimi rekabetçidir. Yalnızca graf üzerinde rota arama alt problemi ise tek ajanlı (Single-Agent) çözülür.
6. **Durum Uzayı Yapısı (Ek) - Hibrit (Ayrık + Sürekli):** Odalar ve yatak sayıları ayrık; ateş, nabız, tansiyon ve süre süreklidir. Modül 5'te bulanık mantık kurmamızın sebebi de budur.
7. **Ortam Bilgisi (Ek) - Kısmen Bilinen (Partially Known | Rota Alt Problemi: Bilinen):** Sabit haritada kat planı, düğüm geçişleri ve yol maliyetleri baştan tanımlıdır ve tamamen bilinir (rota alt problemi bilinen ortamdır). Hastane genelinde ise klinik müdahale eyleminin hastayı kesin iyileştirme veya kötüleştirme olasılığı, yoğun saatlerde asansör çağırma veya koridor kullanımının gecikme olasılık dağılımı ve acil kaynak tahsisinin planlı ameliyatları erteleme olasılığı baştan tam bilinmediği için genel ortam kısmen bilinen kabul edilir.

### 1.4. Hastane Yerleşkesi Durum Uzayı Grafı G = (V, E)

Hastane yerleşkesi 2 bloklu (A Blok: Acil, Tanı, Yoğun Bakım, Nöroloji/Dahiliye; B Blok: Laboratuvar, Cerrahi, Merkezi Eczane) ve 3 katlı (Kat 0, 1, 2) bir graf olarak modellenmiştir. Klinik birimlerin koridor gibi kullanılmasını önlemek için 12 klinik/servis odasının tamamı ayrı transfer koridorlarına tek kapıdan (yaprak düğüm olarak) bağlanır; böylece transfer rotaları başka bir klinik birimin içinden geçmez. İki blok birbirine tüm 3 katta toplam 6 geçitle bağlanır: Kat 0'da 3 koridor (`TRIYAJ_MASASI <-> B_SERVIS_KORIDORU_K0`, `ZEMIN_ANA_HOL <-> B_SERVIS_KORIDORU_K0`, `ZEMIN_ANA_HOL <-> B_ASANSOR_K0`), Kat 1'de `GECIS_KOPRUSU_K1` üzerinden 2 bağlantı (`B_ASANSOR_K1` ve `STERIL_KORIDOR_K1`) ve Kat 2'de 1 servis koridoru (`SERVIS_KORIDORU_K2 <-> B_ASANSOR_K2`):

- **Düğümler (30 adet):** Kat 0'da 13, Kat 1'de 10, Kat 2'de 7 düğüm bulunur (12 yaprak klinik birim + 18 koridor/hol/köprü/asansör). Her düğüm `models.Dugum(dugum_id, ad, x, y, kat)` ile tanımlıdır.
- **Kenarlar (39 adet çift yönlü bağlantı):** 37 tanesi sedye ve transfer robotu geçişine uygundur (`sedye_uygun=True`), 2 tanesi ise sadece yaya doktor veya kuryenin çıkabildiği koridordan koridora personel acil merdivenidir (`sedye_uygun=False`).
- **Maliyet modeli:** Kenar ağırlığı `maliyet(u, v) = fiziksel_mesafe(u, v) + ek_maliyet(u, v)` şeklinde kurulmuştur. Ek maliyet kalabalık koridorlardaki insan yoğunluğunu, steril hava kilidi geçişini veya asansör beklemesini temsil eder. Böylece az adımlı ama kalabalık `ZEMIN_ANA_HOL -> GENEL_ASANSOR` hattı pahalı kalırken, UCS ve A* daha düşük maliyetli yolları seçer.
- **A* kabul edilebilirlik şartı ve geçerlilik sınırı:** Hazırlanan üç haritada her kenar maliyeti ortak Manhattan + kat alt sınırından (`|Δx| + |Δy| + 10 * |Δkat| >= Öklid + 10 * |Δkat|`) büyüktür veya eşittir. Kodda `kenar_ekle(..., asgari_maliyet_kontrolu=True)` ve `dugum_ekle(..., uzerine_yaz=True)` bu alt sınırı hem güncel maliyette hem `varsayilan_maliyet` üzerinde denetler; `0.001` tolerans nedeniyle kabul edilen kesirli maliyetleri de alt sınıra yükselterek saklar (`maliyet < alt_sinir` değerinin grafta kalmasını engeller). `koridor_yogunlugu_guncelle()` `asgari_maliyet` altına düşürmez ve `asansor_gecikmesi_uygula()` negatif gecikmeyi reddeder. A* optimumluk garantisi doğrulanan bu haritalar ile korunan alt sınır kuralları üzerinde ve Modül 2'de `kat_carpani <= 10` kullanıldığında geçerlidir.
- **Test haritaları (`test_haritalarini_getir`):**
  - `varsayilan`: Normal işleyiş (30 düğüm, 39 bağlantı; graf bağlı).
  - `alternatif_guzergah`: `ACIL_ASANSOR` tam arıza nedeniyle servis dışı bırakılır (dikey şaft geçişleri kapatılır, 37 bağlantı kalır) ve `ZEMIN_ANA_HOL -> GENEL_ASANSOR_K0` yoğunlaştırılır (+40). Böylece BFS dahil hiçbir algoritma bozuk asansörü kullanamaz; alternatif rotalar kıyaslanır.
  - `baglantisiz_karantina`: A ve B Blok arasındaki 6 geçit kapatılır (`kenar_kaldir`, 33 bağlantı). A Blok içi erişilebilir kalırken B Blok'taki 9 düğüm izole olur ve algoritmaların yol bulunamayan durumu çökmeden yönetmesi test edilir.

#### 5 Bileşenli Durum Uzayı Problem Formülasyonu

| Problem Bileşeni | Hastane Yerleşkesi Tanımı |
| :--- | :--- |
| Başlangıç Durumu (Initial State) | Hastanın acil servise giriş veya bekleme noktasıdır (ör. `ACIL_GIRIS`, `TRIYAJ_MASASI`, `KIRMIZI_ALAN`). |
| Eylemler (Actions) | Bulunulan düğümden komşu düğümlere yapılan geçerli koridor, köprü ve asansör geçişleridir (`komsulari_getir(dugum_id, sadece_sedye_uygun=True, steril_izin=True)`). Yaya personel modunda `sadece_sedye_uygun=False` ile 2 personel merdiveni açılır; `steril_izin=False` ile `steril_koridor` geçişleri filtrelenir. |
| Geçiş Modeli (Transition Model) | Seçilen kenar üzerinden komşu düğüme geçişle yeni duruma ulaşılır; tüm bağlantılar çift yönlü tanımlandığı için geri dönüş mümkündür. |
| Hedef Testi (Goal Test) | Mevcut düğümün Modül 3 (`KaynakKarari.atanan_birim`) tarafından atanan hedef birime (ör. `KARDIYOLOJI_YBU`, `AMELIYATHANE_1`, `NOROLOJI_INME`) eşit olup olmadığının kontrolüdür. |
| Yol Maliyeti (Path Cost) | Geçilen kenarların `maliyet(u, v) = fiziksel_mesafe(u, v) + ek_maliyet(u, v)` toplamıdır (`g(n)`). Doğrulanmış haritalar ve `asgari_maliyet_kontrolu=True` koruması altında tüm kenar ağırlıkları pozitif olup Öklid/Manhattan ve kat alt sınırından (`|kat1 - kat2| * 10`) küçük olmadığı için UCS ve A* en düşük maliyetli rotayı garanti eder. |

Kat planı şemaları ile 30 düğüm ve 39 bağlantının tam listesi [docs/modul1_peas_ve_graf_tasarimi.md](modul1_peas_ve_graf_tasarimi.md) dosyasında ayrıntılı olarak yer almaktadır.

### 1.5. `modules/modul1_ajan.py` Kod Yapısı ve Fonksiyonların Görevleri

Kod tarafında her parça birbirinden bağımsız ve kolay okunacak şekilde ayrılmıştır:

- **Import ve yol koruması:** Kuyruk işlemlerini hızlandırmak için `deque`, koordinat ve maliyetlerde sonlu sayı (`math.isfinite`) doğrulaması için `math` eklenmiştir. Dosya proje kökünden değil de doğrudan `modules/modul1_ajan.py` olarak çalıştırıldığında `models.Dugum` importunun düşmemesi için `try / except ImportError` içinde proje kök klasörü `sys.path` başına eklenmiştir.
- **PEAS ve ortam verisi (`sistem_genel_peas_getir`, `ajan_peas_tablosunu_getir`, `ortam_karakterizasyonunu_getir`, `peas_ozetini_yazdir`):** İlk üç fonksiyon tabloları ve gerekçeleri Python sözlük/liste yapısında döndürür; `peas_ozetini_yazdir()` ise bunları döngüyle terminalde gösterir.
- **`HastaneGrafi` temel yapısı (`__init__`, `id_duzenle`, `_dugum_kopyala`, `_kenar_asgari_maliyeti`, `_alt_sinirla_dogrula`, `dugum_ekle`, `kenar_ekle`, `kenar_kaldir`):** `dugumler` içinde `Dugum` nesneleri, `komsuluk` içinde sırayı koruyan `(komsu_id, maliyet)` listeleri, `dugum_detaylari` ve `kenar_detaylari` içinde ise ekstra metadata bilgileri tutulmaktadır. `id_duzenle()` küçük harfli, tireli, birden çok alt çizgili, çoklu boşluklu veya Türkçe karakterli düğüm adlarını tek formata çeker ve takma adları yalnızca hedef düğüm grafta varsa çözer. `dugum_ekle(..., uzerine_yaz=False)` `Dugum` tipini ve boş olmayan `ad` alanını doğrular; boş ID, geçersiz koordinat/kat tipi, izinsiz tekrarlanan ID ile konum değiştiğinde bağlı kenarların güncel veya `varsayilan_maliyet` değerinde A* alt sınırını (`|Δx| + |Δy| + 10 * |Δkat|`) bozan güncellemeleri grafa yazmadan `ValueError` ile engeller; güncellemede yalnızca açıkça verilen metadata alanlarını değiştirir (`aciklama=""` ile temizlemeyi destekler). `kenar_ekle()` sıfır/negatif maliyeti reddeder ve `asgari_maliyet_kontrolu=True` iken aynı alt sınır kuralını uygular; `0.001` tolerans içinde kalan kesirli değerleri alt sınıra yükselterek saklar. `kenar_kaldir()` karantina veya kapalı geçit senaryolarında kenarı listeden ve detaylardan temizler.
- **Sorgu ve filtre metotları (`dugum_getir`, `komsulari_getir`, `maliyet_getir`, `tum_dugumleri_getir`, `dugum_idlerini_getir`, `kata_gore_dugumler`, `dugum_detayi_getir`, `kenar_detayi_getir`, `tum_kenarlari_getir`, `kata_gore_kenarlar`, `dikey_kenarlari_getir`):** `dugum_getir()`, `tum_dugumleri_getir()` ve `kata_gore_dugumler()` iç veriyi korumak için `_dugum_kopyala()` ile kopya nesneler döndürür. `komsulari_getir()`, `maliyet_getir()`, `tum_kenarlari_getir()`, `kata_gore_kenarlar()` ve `dikey_kenarlari_getir()` sedye (`sadece_sedye_uygun`) ile steril (`steril_izin`) filtrelerini destekler. `tum_kenarlari_getir()` yalnızca maliyet, `gecis_tipi` ve `sedye_uygun` yönünden birebir simetrik kenarları tek kayıt yapar.
- **Dinamik maliyet ve arıza metotları (`koridor_yogunlugu_guncelle`, `_gecerli_asansor_saftlari`, `asansor_arizasi_uygula`, `asansor_gecikmesi_uygula`, `maliyetleri_sifirla`):** `koridor_yogunlugu_guncelle()` ve `asansor_gecikmesi_uygula()` negatif değerleri reddeder, `varsayilan_maliyet` üzerine ekleme yapar ve `asgari_maliyet` altına inmesine izin vermez. `_gecerli_asansor_saftlari()` yalnızca farklı katlar arasındaki tanımlı şaft adlarını kabul eder; boş veya geçersiz asansör adında graf değiştirilmeden `0` döndürülür. Tam arıza durumunda `asansor_arizasi_uygula()` ilgili şaftın dikey geçişlerini (`kat_kaynak != kat_hedef`) tamamen kapatır ve etkilenen yönlü kenar sayısını döner; `maliyetleri_sifirla()` açık kenarların maliyetini başa döndürür.
- **Erişim ve sezgisel doğrulama (`ulasilabilir_mi`, `ulasilamayan_dugumleri_getir`, `graf_bagli_mi`, `sezgisel_uygunluk_kontrolu`):** `deque` kullanan BFS ile iki düğüm arası yol olup olmadığını ve izole kalan düğümleri bulur. `graf_bagli_mi(baslangic_id=None, ..., guclu_baglilik=True)` geçersiz bir başlangıç ID verilmişse `False` döner, `None` ise ileri ve ters BFS ile güçlü bağlılığı denetler. `sezgisel_uygunluk_kontrolu(kat_carpani=10)` geçersiz/negatif `kat_carpani` için `ValueError` verir; `kenar_ekle` ve koordinat güncellemesiyle aynı ortak alt sınır kuralını kullanarak hem güncel maliyeti hem `varsayilan_maliyet` değerini doğrudan denetler.
- **Özet ve harita kurucular (`graf_ozeti_getir`, `kat_planini_yazdir`, `varsayilan_graf_olustur`, `alternatif_guzergah_grafi_olustur`, `baglantisiz_karantina_grafi_olustur`, `test_haritalarini_getir`, `ornek_kullanim_goster`):** `graf_ozeti_getir()` `tum_kenarlari_getir()` üzerinden düğüm, kenar ve bağlılık özetini çıkarır; personel merdiveni sayımını `gecis_tipi == "personel_merdiveni"` filtresiyle yapar. Harita kurucular normal, `ACIL_ASANSOR` kapalı/yoğun ve B Blok karantinalı 3 test haritasını oluşturur; `ornek_kullanim_goster()` geçersiz düğüm durumunda `None` kontrolüyle güvenli çalışır.



