# ahmed'in kısmı - Modül 2: Bilgili (Sezgisel) Arama
# Greedy Best-First Search ve A* algoritmaları.
# Sezgisel fonksiyonlar: Manhattan ve Kuş Uçuşu (SLD / Öklid) mesafesi.
#
# Graf bilgisi metehan'ın HastaneGrafi sınıfından alınıyor:
#   graf.id_duzenle(id)       -> "acil_giris" gibi yazımları "ACIL_GIRIS" yapar
#   graf.komsulari_getir(id)  -> [(komsu_id, maliyet), ...]
#   graf.dugum_getir(id)      -> Dugum nesnesi (x, y, kat bilgisi)
#
# Her fonksiyon models.py içindeki AramaSonucu nesnesini döndürür.

import heapq
import math
import time

from models import AramaSonucu

# Katlar arası geçişte h(n)'e eklenen alt sınır.
# En hızlı asansör (ACIL_ASANSOR) kat başına 10 maliyetli olduğu için 10 seçildi.
# 10'dan büyük seçilirse h(n) gerçek maliyeti geçebilir ve A* optimum yolu kaçırabilir.
KAT_CARPANI = 10


# ---------------------------------------------------------------------------
# 1) SEZGİSEL FONKSİYONLAR h(n)
# ---------------------------------------------------------------------------

def manhattan_mesafesi(dugum, hedef_dugum, kat_carpani=KAT_CARPANI):
    """h(n) = |x1 - x2| + |y1 - y2| + |kat1 - kat2| * kat_carpani

    Hastane koridorları çoğunlukla dik açılı olduğu için Manhattan uygun bir metriktir.
    Kenar maliyetleri en az Manhattan mesafesi kadar olduğundan h(n) gerçek
    maliyeti geçmez (kabul edilebilir / admissible).
    """
    yatay = abs(dugum.x - hedef_dugum.x) + abs(dugum.y - hedef_dugum.y)
    dikey = abs(dugum.kat - hedef_dugum.kat) * kat_carpani
    return yatay + dikey


def kus_ucusu_mesafesi(dugum, hedef_dugum, kat_carpani=KAT_CARPANI):
    """h(n) = sqrt((x1 - x2)^2 + (y1 - y2)^2) + |kat1 - kat2| * kat_carpani

    Kuş uçuşu (Öklid) mesafesi her zaman Manhattan'dan küçük veya eşittir.
    Bu yüzden o da kabul edilebilirdir ama hedefi daha zayıf tahmin eder,
    A* biraz daha fazla düğüm genişletebilir.
    """
    yatay = math.sqrt((dugum.x - hedef_dugum.x) ** 2 + (dugum.y - hedef_dugum.y) ** 2)
    dikey = abs(dugum.kat - hedef_dugum.kat) * kat_carpani
    return yatay + dikey


# isimden fonksiyona erişmek için sözlük (GUI'de seçim kutusu için de kullanılabilir)
SEZGISEL_FONKSIYONLAR = {
    "manhattan": manhattan_mesafesi,
    "kus_ucusu": kus_ucusu_mesafesi,
}


def sezgisel_hesapla(graf, dugum_id, hedef_id, yontem="manhattan"):
    """Verilen düğüm için h(n) değerini döndürür."""
    if yontem not in SEZGISEL_FONKSIYONLAR:
        raise ValueError(f"Bilinmeyen sezgisel yöntem: {yontem}")
    dugum = graf.dugum_getir(dugum_id)
    hedef_dugum = graf.dugum_getir(hedef_id)
    return SEZGISEL_FONKSIYONLAR[yontem](dugum, hedef_dugum)


# ---------------------------------------------------------------------------
# 2) YARDIMCI FONKSİYONLAR
# ---------------------------------------------------------------------------

def _rotayi_olustur(ebeveyn, hedef):
    """Hedeften başlayıp ebeveyn sözlüğünü geriye takip ederek rotayı çıkarır."""
    rota = []
    dugum = hedef
    while dugum is not None:
        rota.append(dugum)
        dugum = ebeveyn[dugum]
    rota.reverse()
    return rota


def _sonuc_olustur(algoritma_adi, rota, maliyet, genisletilen, baslangic_zamani, closed_sirasi):
    """AramaSonucu nesnesini oluşturur, süreyi milisaniye olarak hesaplar."""
    sure_ms = round((time.perf_counter() - baslangic_zamani) * 1000, 4)
    sonuc = AramaSonucu(
        algoritma_adi=algoritma_adi,
        rota=rota,
        toplam_maliyet=maliyet,
        genisletilen_dugum_sayisi=genisletilen,
        islem_suresi_ms=sure_ms,
    )
    # models.py'ye dokunmadan ek bilgi: genişletilme sırası (rapor ve GUI için)
    sonuc.closed_listesi = closed_sirasi
    return sonuc


# ---------------------------------------------------------------------------
# 3) GREEDY BEST-FIRST SEARCH   ->   f(n) = h(n)
# ---------------------------------------------------------------------------

def greedy_ara(graf, baslangic, hedef, sezgisel="manhattan",
               sadece_sedye_uygun=True, steril_izin=True):
    """Açgözlü En İyi Öncelikli Arama.

    OPEN listesinden her zaman h(n) değeri EN KÜÇÜK düğümü seçer.
    Yani sadece "hedefe ne kadar yakın görünüyorum" sorusuna bakar,
    şimdiye kadar ödenen yol maliyetini g(n) dikkate almaz.
    Hızlıdır ama en düşük maliyetli yolu garanti ETMEZ.
    """
    baslangic_zamani = time.perf_counter()
    algoritma_adi = f"Greedy ({sezgisel})"

    baslangic = graf.id_duzenle(baslangic)
    hedef = graf.id_duzenle(hedef)

    # geçersiz düğüm gelirse boş sonuç dön
    if graf.dugum_getir(baslangic) is None or graf.dugum_getir(hedef) is None:
        return _sonuc_olustur(algoritma_adi, [], float("inf"), 0, baslangic_zamani, [])

    # OPEN: öncelik kuyruğu (heap). Eleman: (h, sira_no, dugum_id)
    # sira_no eşit h değerlerinde ilk eklenenin önce çıkmasını sağlar.
    sira_no = 0
    open_listesi = [(sezgisel_hesapla(graf, baslangic, hedef, sezgisel), sira_no, baslangic)]
    open_kumesi = {baslangic}       # OPEN'da olanları hızlı kontrol etmek için

    closed_kumesi = set()           # CLOSED: genişletilmiş düğümler
    closed_sirasi = []              # genişletilme sırası (raporlama)

    ebeveyn = {baslangic: None}     # rota için: dugum -> geldiği düğüm
    g_degeri = {baslangic: 0}       # sadece raporlamak için gerçek maliyet

    while open_listesi:
        _, _, mevcut = heapq.heappop(open_listesi)
        open_kumesi.discard(mevcut)

        # hedef testi düğüm OPEN'dan çıkarken yapılır
        if mevcut == hedef:
            rota = _rotayi_olustur(ebeveyn, hedef)
            return _sonuc_olustur(algoritma_adi, rota, g_degeri[hedef],
                                  len(closed_sirasi), baslangic_zamani, closed_sirasi)

        # düğümü genişlet ve CLOSED'a ekle
        closed_kumesi.add(mevcut)
        closed_sirasi.append(mevcut)

        for komsu, maliyet in graf.komsulari_getir(mevcut, sadece_sedye_uygun, steril_izin):
            # daha önce görülen (OPEN veya CLOSED) düğüm tekrar eklenmez
            if komsu in closed_kumesi or komsu in open_kumesi:
                continue
            ebeveyn[komsu] = mevcut
            g_degeri[komsu] = g_degeri[mevcut] + maliyet
            sira_no += 1
            h = sezgisel_hesapla(graf, komsu, hedef, sezgisel)
            heapq.heappush(open_listesi, (h, sira_no, komsu))
            open_kumesi.add(komsu)

    # OPEN boşaldı ve hedef bulunamadı -> yol yok
    return _sonuc_olustur(algoritma_adi, [], float("inf"),
                          len(closed_sirasi), baslangic_zamani, closed_sirasi)


# ---------------------------------------------------------------------------
# 4) A* ARAMA   ->   f(n) = g(n) + h(n)
# ---------------------------------------------------------------------------

def a_star_ara(graf, baslangic, hedef, sezgisel="manhattan",
               sadece_sedye_uygun=True, steril_izin=True):
    """A* Algoritması.

    f(n) = g(n) + h(n)
      g(n): başlangıçtan n'ye kadar ödenen gerçek yol maliyeti
      h(n): n'den hedefe tahmini kalan maliyet (sezgisel)

    h(n) kabul edilebilir (gerçek maliyeti geçmeyen) olduğu sürece
    A* en düşük maliyetli yolu bulmayı garanti eder.
    """
    baslangic_zamani = time.perf_counter()
    algoritma_adi = f"A* ({sezgisel})"

    baslangic = graf.id_duzenle(baslangic)
    hedef = graf.id_duzenle(hedef)

    if graf.dugum_getir(baslangic) is None or graf.dugum_getir(hedef) is None:
        return _sonuc_olustur(algoritma_adi, [], float("inf"), 0, baslangic_zamani, [])

    # OPEN: (f, h, sira_no, dugum_id)
    # f eşitse h'si küçük olan (hedefe daha yakın) önce seçilir.
    sira_no = 0
    h0 = sezgisel_hesapla(graf, baslangic, hedef, sezgisel)
    open_listesi = [(h0, h0, sira_no, baslangic)]

    closed_kumesi = set()
    closed_sirasi = []

    g_degeri = {baslangic: 0}       # şu ana kadar bulunan en iyi g(n)
    ebeveyn = {baslangic: None}

    while open_listesi:
        _, _, _, mevcut = heapq.heappop(open_listesi)

        # aynı düğüm OPEN'a daha iyi g ile tekrar eklenmiş olabilir,
        # eski (kötü) kopyası çıkarsa atla
        if mevcut in closed_kumesi:
            continue

        if mevcut == hedef:
            rota = _rotayi_olustur(ebeveyn, hedef)
            return _sonuc_olustur(algoritma_adi, rota, g_degeri[hedef],
                                  len(closed_sirasi), baslangic_zamani, closed_sirasi)

        closed_kumesi.add(mevcut)
        closed_sirasi.append(mevcut)

        for komsu, maliyet in graf.komsulari_getir(mevcut, sadece_sedye_uygun, steril_izin):
            if komsu in closed_kumesi:
                continue

            yeni_g = g_degeri[mevcut] + maliyet

            # komşuya daha ucuz bir yol bulduysak kaydı güncelle ve OPEN'a ekle
            if komsu not in g_degeri or yeni_g < g_degeri[komsu]:
                g_degeri[komsu] = yeni_g
                ebeveyn[komsu] = mevcut
                h = sezgisel_hesapla(graf, komsu, hedef, sezgisel)
                sira_no += 1
                heapq.heappush(open_listesi, (yeni_g + h, h, sira_no, komsu))

    return _sonuc_olustur(algoritma_adi, [], float("inf"),
                          len(closed_sirasi), baslangic_zamani, closed_sirasi)


# ---------------------------------------------------------------------------
# 5) KARŞILAŞTIRMA (rapor ve GUI tablosu için)
# ---------------------------------------------------------------------------

def bilgili_aramalari_karsilastir(graf, baslangic, hedef):
    """Greedy ve A*'ı iki sezgiselle de çalıştırıp sonuç listesini döndürür."""
    sonuclar = []
    for yontem in SEZGISEL_FONKSIYONLAR:
        sonuclar.append(greedy_ara(graf, baslangic, hedef, sezgisel=yontem))
        sonuclar.append(a_star_ara(graf, baslangic, hedef, sezgisel=yontem))
    return sonuclar


def sonuclari_yazdir(sonuclar):
    """Sonuçları konsola tablo şeklinde basar."""
    print(f"{'Algoritma':<22}{'Maliyet':>9}{'Genişletilen':>14}{'Süre (ms)':>12}  Rota")
    print("-" * 110)
    for s in sonuclar:
        print(f"{s.algoritma_adi:<22}{s.toplam_maliyet:>9}{s.genisletilen_dugum_sayisi:>14}"
              f"{s.islem_suresi_ms:>12}  {' -> '.join(s.rota)}")


# Proje kök dizininden çalıştırmak için:  python -m modules.modul2_bilgili
if __name__ == "__main__":
    from modules.modul1_ajan import varsayilan_graf_olustur

    graf = varsayilan_graf_olustur()
    senaryolar = [
        ("acil_giris", "AMELIYATHANE_1"),
        ("ACIL_GIRIS", "KARDIYOLOJI_YBU"),
        ("ECZANE_ROBOT_USSU", "KIRMIZI_ALAN"),
        ("ACIL_GIRIS", "NOROLOJI_INME"),
    ]
    for bas, hed in senaryolar:
        print(f"\n=== {bas} -> {hed} ===")
        sonuclari_yazdir(bilgili_aramalari_karsilastir(graf, bas, hed))
