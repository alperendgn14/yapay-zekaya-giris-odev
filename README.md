# ISE 315 - Yapay Zekaya Giriş Ödevi
## Akıllı Hastane ve Otonom Acil Müdahale Sistemi

---

## Ekip Görev Dağılımı ve Dosya Sorumluluk Tablosu

> **!** GitHub üzerinde birleştirme çakışması yaşanmaması için **her ekip üyesi yalnızca kendi satırında belirtilen dosyayı düzenlemelidir.** Ana mimari dosyalarına (`models.py`, `ortak.py`, `main.py`) müdahale edilmemelidir.

| No | İsim Soyisim | Görev / Rol | Düzenlenecek Dosya | Çalışma Dalı (Branch) | Sorumluluk Kapsamı |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Muhammet Alperen Doğan** | Proje Koordinatörü ve Sistem Mimarı | `models.py`, `ortak.py`, `main.py`, `test_senaryolari.py` | `main` | Ortak veri sınıfları, modüller arası veri akışı, PR denetimi ve birleştirme |
| **2** | **Metehan Şahin** | Ajan ve Durum Uzayı Modelleme Uzmanı (PEAS) | `modules/modul1_ajan.py` | `feat/modul1-ajan-graf` | PEAS tablosu, ortam karakterizasyonu ve hastane grafı G=(V,E) |
| **3** | **Hüseyin Sahillioğulları** | Bilgisiz Arama Algoritmaları | `modules/modul2_bilgisiz.py` | `feat/modul2-bilgisiz` | `OPEN`/`CLOSED` listeleriyle BFS, DFS (veya IDS) ve UCS algoritmaları |
| **4** | **Ahmed Al-shakaa** | Bilgili Arama Algoritmaları | `modules/modul2_bilgili.py` | `feat/modul2-bilgili` | Manhattan & Kuş Uçuşu sezgisel fonksiyonları h(n), Greedy ve A* |
| **5** | **Eren Utku Çakar** | Rekabetçi Arama ve Minimax | `modules/modul3_minimax.py` | `feat/modul3-minimax` | Sıfır toplamlı kaynak paylaşım oyun ağacı ve düğüm sayacıyla Minimax |
| **6** | **Yavuz Selim Erim** | Alfa-Beta Budama ve Performans Analizi | `modules/modul3_alfabeta.py` | `feat/modul3-alfabeta` | Statik değerlendirme fonksiyonu, $\alpha-\beta$ budama ve tasarruf oranı |
| **7** | **Said Abou Allail** | Mantıksal Bilgi Tabanı ve IF-THEN Kuralları | `modules/modul4_kurallar.py` | `feat/modul4-bilgi-tabani` | Tıbbi olgular, 15–20 IF-THEN kuralı ve çakışma öncelikleri |
| **8** | **Agah Faruk Küçük** | Çıkarım Motoru ve Açıklama Mekanizması | `modules/modul4_cikarim.py` | `feat/modul4-cikarim` | İleri/Geri zincirleme motoru ve adım adım "Neden-Sonuç" açıklaması |
| **9** | **Yusuf İslam Kaya** | Bulanık Mantık ve Matematiksel Modelleme | `modules/modul5_fuzzy.py` | `feat/modul5-fuzzy` | Üçgen/yamuk üyelik fonksiyonları, Mamdani çıkarımı ve Centroid hesabı |
| **10** | **Zehra Ebrar Erbağ** | Grafik Arayüz, Entegrasyon ve Test | `gui/app.py` | `feat/gui-entegrasyon` | Canlı demo arayüzü, karşılaştırma tabloları ve uçtan uca test |

---

## Kurulum ve Çalıştırma

Projeyi yerel bilgisayarınıza indirip çalıştırmak için kök dizinde aşağıdaki komutları kullanın:

```bash
git clone [https://github.com/alperendgn14/yapay-zekaya-giris-odev.git](https://github.com/alperendgn14/yapay-zekaya-giris-odev.git)
cd yapay-zekaya-giris-odev
python main.py