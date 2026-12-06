# Modül 2 - Teknik Rapor (Bilgili Arama Algoritmaları)

Ders: ISE 315 - Yapay Zekaya Giriş  
Konu: Akıllı Hastane ve Otonom Acil Müdahale Sistemi (Modül 2: Bilgili Arama - Greedy ve A*)  
Hazırlayan: Ahmed Al-shakaa (4. Üye - Bilgili Arama Algoritmaları Sorumlusu)  
Öğrenci No: B221200566 
Kod: [modules/modul2_bilgili.py](../modules/modul2_bilgili.py)  
Ortak Modül Entegrasyonu: [modules/modul1_ajan.py](../modules/modul1_ajan.py), [modules/modul2_bilgisiz.py](../modules/modul2_bilgisiz.py), [ortak.py](../ortak.py), [gui/app.py](../gui/app.py)

## 1. Teknik Rapor - Modül 2 (Bilgili Arama)

### 1.1. Modülün Amacı ve Sistem Akışındaki Yeri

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

### 1.2. Sezgisel Fonksiyonlar $h(n)$

Modül 1'de her düğümün `(x, y, kat)` koordinatı vardır. Sezgisel değer, düğüm ile hedef arasındaki yatay mesafeye kat farkının eklenmesiyle hesaplanır:

* **Manhattan:** $h_{M}(n) = |x_n - x_h| + |y_n - y_h| + |kat_n - kat_h| \cdot 10$
* **Kuş Uçuşu (SLD):** $h_{SLD}(n) = \sqrt{(x_n - x_h)^2 + (y_n - y_h)^2} + |kat_n - kat_h| \cdot 10$

Hastane koridorları genelde dik açılı olduğu için Manhattan gerçek yürüme mesafesine daha yakındır. Kuş uçuşu mesafesi ise her zaman Manhattan'dan küçük veya ona eşittir.

**Kat çarpanı (`KAT_CARPANI = 10`):** Farklı katlardaki iki düğüm arasında asansör maliyeti olduğu için kat farkı başına bir değer eklenmiştir. Hastanedeki asansörlerin kat başı maliyetleri 10 (`ACIL_ASANSOR`), 14 (`B_ASANSOR`) ve 26 (`GENEL_ASANSOR`)'dır. En ucuz asansörün değeri olan 10 seçilmiştir. Daha büyük bir değer seçilseydi sezgisel, hızlı acil asansörünü kullanan yolları olduğundan pahalı tahmin eder ve $A^*$ en iyi yolu kaçırabilirdi.

**Kabul edilebilirlik (admissibility):** $A^*$'ın en ucuz yolu bulması için sezgisel değerin gerçek maliyeti hiçbir zaman geçmemesi gerekir ($h(n) \le h^*(n)$). Modül 1'de her koridorun maliyeti, iki ucu arasındaki Manhattan mesafesi ile kat maliyetinin toplamından küçük olmayacak şekilde ayarlanmıştır ve bu `HastaneGrafi.sezgisel_uygunluk_kontrolu()` ile kontrol edilir (üç test haritasında da `True`). Her koridorun maliyeti iki ucu arasındaki mesafeden büyük olduğu için, hedefe giden herhangi bir yolun toplam maliyeti de düğüm ile hedef arasındaki düz mesafeden küçük olamaz. Bu yüzden iki sezgisel de kabul edilebilirdir.

#### Tablo 2.3 - Örnek Sezgisel Değerler ve Gerçek Maliyet (Varsayılan Harita)

| Başlangıç -> Hedef | $h_{M}$ (Manhattan) | $h_{SLD}$ (Kuş Uçuşu) | Gerçek En Düşük Maliyet |
| :--- | :---: | :---: | :---: |
| `ACIL_GIRIS -> AMELIYATHANE_1` | 67 | 56.57 | 134 |
| `ACIL_GIRIS -> KARDIYOLOJI_YBU` | 37 | 32.56 | 111 |

İki sezgisel de gerçek maliyetin altında kalmaktadır. Manhattan gerçek maliyete daha yakın olduğu için aramayı daha iyi yönlendirir (bkz. 1.4).

### 1.3. Greedy ve A* Algoritmaları, OPEN / CLOSED Listeleri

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

#### Tablo 2.4 - Greedy ve A* Teorik Karşılaştırması

| Özellik | Greedy (`greedy_ara`) | A* (`a_star_ara`) |
| :--- | :---: | :---: |
| **`OPEN` Veri Yapısı** | `OncelikKuyrugu` (Min-Heap) | `OncelikKuyrugu` (Min-Heap) |
| **Seçim Ölçütü** | En küçük $h(n)$ | En küçük $f(n) = g(n) + h(n)$ |
| **Tamlık (Completeness)** | Evet (sonlu grafta, `CLOSED` ile) | Evet ($c(u, v) > 0$ için) |
| **Optimalite** | Hayır | **Evet** ($h$ kabul edilebilir) |
| **Zaman Karmaşıklığı** | $O((V + E) \log V)$ | $O((V + E) \log V)$ |
| **Bellek Karmaşıklığı** | $O(V)$ | $O(V + E)$ |

### 1.4. Test Senaryoları ve Karşılaştırmalı Sonuçlar

Algoritmalar Modül 1'deki üç test haritasında (`test_haritalarini_getir()`), sedye kısıtıyla (`sadece_sedye_uygun=True`, `steril_izin=True`) ve iki sezgisel fonksiyonla çalıştırılmıştır. Karşılaştırma için aynı rotalardaki UCS sonuçları da tabloya eklenmiştir, çünkü UCS her zaman en ucuz yolu bulur. Süre değerleri her çalıştırmada biraz değişebilir.

#### Tablo 2.5 - Üç Test Haritasında Greedy ve A* Sonuçları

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

### 1.5. `modules/modul2_bilgili.py` Kod Yapısı ve Fonksiyonlar

Dosya ana mimari dosyalarına dokunmadan yazılmıştır ve hem import edildiğinde hem de doğrudan çalıştırıldığında çalışır:

* **Import kısmı (`try / except ImportError`):** `models.AramaSonucu` ve `modules.modul2_bilgisiz.OncelikKuyrugu` import edilir. Dosya `python modules/modul2_bilgili.py` ile doğrudan çalıştırılırsa proje ana klasörü `sys.path`'e eklenir. Sezgisel hesap için `math`, süre ölçümü için `time.perf_counter()` kullanılır; hazır `heapq` kütüphanesi kullanılmamıştır.
* **Sezgisel fonksiyonlar (`manhattan_mesafesi`, `kus_ucusu_mesafesi`, `sezgisel_hesapla`, `KAT_CARPANI`):** İki düğüm arasındaki tahmini maliyeti hesaplar. `SEZGISEL_FONKSIYONLAR` sözlüğü `"manhattan"` veya `"kus_ucusu"` isminden doğru fonksiyonu seçer; yanlış bir isim verilirse `ValueError` verir.
* **Yardımcı fonksiyonlar (`_rotayi_olustur`, `_sonuc_olustur`):** `_rotayi_olustur()` ebeveyn sözlüğünü hedeften geriye takip ederek rotayı çıkarır. `_sonuc_olustur()` süreyi milisaniye olarak hesaplar ve `AramaSonucu` nesnesini döndürür.
* **Arama fonksiyonları (`greedy_ara`, `a_star_ara`):** `ortak.py` ve `gui/app.py` ile uyumlu `(graf, baslangic, hedef, sezgisel="manhattan", sadece_sedye_uygun=True, steril_izin=True)` parametrelerini alır. `graf.id_duzenle()` ile `acil_giris` gibi yazımları doğru düğüm adına çevirir, `graf.komsulari_getir()` ile sedye ve steril kurallarına uyar, `OPEN`/`CLOSED` listelerini tutar. Geçersiz düğüm veya yol olmaması durumunda `rota=[]` ve `toplam_maliyet=float("inf")` döner.
* **Karşılaştırma ve test kısmı (`bilgili_aramalari_karsilastir`, `sonuclari_yazdir`, `if __name__ == "__main__"`):** Greedy ve $A^*$'ı iki sezgiselle çalıştırıp dört sonuç üretir. Dosya tek başına çalıştırıldığında Modül 1'in üç test haritasında BFS, DFS ve UCS sonuçlarıyla birlikte beş algoritmanın karşılaştırma tablosunu yazdırır.
