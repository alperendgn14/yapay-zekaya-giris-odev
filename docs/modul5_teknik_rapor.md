# Modül 5 - Teknik Rapor

Ders: ISE 315 - Yapay Zekaya Giriş

Konu: Akıllı Hastane ve Otonom Acil Müdahale Sistemi (Modül 5: Bulanık Mantık ve Matematiksel Modelleme)

Hazırlayan: Yusuf İslam Kaya (9. Üye - Bulanık Mantık ve Matematiksel Modelleme Sorumlusu)

Öğrenci No: B241200030

Kod: [modules/modul5_fuzzy.py](../modules/modul5_fuzzy.py)

## 1. Teknik Rapor - Modül 5 (Bulanık Mantık)

### 1.1. Modülün Amacı ve Sistem Akışındaki Yeri

Acil servise başvuran hastaların klinik değerlendirmesi yapılırken ateş, nabız, tansiyon ve ağrı gibi hayati bulguların kesin eşik değerlerle (`if-else` sınırlarıyla) ayrılması sınır vakalarda yanlış önceliklendirmeye yol açmaktadır. Örneğin ateş eşiği $38.0^\circ\text{C}$ kabul edildiğinde $37.9^\circ\text{C}$ normal, $38.1^\circ\text{C}$ yüksek kabul edilir; oysa klinik açıdan iki değer arasında keskin bir geçiş yoktur.

`SistemOrtak.vaka_analiz_et(hasta)` akışının ikinci adımında yer alan **Modül 5**, hastanın sayısal bulgularındaki bu belirsizliği modelleyerek $0\text{--}100$ aralığında sürekli bir **Aciliyet Puanı** ve kategorik **Risk Seviyesi** üretir:

1. **Girdi Alımı (`models.Hasta`):** Hastanın yaş, ateş, nabız, büyük/küçük tansiyon, ağrı seviyesi, göğüs ağrısı durumu ve laboratuvar tahlil sonuçlarını (`troponin`) alır.

2. **Mamdani Bulanık Çıkarım Süreci (`bulanik_triyaj_hesapla`):** Üçgen ve yamuk üyelik fonksiyonları ile bulguları bulanıklaştırır, kural tabanında `min-max` operatörleriyle işler ve **Centroid (Ağırlık Merkezi)** yöntemiyle durulaştırır.

3. **Çıktı Üretimi (`models.BulanikSonuc`):** Hesaplanan `aciliyet_puani`, `risk_seviyesi` ve grafik arayüzde gösterilecek `uyelik_degerleri` sözlüğünü **Modül 3 (Minimax / Alfa-Beta Kaynak Tahsisi)** ve **GUI (`gui/app.py`)** katmanlarına aktarır.

```text
  [Hasta Verisi: models.Hasta (ates, nabiz, tansiyon, agri, troponin)]
                                    |
                                    v
  +-------------------------------------------------------------------+
  | MODUL 5 - BULANIK MANTIK TRIYAJ SISTEMI (modul5_fuzzy.py)         |
  |  1. girdileri_bulaniklastir() -> Ucgen & Yamuk uyelik dereceleri  |
  |  2. mamdani_cikarim()         -> IF-THEN kurallari (Min / Max)    |
  |  3. centroid_hesapla()        -> Agirlik merkezi ile 0-100 skor   |
  +-------------------------------------------------------------------+
                 |                                      |
                 v                                      v
  [Modul 3 - Kaynak Tahsisi]             [GUI - gui/app.py]
   - aciliyet_puani (0-100)               - Risk etiketi (Dusuk..Kritik)
   - Kritik hasta onceligi                - Uyelik dereceleri grafigi
```

### 1.2. Matematiksel Modelleme ve Üyelik Fonksiyonları

Sisteme harici bir kütüphane bağımlılığı olmadan saf Python ile geliştirilen iki temel üyelik fonksiyonu entegre edilmiştir:

* **Üçgen Üyelik Fonksiyonu (`ucgen_uyelik`):** Orta ve geçiş bölgelerindeki dilsel kümeleri (`normal`, `yuksek`, `orta`) modellemek için kullanılmıştır:

$$
\mu_{\text{üçgen}}(x; a, b, c) = \begin{cases} 1, & x = b \\ 0, & x \le a \text{ veya } x \ge c \\ \frac{x - a}{b - a}, & a < x < b \\ \frac{c - x}{c - b}, & b < x < c \end{cases}
$$

* **Yamuk Üyelik Fonksiyonu (`yamuk_uyelik`):** Alt ve üst uç değerlerde (`dusuk`, `kritik`, `hafif`, `siddetli`) omuz noktaları ($a=b$ veya $c=d$) dahil olmak üzere üyelik derecesinin $1.0$ olarak sabit kalmasını sağlamak amacıyla kullanılmıştır:

$$
\mu_{\text{yamuk}}(x; a, b, c, d) = \begin{cases} 1, & b \le x \le c \\ 0, & x \le a \text{ veya } x \ge d \\ \frac{x - a}{b - a}, & a < x < b \\ \frac{d - x}{d - c}, & c < x < d \end{cases}
$$

#### Girdi ve Çıktı Değişkenlerinin Dilsel Kümeleri ve Parametreleri

| Değişken | Birim | Dilsel Kümeler ve Köşe Noktaları | Fonksiyon Tipi |
| ----- | ----- | ----- | ----- |
| **Vücut Ateşi (`ates`)** | $^\circ\text{C}$ | Düşük $[30.0, 30.0, 35.5, 36.2]$, Normal $[36.0, 36.8, 37.6]$, Yüksek $[37.3, 38.3, 39.3]$, Kritik $[38.8, 39.5, 43.0, 43.0]$ | Yamuk & Üçgen |
| **Nabız (`nabiz`)** | atım/dk | Düşük $[20, 20, 50, 60]$, Normal $[55, 75, 100]$, Yüksek $[90, 115, 135]$, Kritik $[125, 145, 220, 220]$ | Yamuk & Üçgen |
| **Büyük Tansiyon** | mmHg | Düşük $[40, 40, 85, 95]$, Normal $[90, 115, 135]$, Yüksek $[130, 150, 175]$, Kritik $[165, 185, 260, 260]$ | Yamuk & Üçgen |
| **Küçük Tansiyon** | mmHg | Düşük $[20, 20, 55, 65]$, Normal $[60, 75, 88]$, Yüksek $[85, 95, 110]$, Kritik $[105, 115, 160, 160]$ | Yamuk & Üçgen |
| **Ağrı Seviyesi (`agri`)** | $0\text{--}10$ | Hafif $[0, 0, 2, 4]$, Orta $[3, 5, 7]$, Şiddetli $[6, 8, 10, 10]$ | Yamuk & Üçgen |
| **Troponin Tahlili** | ng/mL | Normal $[0.0, 0.0, 0.03, 0.05]$, Yüksek $[0.04, 0.1, 5.0, 5.0]$ | Yamuk |
| **Aciliyet Puanı (Çıktı)** | $0\text{--}100$ | Düşük $[0, 0, 20, 35]$, Orta $[25, 45, 65]$, Yüksek $[55, 72, 88]$, Kritik $[80, 90, 100, 100]$ | Yamuk & Üçgen |

### 1.3. Mamdani Çıkarım Kural Tabanı ve Birleştirme

`mamdani_cikarim()` fonksiyonu, bulanıklaştırılmış üyelik derecelerini klinik önceliklendirme kurallarına göre işler. Koşulların birlikte sağlanması gereken durumlarda **Min (**$\land$**)** operatörü, alternatif risk durumlarında **Max (**$\lor$**)** operatörü kullanılmıştır:

| Kural No | Koşul (IF) | Sonuç (THEN) | Operatör / Ağırlık |
| ----- | ----- | ----- | ----- |
| **K1** | Ateş Normal **VE** Nabız Normal **VE** Büyük Tansiyon Normal **VE** Ağrı Hafif | Aciliyet `dusuk` | `min(...)` |
| **K2** | Ateş Yüksek **VEYA** Ağrı Orta | Aciliyet `orta` | `max(...)` |
| **K3** | Nabız Yüksek **VE** Büyük Tansiyon Yüksek | Aciliyet `yuksek` | `min(...)` |
| **K4** | Ağrı Şiddetli | Aciliyet `yuksek` | Doğrudan üyelik |
| **K5** | Ateş Yüksek **VE** Nabız Yüksek | Aciliyet `yuksek` | `min(...)` * $0.65$ |
| **K6** | Küçük Tansiyon Yüksek | Aciliyet `yuksek` | Doğrudan üyelik |
| **K7** | Ateş Kritik **VEYA** Nabız Kritik **VEYA** Büyük/Küçük Tansiyon Kritik | Aciliyet `kritik` | `max(...)` |
| **K8** | Ateş Düşük (Hipotermi) **VEYA** Büyük/Küçük Tansiyon Düşük **VEYA** Nabız Düşük | Aciliyet `kritik` | `max(...)` |
| **K9** | Göğüs Ağrısı Var **VE** (Nabız Yüksek/Kritik **VEYA** Ağrı Orta/Şiddetli) | Aciliyet `kritik` | `max(...)` + `0.5` yüksek taban |
| **K10** | Yaş $\ge 65$ **VE** (Ateş Yüksek $> 0.4$ **VEYA** Büyük Tansiyon Yüksek $> 0.4$) | Aciliyet `yuksek` | Sabit ağırlık (`0.75`) |
| **K11** | Tahlil sonuçlarında sayısal `troponin > 0.04` ng/mL | Aciliyet `kritik` | Yamuk üyelik derecesi |

Aynı çıktı kümesini tetikleyen birden fazla kural olduğunda, ilgili kümenin nihai ateşleme gücü ($\alpha_k$) tüm tetiklenmelerin maksimumu alınarak belirlenir ($\alpha_k = \max_i(\mu_{\text{kural}_i})$). Kritik bulgu baskın olduğunda ($\alpha_{\text{kritik}} \ge 0.7$), ikincil alt risk kümelerinin durulaştırma ağırlık merkezini aşağı çekmesini önlemek amacıyla alt aktivasyonlar sınırlandırılır.

### 1.4. Durulaştırma (Centroid) ve Karmaşıklık Analizi

Mamdani çıkarımından elde edilen kesilmiş (alpha-cut) çıktı kümeleri birleştirilerek tek bir bulanık çıktı alanı oluşturulur:

$$
\mu_{\text{birleşik}}(x) = \max_{k \in \{\text{dusuk, orta, yuksek, kritik}\}} \min\left(\alpha_k, \mu_{\text{çıktı}, k}(x)\right)
$$

Bu alanın ağırlık merkezi (**Centroid**), $[0, 100]$ evren kümesi üzerinde $\Delta x = 0.5$ adım aralığıyla ($N = 201$ örnekleme noktası) sayısal integral alınarak hesaplanır:

$$
z^* = \frac{\sum_{x=0}^{100} x \cdot \mu_{\text{birleşik}}(x)}{\sum_{x=0}^{100} \mu_{\text{birleşik}}(x)}
$$

* **Risk Sınıflandırma Eşikleri (`risk_seviyesi_bul`):** Hesaplanan $z^*$ değeri $z^* < 30$ ise `"Düşük"`, $30 \le z^* < 55$ ise `"Orta"`, $55 \le z^* < 80$ ise `"Yüksek"`, $z^* \ge 80$ ise `"Kritik"` etiketine dönüştürülür.

* **Zaman ve Bellek Karmaşıklığı:** Girdi değişken sayısı ($V = 6$), kural sayısı ($R = 11$) ve durulaştırma örnekleme noktası ($N = 201$) sabit olduğundan algoritma girdiden bağımsız olarak $O(N \cdot K) \approx O(1)$ sabit zaman ve $O(1)$ bellek karmaşıklığı ile milisaniye altında çalışır.

### 1.5. Deneysel Test Senaryoları ve Bulgular

Modülün farklı klinik profillerdeki karar tutarlılığını doğrulamak amacıyla `test_senaryolari.py` içerisindeki referans vakalar ve sınır durumları üzerinde testler gerçekleştirilmiştir:

#### Tablo 5.1 - Farklı Klinik Profiller İçin Bulanık Triyaj Test Sonuçları

| Test Vakası | Vital Bulgular (Ateş / Nabız / Tansiyon / Ağrı) | Ek Klinik Bulgu | Hesaplanan Puan ($z^*$) | Risk Seviyesi | Baskın Aktif Kümeler ($\alpha$) |
| ----- | ----- | ----- | ----- | ----- | ----- |
| **H-001 (Ali Veli - 64 Yaş)** | $39.1^\circ\text{C}$ / $132$ / $165\text{--}100$ / $9$ | Göğüs Ağrısı: Var, Troponin: $0.8$ | **87.73** | `Kritik` | `kritik: 1.00`, `yuksek: 0.15` |
| **H-002 (Ayşe Demir - 42 Yaş)** | $38.0^\circ\text{C}$ / $104$ / $135\text{--}85$ / $5$ | Göğüs Ağrısı: Yok, Troponin: Normal | **53.47** | `Orta` | `orta: 0.70`, `yuksek: 0.36` |
| **H-003 (Mehmet Kaya - 24 Yaş)** | $36.8^\circ\text{C}$ / $76$ / $115\text{--}75$ / $2$ | Göğüs Ağrısı: Yok, Troponin: Normal | **14.08** | `Düşük` | `dusuk: 0.96` |
| **Sınır Testi (Hipotermi / Şok)** | $32.0^\circ\text{C}$ / $48$ / $80\text{--}50$ / $3$ | Göğüs Ağrısı: Yok | **91.85** | `Kritik` | `kritik: 1.00` |

* **Sınır Değer Geçişliliği:** H-002 (Ayşe Demir) vakasında ateş $38.0^\circ\text{C}$ ve nabız $104\text{ atım/dk}$ iken bulgular hem `orta` ($0.70$) hem `yuksek` ($0.36$) kümesine kısmi üyelik vererek keskin sıçramaları önlemiş ve skoru `53.47` (`Orta`) noktasında dengelemiştir.

* **Çoklu Kritik Bulgu Doğruluğu:** H-001 (Ali Veli) vakasında göğüs ağrısı, yüksek troponin ($0.8\text{ ng/mL}$) ve kritik vital bulgular birlikte değerlendirilerek skor `87.73` (`Kritik`) seviyesine taşınmış, böylece **Modül 3** kaynağın doğrudan `KARDIYOLOJI_YBU` birimine tahsis edilmesini onaylamıştır.

### 1.6. `modules/modul5_fuzzy.py` Kod Yapısı ve Fonksiyonların Görevleri

Kod dosyası herhangi bir harici bulanık mantık kütüphanesine ihtiyaç duymadan, tek başına çalıştırılabilir (`sys.path` korumalı) ve okunabilir biçimde yapılandırılmıştır:

* **`ucgen_uyelik(x, a, b, c)` ve `yamuk_uyelik(x, a, b, c, d)`:** Matematiksel üyelik fonksiyonlarını omuz sınırlarında ($a=b$ veya $c=d$) $1.0$ dönecek ve sıfıra bölme hatalarını önleyecek şekilde hesaplar.

* **`girdileri_bulaniklastir(hasta)`:** `Hasta` nesnesindeki ateş, nabız, büyük tansiyon, küçük tansiyon, ağrı ve sayısal `troponin` tahlil değerlerini iç içe sözlük yapısında üyelik derecelerine dönüştürür.

* **`mamdani_cikarim(uyelikler, gogus_agrisi, yas=35)`:** 11 adet klinik `IF-THEN` kuralını işletir; hipotermi, göğüs ağrısı, 65 yaş üstü risk faktörü ve laboratuvar `troponin` yüksekliğini çıkarıma dahil eder.

* **`cikti_uyeligi(x, etiket)` ve `centroid_hesapla(kesilmis_kumeler)`:** Çıktı kümelerini $\alpha$ değerleriyle kırparak birleştirir ve $[0, 100]$ aralığında ağırlık merkezi hesabı yapar; sıfır bölünme veya taşma durumlarına karşı `[0.0, 100.0]` sınır koruması uygular.

* **`risk_seviyesi_bul(puan)` ve `bulanik_triyaj_hesapla(hasta)`:** `SistemOrtak.vaka_analiz_et()` tarafından çağrılan giriş fonksiyonudur. Tüm ara üyelik değerlerini ve `cikti_aktivasyonlari` bilgisini `BulanikSonuc` nesnesi içinde paketleyerek döndürür.