# Modül 2 - Teknik Rapor (Bilgisiz Arama Algoritmaları)

Ders: ISE 315 - Yapay Zekaya Giriş  
Konu: Akıllı Hastane ve Otonom Acil Müdahale Sistemi (Modül 2: Bilgisiz Arama Algoritmaları - BFS, DFS, UCS)  
Hazırlayan: Hüseyin Sahillioğulları (3. Üye - Bilgisiz Arama Algoritmaları Sorumlusu)  
Öğrenci No: B241200063  
Kod: [modules/modul2_bilgisiz.py](../modules/modul2_bilgisiz.py)  
Ortak Modül Entegrasyonu: [modules/modul1_ajan.py](../modules/modul1_ajan.py), [modules/modul2_bilgili.py](../modules/modul2_bilgili.py), [ortak.py](../ortak.py), [gui/app.py](../gui/app.py)

## 1. Teknik Rapor - Modül 2 (Bilgisiz Arama)

### 1.1. Modülün Amacı ve Sistem Akışındaki Yeri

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

### 1.2. Sıfırdan Geliştirilen Temel Veri Yapıları

Proje isterleri gereği algoritmaların çekirdek veri yapıları hazır kütüphaneler (`collections.deque`, `heapq` vb.) kullanılmadan tamamen standart Python ile sıfırdan implemente edilmiştir. Üç algoritmanın `OPEN` (sınır/frontier) listesi için ayrı veri yapısı sınıfları tanımlanmıştır:

* **`Kuyruk` (FIFO - İlk Giren İlk Çıkar):** BFS algoritmasının katman katman ilerlemesi için kullanılmıştır. `list.pop(0)` işlemi her çıkarmada tüm elemanları kaydırdığı için $O(n)$ maliyet oluşturur; bunun yerine baştan okuma göstergesi (`_bas`) tutularak `ekle()` ve `cikar()` işlemleri amortize $O(1)$ karmaşıklığında çalıştırılır. Kullanılmış önek 64 elemanı ve listenin yarısını aştığında dilimleme ile bellek temizlenir.
* **`Yigin` (LIFO - Son Giren İlk Çıkar):** DFS algoritmasının özyineleme derinliği sınırına takılmadan iteratif biçimde çalışması için kullanılmıştır. `ekle()` ve `cikar()` işlemleri listenin sonundan $O(1)$ sürede yapılır.
* **`OncelikKuyrugu` (İkili Min-Heap):** UCS algoritmasında `OPEN` içinden en düşük toplam maliyetli $g(n)$ düğümü seçmek için sıfırdan ikili min-heap kurulmuştur. Düz listede minimum arama $O(V)$ iken, `_yukari_tasi()` (sift-up) ve `_asagi_tasi()` (sift-down) metotları sayesinde `ekle()` ve `cikar()` işlemleri $O(\log V)$ karmaşıklığında çalışır. Elemanlar `(g_maliyet, sira_no, dugum_id)` demeti olarak saklanır; `sira_no` eşit maliyetli düğümler arasında eklenme sırasını koruyarak deterministik davranış sağlar.

### 1.3. Bilgisiz Arama Algoritmaları ve OPEN / CLOSED Mekanizması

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

#### Tablo 2.1 - Bilgisiz Arama Algoritmalarının Teorik Karşılaştırması

| Özellik | BFS (`bfs_ara`) | DFS (`dfs_ara`) | UCS (`ucs_ara`) |
| :--- | :---: | :---: | :---: |
| **`OPEN` Veri Yapısı** | `Kuyruk` (FIFO) | `Yigin` (LIFO) | `OncelikKuyrugu` (Min-Heap) |
| **Seçim Ölçütü** | En sığ derinlik (adım sayısı) | En derin dal | En küçük birikimli maliyet $g(n)$ |
| **Tamlık (Completeness)** | Evet (sonlu grafta) | Evet (`CLOSED` ile sonlu grafta) | Evet ($c(u, v) > 0$ için) |
| **Optimalite** | Yalnızca birim maliyetli grafta (en az adım) | Hayır | **Evet** (en düşük toplam maliyet) |
| **Zaman Karmaşıklığı** | $O(V + E)$ | $O(V + E)$ | $O((V + E) \log V)$ |
| **Bellek Karmaşıklığı** | $O(V)$ | $O(V + E)$ | $O(V + E)$ |

### 1.4. Deneysel Test Senaryoları ve Karşılaştırmalı Bulgular

Algoritmalar, Modül 1'de (`test_haritalarini_getir()`) tanımlanan üç senaryo haritası üzerinde, varsayılan sedye kısıtıyla (`sadece_sedye_uygun=True`, `steril_izin=True`) test edilmiştir. Ayrıca varsayılan 30 düğümlü grafın tamamındaki $30 \times 30 = 900$ düğüm çiftinde doğrulama çalıştırılmış; tüm çiftlerde BFS'nin en küçük adım sayısını, UCS'nin ise Modül 2 Bilgili Arama'daki $A^*$ algoritmasıyla birebir aynı optimal maliyeti bulduğu teyit edilmiştir.

#### Tablo 2.2 - Üç Test Haritasında BFS, DFS ve UCS Karşılaştırma Sonuçları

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

### 1.5. `modules/modul2_bilgisiz.py` Kod Yapısı ve Fonksiyonların Görevleri

Kod dosyası ana mimari dosyalarına (`models.py`, `ortak.py`, `main.py`, `test_senaryolari.py`) dokunmadan, hem kök dizinden import edildiğinde hem de doğrudan çalıştırıldığında sorunsuz işleyecek şekilde yapılandırılmıştır:

* **Import ve yol koruması (`try / except ImportError`):** Süre ölçümü için yalnızca standart `time.perf_counter()` kullanılır. Dosya doğrudan `python modules/modul2_bilgisiz.py` şeklinde çalıştırıldığında üst klasördeki `models.AramaSonucu` sınıfını bulabilmek için proje kök dizini `sys.path` listesine eklenir.
* **Sıfırdan veri yapıları (`Kuyruk`, `Yigin`, `OncelikKuyrugu`):** BFS, DFS ve UCS algoritmalarının `OPEN` listelerini harici kütüphane olmadan yönetir. `OncelikKuyrugu` aynı zamanda Modül 2'nin 4. üyesi tarafından Greedy ve $A^*$ aramalarında da ortak kullanılmaktadır.
* **Yardımcı fonksiyonlar (`_dugumleri_hazirla`, `_rota_olustur`, `_rota_maliyeti_hesapla`, `_sonuc_uret`):** `_dugumleri_hazirla()` `graf=None` korumasını yapar, `graf.id_duzenle()` ile küçük/büyük harf ve takma adları (`acil_giris`, `poliklinik`, `ybu` vb.) standart düğüm kimliğine çevirir ve düğümlerin varlığını denetler. `_rota_olustur()` ebeveyn sözlüğünden geriye giderek rotayı üretir; `_rota_maliyeti_hesapla()` bulunan rotanın gerçek $g(n)$ maliyetini toplar; `_sonuc_uret()` milisaniye cinsinden süreyi hesaplayıp standart `AramaSonucu` nesnesi döndürür.
* **Arama fonksiyonları (`bfs_ara`, `dfs_ara`, `ucs_ara`):** `ortak.py` ve `gui/app.py` ile birebir uyumlu `(graf, baslangic_id, hedef_id, sadece_sedye_uygun=True, steril_izin=True)` imzasına sahiptir. Her üç fonksiyon da `graf.komsulari_getir()` üzerinden sedye ve steril geçiş kurallarına uyar, `OPEN`/`CLOSED` listelerini tutar ve geçersiz düğüm veya yol bulunamama durumlarında `rota=[]`, `toplam_maliyet=float("inf")` ile güvenli `AramaSonucu` döner.
* **Karşılaştırma ve test bloğu (`bilgisiz_arama_karsilastir`, `if __name__ == "__main__"`):** Aynı rota üzerinde üç algoritmayı ardışık çalıştırıp sonuç listesi üretir; dosya tek başına çalıştırıldığında Metehan'ın üç test haritasında karşılaştırmalı konsol raporu basar (import edildiğinde çıktı üretmez).
