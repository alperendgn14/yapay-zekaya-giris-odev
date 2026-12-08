# Grafik Arayüz (GUI), Entegrasyon ve Test - Teknik Rapor

Ders: ISE 315 - Yapay Zekaya Giriş  
Konu: Akıllı Hastane ve Otonom Acil Müdahale Sistemi (Grafik Arayüz, Sistem Entegrasyonu ve Uçtan Uca Test)  
Hazırlayan: Zehra Ebrar Erbağ (10. Üye - Arayüz (GUI) & Entegrasyon / Test Sorumlusu)  
Öğrenci No: B241200043  
Kod: [gui/app.py](../gui/app.py)  
Ortak Modül Entegrasyonu: [main.py](../main.py), [ortak.py](../ortak.py), [test_senaryolari.py](../test_senaryolari.py)

## 1. Teknik Rapor - Görsel Arayüz ve Sistem Entegrasyonu

### 1.1. Modülün Amacı ve Sistem Akışındaki Yeri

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

### 1.2. Sıfırdan Arayüz Mimarisi ve Bileşen Tasarımı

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

### 1.3. Üç Katlı Yerleşke Grafının Matematiksel Ölçeklenmesi

Modül 1'deki 30 düğümlü `HastaneGrafi` modelinde dikey asansör şaftları her katta aynı düzlem koordinatlarını paylaşmaktadır (örneğin `ACIL_ASANSOR_K0`, `K1` ve `K2` düğümlerinin tamamı $(15, 42)$ koordinatındadır). Farklı katlardaki düğümlerin üst üste binmesini önlemek amacıyla `Canvas` yatayda üç kat bölgesine ($k \in \{0, 1, 2\}$) ayrılmış ve her kattaki düğüm koordinatları ilgili bölmenin piksel sınırlarına doğrusal min-maks normalizasyonu ile dönüştürülmüştür:

$$
X_{\text{ekran}} = x_{1}^{(k)} + p_x + \frac{x - x_{\min}^{(k)}}{\max\!\left(1,\; x_{\max}^{(k)} - x_{\min}^{(k)}\right)} \cdot \left(x_{2}^{(k)} - x_{1}^{(k)} - 2p_x\right)
$$

$$
Y_{\text{ekran}} = y_{1} + \left(1 - \frac{y - y_{\min}^{(k)}}{\max\!\left(1,\; y_{\max}^{(k)} - y_{\min}^{(k)}\right)}\right) \cdot \left(y_{2} - y_{1}\right)
$$

`Canvas` piksel ekseninde $y$ değeri yukarıdan aşağıya doğru arttığı için $1 - \text{oran}_y$ dönüşümü uygulanmış; böylece $y=0$ noktasındaki *Acil Giriş* alt cephede, $y=42$ noktasındaki asansör çekirdekleri ise üst cephede doğru mimari yönelimle konumlandırılmıştır. Kat içi koridor geçişleri düz mavi oklarla, katlar arası asansör geçişleri ise kesikli turuncu oklarla görselleştirilmiştir.

### 1.4. Savunmacı Veri Doğrulama ve Uç Durum Yönetimi

Modüller arası entegrasyonda çalışma zamanı hatalarını önlemek için aşağıdaki kontroller uygulanmıştır:

* **Tip Güvenliği ve Giriş Doğrulama:** `_formu_oku()` metodunda sayısal alanlardaki olası biçim hataları yakalanarak kullanıcıya uyarı verilir; `troponin` alanı hem sayısal (`float`) hem de metin (`"normal"`) formatlarını destekler.
* **Yan Etkisiz Kaynak Simülasyonu:** Her analiz çağrısında `self.hastane_durumu.kopyala()` kullanılarak arayüzdeki kapasite sayaçlarının kullanıcı değiştirmeden istemsiz sıfırlanması engellenmiştir.
* **Kapasite Tükenmesi (`atanan_birim = None`) ve Karantina (`inf`) Durumları:** Tüm yatak/ameliyathane kapasitesi `0` yapıldığında ve Modül 3 tahsisi reddettiğinde tablo ve harita hata üretmeden *"Kapasite yetersiz olduğu için sevk rotası oluşturulmadı"* bilgisini sunar; ulaşılamayan izole düğümlerde `math.isfinite` kontrolü ile sonsuz maliyetler `"Ulaşılamaz"` olarak raporlanır.

## 2. Uçtan Uca Entegrasyon ve Kıyaslama Senaryoları Test Sonuçları

### 2.1. Ortak Test Senaryolarında (`test_senaryolari.py`) 5 Modül Uçtan Uca Test Özeti

Varsayılan hastane kapasitesinde (`Boş YBÜ: 1`, `Boş Ameliyathane: 1`, `Cerrahi Ekip: 2`, `Planlı Ameliyat: 3`) ortak `test_senaryolari.py` içerisindeki üç referans vaka `SistemOrtak` üzerinden uçtan uca koşturulmuş ve aşağıdaki güncel sonuçlar doğrulanmıştır:

| Vaka | Klinik Bulgular Özeti | Modül 5: Aciliyet & Risk | Modül 4: Ana Ön Tanı & Hedef | Modül 3: Fayda, MM $\to$ AB (Tasarruf) | Modül 2: Optimal A\* Maliyeti |
| :--- | :--- | :---: | :--- | :---: | :---: |
| **H-001 — Ali Veli (64Y)** | Göğüs ağrısı, Ateş `39.1°C`, Nabız `132`, KB `165/100`, Troponin `0.8`, CK-MB `12` | `87.73` (*Kritik*) | Akut Koroner Sendrom $\to$ `KARDIYOLOJI_YBU` | `159.46`, `35 -> 14` (**%60.00**) | `111.0` |
| **H-002 — Ayşe Demir (42Y)** | Ateş `38.0°C`, Nabız `104`, KB `135/85`, Ağrı `5`, WBC `11400` | `53.47` (*Orta*) | SIRS / Sistemik Enfeksiyon $\to$ `DAHILIYE_SERVISI` | `77.47`, `49 -> 20` (**%59.18**) | `132.0` |
| **H-003 — Mehmet Kaya (24Y)** | Ateş `36.8°C`, Nabız `76`, KB `115/75`, Ağrı `2`, WBC `7200` | `14.08` (*Düşük*) | Ayaktan Poliklinik Muayenesi $\to$ `YESIL_ALAN` | `32.45`, `49 -> 20` (**%59.18**) | `32.0` |

*(Not: `python test_senaryolari.py` üzerinden tek `SistemOrtak` örneğinde ardışık çalıştırıldığında `H-001` tek boş YBÜ yatağını tükettiği için `H-002` ve `H-003` vakalarında oyun ağacı `21 -> 12` düğüme daralarak **%42.86** budama tasarrufu üretmektedir.)*

### 2.2. Arama Algoritmaları Karşılaştırma Tablosu Örneği (`ACIL_GIRIS -> KARDIYOLOJI_YBU`)

Birinci senaryo için arayüz tablosunda üretilen beş arama algoritmasının karşılaştırmalı metrikleri aşağıda verilmiştir:

| Algoritma | Toplam Maliyet $g(n)$ | Genişletilen Düğüm | Optimalite | İzlenen Güzergah Özeti |
| :--- | :---: | :---: | :---: | :--- |
| **BFS** | `167.0` | `24` | Optimal Değil | Acil Giriş $\to$ Ana Hol $\to$ Genel Asansör (K0$\to$K1) $\to$ YBÜ Holü $\to$ Koroner YBÜ |
| **DFS** | `363.0` | `23` | Optimal Değil | Dolaylı koridor ve kat geçişlerini takip eden uzun rota |
| **UCS** | `111.0` | `20` | **Optimal** | Acil Giriş $\to$ Triyaj $\to$ Transfer Kor. $\to$ Acil Asansör (K0$\to$K1) $\to$ YBÜ Holü $\to$ Koroner YBÜ |
| **Greedy (Manhattan)** | `111.0` | `10` | Garanti Yok | Acil Giriş $\to$ Triyaj $\to$ Transfer Kor. $\to$ Acil Asansör (K0$\to$K1) $\to$ YBÜ Holü $\to$ Koroner YBÜ |
| **A\* (Manhattan)** | `111.0` | `14` | **Optimal** | Acil Giriş $\to$ Triyaj $\to$ Transfer Kor. $\to$ Acil Asansör (K0$\to$K1) $\to$ YBÜ Holü $\to$ Koroner YBÜ |
