# Modül 2 - Bilgisiz Arama Algoritmaları (BFS, DFS, UCS)
# Hüseyin Sahillioğulları (feat/modul2-bilgisiz)
#
# HastaneGrafi üzerinde OPEN ve CLOSED listeleri ile
# Genişlik Öncelikli (BFS), Derinlik Öncelikli (DFS) ve
# Eşit Maliyetli Arama (UCS) algoritmaları.

import time

try:
    # kök dizinden (main.py, test_senaryolari.py) çalıştırıldığında
    from models import AramaSonucu
except ImportError:
    # dosya tek başına çalıştırıldığında üst klasörü import yoluna ekle
    import os
    import sys

    sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
    from models import AramaSonucu


# --- Sıfırdan Temel Veri Yapıları (OPEN Listesi İçin) ---

class Kuyruk:
    """BFS için FIFO (ilk giren ilk çıkar) kuyruk yapısı."""

    def __init__(self):
        self._elemanlar = []
        self._bas = 0

    def ekle(self, eleman):
        self._elemanlar.append(eleman)

    def cikar(self):
        if self.bos_mu():
            raise IndexError("Boş kuyruktan eleman çıkarılamaz.")
        eleman = self._elemanlar[self._bas]
        self._bas += 1
        # baştaki kullanılmış kısım büyürse listeyi temizle
        if self._bas > 64 and self._bas * 2 >= len(self._elemanlar):
            self._elemanlar = self._elemanlar[self._bas:]
            self._bas = 0
        return eleman

    def bos_mu(self):
        return self._bas >= len(self._elemanlar)


class Yigin:
    """DFS için LIFO (son giren ilk çıkar) yığın yapısı."""

    def __init__(self):
        self._elemanlar = []

    def ekle(self, eleman):
        self._elemanlar.append(eleman)

    def cikar(self):
        if self.bos_mu():
            raise IndexError("Boş yığından eleman çıkarılamaz.")
        return self._elemanlar.pop()

    def bos_mu(self):
        return len(self._elemanlar) == 0


class OncelikKuyrugu:
    """UCS için sıfırdan ikili min-heap tabanlı öncelik kuyruğu."""

    def __init__(self):
        self._heap = []

    def ekle(self, eleman):
        self._heap.append(eleman)
        self._yukari_tasi(len(self._heap) - 1)

    def cikar(self):
        if self.bos_mu():
            raise IndexError("Boş öncelik kuyruğundan eleman çıkarılamaz.")
        en_kucuk = self._heap[0]
        son = self._heap.pop()
        if self._heap:
            self._heap[0] = son
            self._asagi_tasi(0)
        return en_kucuk

    def bos_mu(self):
        return len(self._heap) == 0

    def _yukari_tasi(self, indeks):
        while indeks > 0:
            ebeveyn = (indeks - 1) // 2
            if self._heap[indeks] < self._heap[ebeveyn]:
                self._heap[indeks], self._heap[ebeveyn] = self._heap[ebeveyn], self._heap[indeks]
                indeks = ebeveyn
            else:
                break

    def _asagi_tasi(self, indeks):
        boyut = len(self._heap)
        while True:
            sol = 2 * indeks + 1
            sag = 2 * indeks + 2
            en_kucuk = indeks

            if sol < boyut and self._heap[sol] < self._heap[en_kucuk]:
                en_kucuk = sol
            if sag < boyut and self._heap[sag] < self._heap[en_kucuk]:
                en_kucuk = sag

            if en_kucuk != indeks:
                self._heap[indeks], self._heap[en_kucuk] = self._heap[en_kucuk], self._heap[indeks]
                indeks = en_kucuk
            else:
                break


# --- Yardımcı Fonksiyonlar ---

def _dugumleri_hazirla(graf, baslangic_id, hedef_id):
    """Düğüm ID'lerini standartlaştırır ve grafta var olup olmadıklarını kontrol eder."""
    if graf is None:
        return None, None

    baslangic = graf.id_duzenle(baslangic_id)
    hedef = graf.id_duzenle(hedef_id)

    if graf.dugum_getir(baslangic) is None or graf.dugum_getir(hedef) is None:
        return None, None
    return baslangic, hedef


def _rota_olustur(ebeveyn, hedef):
    """Ebeveyn sözlüğünden geriye doğru giderek başlangıç->hedef rotasını çıkarır."""
    rota = []
    su_anki = hedef
    while su_anki is not None:
        rota.append(su_anki)
        su_anki = ebeveyn.get(su_anki)
    rota.reverse()
    return rota


def _rota_maliyeti_hesapla(graf, rota, sadece_sedye_uygun=True, steril_izin=True):
    """Bulunan rotadaki kenar maliyetlerinin toplamını g(n) olarak hesaplar."""
    toplam = 0
    for i in range(len(rota) - 1):
        kenar_maliyeti = graf.maliyet_getir(
            rota[i],
            rota[i + 1],
            sadece_sedye_uygun=sadece_sedye_uygun,
            steril_izin=steril_izin,
        )
        if kenar_maliyeti is None:
            return float("inf")
        toplam += kenar_maliyeti
    return round(toplam, 2) if isinstance(toplam, float) else toplam


def _sonuc_uret(algoritma_adi, rota, toplam_maliyet, genisletilen_sayisi, baslangic_zamani):
    """Süreyi milisaniye cinsinden hesaplayıp standart AramaSonucu nesnesi döndürür."""
    sure_ms = round((time.perf_counter() - baslangic_zamani) * 1000, 4)
    if toplam_maliyet != float("inf") and isinstance(toplam_maliyet, float):
        toplam_maliyet = round(toplam_maliyet, 2)
    return AramaSonucu(
        algoritma_adi=algoritma_adi,
        rota=rota,
        toplam_maliyet=toplam_maliyet,
        genisletilen_dugum_sayisi=genisletilen_sayisi,
        islem_suresi_ms=sure_ms,
    )


# --- Bilgisiz Arama Algoritmaları ---

def bfs_ara(graf, baslangic_id, hedef_id, sadece_sedye_uygun=True, steril_izin=True):
    """Genişlik Öncelikli Arama (BFS): Kenar maliyetine bakmadan en az adımlı rotayı bulur."""
    baslangic_zamani = time.perf_counter()
    baslangic, hedef = _dugumleri_hazirla(graf, baslangic_id, hedef_id)
    if baslangic is None:
        return _sonuc_uret("BFS", [], float("inf"), 0, baslangic_zamani)

    # OPEN (FIFO kuyruk) ve CLOSED (genişletilen düğümler)
    open_kuyruk = Kuyruk()
    open_kumesi = set()
    closed_listesi = []
    closed_kumesi = set()
    ebeveyn = {baslangic: None}

    open_kuyruk.ekle(baslangic)
    open_kumesi.add(baslangic)

    while not open_kuyruk.bos_mu():
        mevcut = open_kuyruk.cikar()
        open_kumesi.discard(mevcut)

        closed_listesi.append(mevcut)
        closed_kumesi.add(mevcut)

        if mevcut == hedef:
            rota = _rota_olustur(ebeveyn, hedef)
            maliyet = _rota_maliyeti_hesapla(
                graf, rota, sadece_sedye_uygun=sadece_sedye_uygun, steril_izin=steril_izin
            )
            return _sonuc_uret("BFS", rota, maliyet, len(closed_listesi), baslangic_zamani)

        for komsu_id, _ in graf.komsulari_getir(
            mevcut, sadece_sedye_uygun=sadece_sedye_uygun, steril_izin=steril_izin
        ):
            if komsu_id not in closed_kumesi and komsu_id not in open_kumesi:
                ebeveyn[komsu_id] = mevcut
                open_kuyruk.ekle(komsu_id)
                open_kumesi.add(komsu_id)

    return _sonuc_uret("BFS", [], float("inf"), len(closed_listesi), baslangic_zamani)


def dfs_ara(graf, baslangic_id, hedef_id, sadece_sedye_uygun=True, steril_izin=True):
    """Derinlik Öncelikli Arama (DFS): Yığın (LIFO) ile derinlemesine rota arar."""
    baslangic_zamani = time.perf_counter()
    baslangic, hedef = _dugumleri_hazirla(graf, baslangic_id, hedef_id)
    if baslangic is None:
        return _sonuc_uret("DFS", [], float("inf"), 0, baslangic_zamani)

    # OPEN (LIFO yığın: (dugum_id, ebeveyn_id)) ve CLOSED
    open_yigin = Yigin()
    closed_listesi = []
    closed_kumesi = set()
    ebeveyn = {}

    open_yigin.ekle((baslangic, None))

    while not open_yigin.bos_mu():
        mevcut, gelinen = open_yigin.cikar()
        if mevcut in closed_kumesi:
            continue

        closed_listesi.append(mevcut)
        closed_kumesi.add(mevcut)
        ebeveyn[mevcut] = gelinen

        if mevcut == hedef:
            rota = _rota_olustur(ebeveyn, hedef)
            maliyet = _rota_maliyeti_hesapla(
                graf, rota, sadece_sedye_uygun=sadece_sedye_uygun, steril_izin=steril_izin
            )
            return _sonuc_uret("DFS", rota, maliyet, len(closed_listesi), baslangic_zamani)

        komsular = graf.komsulari_getir(
            mevcut, sadece_sedye_uygun=sadece_sedye_uygun, steril_izin=steril_izin
        )
        # yığın son giren ilk çıkar olduğu için ilk komşu üste gelsin diye tersten ekliyoruz
        for komsu_id, _ in reversed(komsular):
            if komsu_id not in closed_kumesi:
                open_yigin.ekle((komsu_id, mevcut))

    return _sonuc_uret("DFS", [], float("inf"), len(closed_listesi), baslangic_zamani)


def ucs_ara(graf, baslangic_id, hedef_id, sadece_sedye_uygun=True, steril_izin=True):
    """Eşit Maliyetli Arama (UCS): En düşük toplam maliyetli g(n) optimal rotayı bulur."""
    baslangic_zamani = time.perf_counter()
    baslangic, hedef = _dugumleri_hazirla(graf, baslangic_id, hedef_id)
    if baslangic is None:
        return _sonuc_uret("UCS", [], float("inf"), 0, baslangic_zamani)

    # OPEN (min-heap öncelik kuyruğu: (g_maliyet, sira_no, dugum_id)) ve CLOSED
    open_kuyruk = OncelikKuyrugu()
    closed_listesi = []
    closed_kumesi = set()
    en_iyi_maliyet = {baslangic: 0}
    ebeveyn = {baslangic: None}
    sira = 0

    open_kuyruk.ekle((0, sira, baslangic))

    while not open_kuyruk.bos_mu():
        mevcut_maliyet, _, mevcut = open_kuyruk.cikar()
        if mevcut in closed_kumesi:
            continue

        closed_listesi.append(mevcut)
        closed_kumesi.add(mevcut)

        # UCS'te hedef testi düğüm OPEN'dan çıkarıldığında yapılır (optimalite garantisi)
        if mevcut == hedef:
            rota = _rota_olustur(ebeveyn, hedef)
            return _sonuc_uret("UCS", rota, mevcut_maliyet, len(closed_listesi), baslangic_zamani)

        for komsu_id, kenar_maliyeti in graf.komsulari_getir(
            mevcut, sadece_sedye_uygun=sadece_sedye_uygun, steril_izin=steril_izin
        ):
            if komsu_id in closed_kumesi:
                continue

            yeni_maliyet = mevcut_maliyet + kenar_maliyeti
            if komsu_id not in en_iyi_maliyet or yeni_maliyet < en_iyi_maliyet[komsu_id]:
                en_iyi_maliyet[komsu_id] = yeni_maliyet
                ebeveyn[komsu_id] = mevcut
                sira += 1
                open_kuyruk.ekle((yeni_maliyet, sira, komsu_id))

    return _sonuc_uret("UCS", [], float("inf"), len(closed_listesi), baslangic_zamani)


def bilgisiz_arama_karsilastir(graf, baslangic_id, hedef_id, sadece_sedye_uygun=True, steril_izin=True):
    """Üç bilgisiz arama algoritmasını aynı rota üzerinde çalıştırıp sonuç listesi döndürür."""
    return [
        bfs_ara(graf, baslangic_id, hedef_id, sadece_sedye_uygun=sadece_sedye_uygun, steril_izin=steril_izin),
        dfs_ara(graf, baslangic_id, hedef_id, sadece_sedye_uygun=sadece_sedye_uygun, steril_izin=steril_izin),
        ucs_ara(graf, baslangic_id, hedef_id, sadece_sedye_uygun=sadece_sedye_uygun, steril_izin=steril_izin),
    ]


# tek başına çalıştırıldığında Metehan'ın 3 test haritasında karşılaştırmalı test yap
if __name__ == "__main__":
    from modules.modul1_ajan import test_haritalarini_getir

    print("=" * 78)
    print("MODÜL 2 - BİLGİSİZ ARAMA ALGORİTMALARI (BFS, DFS, UCS) TEST RAPORU")
    print("=" * 78)

    for anahtar, paket in test_haritalarini_getir().items():
        graf = paket["graf"]
        print(f"\n[{anahtar.upper()}] {graf.hastane_adi}")
        print(f"Açıklama: {paket['aciklama']}")

        for baslangic_id, hedef_id in paket["ornek_rotalar"]:
            print(f"\n  Rota: {baslangic_id} -> {hedef_id}")
            sonuclar = bilgisiz_arama_karsilastir(graf, baslangic_id, hedef_id)
            for s in sonuclar:
                if s.rota:
                    yol_metni = " -> ".join(s.rota)
                    print(
                        f"    {s.algoritma_adi:<4} | Maliyet: {s.toplam_maliyet:<6} | "
                        f"Adım: {len(s.rota) - 1:<2} | Genişletilen: {s.genisletilen_dugum_sayisi:<2} | "
                        f"Süre: {s.islem_suresi_ms:.4f} ms"
                    )
                    print(f"           Yol: {yol_metni}")
                else:
                    print(
                        f"    {s.algoritma_adi:<4} | YOL BULUNAMADI | "
                        f"Genişletilen: {s.genisletilen_dugum_sayisi:<2} | Süre: {s.islem_suresi_ms:.4f} ms"
                    )
