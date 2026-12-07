# Modül 3 - Rekabetçi Karar Ajanı & Minimax Algoritması (5. Rol)
#Eren Utku Çakar (feat/modul3-minimax)
# Hastanedeki kısıtlı kaynakların (YBÜ yatağı, ameliyathane, cerrahi ekip)
# Acil Triyaj Masası (MAX) ile Planlı Operasyon Yönetimi (MIN) arasındaki
# sıfır toplamlı oyun ağacı üzerinde dağılımını hesaplar.

import time

try:
    # kök dizinden (main.py, test_senaryolari.py) çalıştırıldığında
    from models import HastaneDurumu, KaynakKarari
except ImportError:
    # dosya tek başına çalıştırıldığında üst klasörü import yoluna ekle
    import os
    import sys

    sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
    from models import HastaneDurumu, KaynakKarari


# Modül 1 (HastaneGrafi) ile birebir uyumlu kısa ad / takma ad eşleşmeleri
BIRIM_TAKMA_ADLARI = {
    "POLIKLINIK": "YESIL_ALAN",
    "ACIL_GOZLEM": "SARI_ALAN",
    "YOGUN_BAKIM": "GENEL_YBU",
    "YBU": "GENEL_YBU",
    "AMELIYATHANE": "AMELIYATHANE_1",
    "RESUSITASYON": "KIRMIZI_ALAN",
    "INME_UNITESI": "NOROLOJI_INME",
    "NOROLOJI": "NOROLOJI_INME",
    "DAHILIYE": "DAHILIYE_SERVISI",
}

# Ana kaynak havuzu doluysa ayrı yedek kaynak havuzuna yönlendiren eşleşmeler
# (YBÜ doluysa ekip/monitör havuzlu KIRMIZI_ALAN veya servis havuzlu DAHILIYE_SERVISI)
ALTERNATIF_BIRIMLER = {
    "KARDIYOLOJI_YBU": "KIRMIZI_ALAN",
    "GENEL_YBU": "KIRMIZI_ALAN",
    "NOROLOJI_INME": "DAHILIYE_SERVISI",
    "AMELIYATHANE_1": "KIRMIZI_ALAN",
    "AMELIYATHANE_2": "KIRMIZI_ALAN",
    "DAHILIYE_SERVISI": "SARI_ALAN",
}

AMELIYATHANE_BIRIMLERI = {"AMELIYATHANE_1", "AMELIYATHANE_2"}
YBU_BIRIMLERI = {"KARDIYOLOJI_YBU", "GENEL_YBU", "NOROLOJI_INME"}
KRITIK_ACILIYET_ESIGI = 75.0


def birim_id_duzenle(birim_id):
    """Modül 4'ten gelebilecek küçük harfli veya Türkçe karakterli birim adlarını standartlaştırır."""
    if not birim_id:
        return "SARI_ALAN"

    harfler = {
        "ç": "c", "Ç": "C",
        "ğ": "g", "Ğ": "G",
        "ı": "i", "İ": "I",
        "ö": "o", "Ö": "O",
        "ş": "s", "Ş": "S",
        "ü": "u", "Ü": "U",
    }
    temiz = "_".join(
        "".join(harfler.get(ch, ch) for ch in str(birim_id).strip())
        .replace("-", " ")
        .upper()
        .split()
    )
    return BIRIM_TAKMA_ADLARI.get(temiz, temiz)


class OyunDurumu:
    """
    Minimax ve Alfa-Beta algoritmalarının üzerinde gezeceği oyun ağacı düğümü.
    """

    def __init__(
        self,
        hastane_durumu,
        hedef_birim,
        aciliyet_puani,
        sira="MAX",
        adim=0,
        tahsis_edildi_mi=False,
        atanan_birim=None,
        alternatif_mi=False,
        ertelenen_planli=0,
        ek_acil_karsilanan=0,
        ek_acil_kacirilan=0,
        son_hamle="BASLANGIC",
    ):
        if sira not in ("MAX", "MIN"):
            raise ValueError(f"Geçersiz oyuncu sırası: {sira}. 'MAX' veya 'MIN' olmalıdır.")

        self.hastane_durumu = hastane_durumu
        self.hedef_birim = birim_id_duzenle(hedef_birim)
        self.aciliyet_puani = float(aciliyet_puani)
        self.sira = sira
        self.adim = adim
        self.tahsis_edildi_mi = tahsis_edildi_mi
        self.atanan_birim = atanan_birim
        self.alternatif_mi = alternatif_mi
        self.ertelenen_planli = ertelenen_planli
        self.ek_acil_karsilanan = ek_acil_karsilanan
        self.ek_acil_kacirilan = ek_acil_kacirilan
        self.son_hamle = son_hamle

    def oyun_bitti_mi(self):
        """Kritik hastane kaynakları ve bekleyen planlı ameliyatlar tükendiyse yaprak düğüme gelinmiştir."""
        hd = self.hastane_durumu
        kaynak_bitti = (
            hd.bos_ybu_yatagi <= 0
            and hd.bos_ameliyathane <= 0
            and hd.musait_cerrahi_ekip <= 0
        )
        return kaynak_bitti and hd.planli_ameliyat_sayisi <= 0

    def _kaynak_musait_mi(self, hd, birim):
        """Her kaynak havuzunu (YBÜ, Ameliyathane+Ekip, Kırmızı Alan Ekip, Servis) ayrı kontrol eder."""
        if birim in AMELIYATHANE_BIRIMLERI:
            return hd.bos_ameliyathane > 0 and hd.musait_cerrahi_ekip > 0
        if birim in YBU_BIRIMLERI:
            return hd.bos_ybu_yatagi > 0
        if birim == "KIRMIZI_ALAN":
            return hd.musait_cerrahi_ekip > 0
        # DAHILIYE_SERVISI, SARI_ALAN ve YESIL_ALAN yoğun bakım/ameliyathane havuzunu kilitlemez
        return True

    def _kaynak_dus(self, hd, birim):
        """Tahsis onaylandığında ilgili havuzun kaynağını 1 azaltır."""
        if birim in AMELIYATHANE_BIRIMLERI:
            hd.bos_ameliyathane -= 1
            hd.musait_cerrahi_ekip -= 1
        elif birim in YBU_BIRIMLERI:
            hd.bos_ybu_yatagi -= 1
        elif birim == "KIRMIZI_ALAN":
            hd.musait_cerrahi_ekip -= 1

    def olasi_hamleleri_getir(self):
        """Sıradaki oyuncunun yapabileceği tüm geçerli hamleleri yeni OyunDurumu olarak üretir."""
        cocuklar = []
        hd = self.hastane_durumu

        # --- MAX OYUNCUSU: ACİL VAKA TRİYAJ MASASI ---
        if self.sira == "MAX":
            if self.adim == 0:
                ana_musait = self._kaynak_musait_mi(hd, self.hedef_birim)

                # 1. Hamle: Doğrudan hedef birime tahsis
                if ana_musait:
                    yeni_hd = hd.kopyala()
                    self._kaynak_dus(yeni_hd, self.hedef_birim)
                    cocuklar.append(
                        OyunDurumu(
                            yeni_hd, self.hedef_birim, self.aciliyet_puani,
                            "MIN", self.adim + 1, True, self.hedef_birim, False,
                            self.ertelenen_planli, self.ek_acil_karsilanan,
                            self.ek_acil_kacirilan, f"DOGRUDAN_TAHSIS:{self.hedef_birim}"
                        )
                    )

                # 2. Hamle: Ana birim doluysa ayrı kaynak havuzlu alternatif birime yönlendirme
                alt_birim = ALTERNATIF_BIRIMLER.get(self.hedef_birim)
                if not ana_musait and alt_birim and self._kaynak_musait_mi(hd, alt_birim):
                    yeni_hd = hd.kopyala()
                    self._kaynak_dus(yeni_hd, alt_birim)
                    cocuklar.append(
                        OyunDurumu(
                            yeni_hd, self.hedef_birim, self.aciliyet_puani,
                            "MIN", self.adim + 1, True, alt_birim, True,
                            self.ertelenen_planli, self.ek_acil_karsilanan,
                            self.ek_acil_kacirilan, f"ALTERNATIF_TAHSIS:{alt_birim}"
                        )
                    )

                # 3. Hamle: Salon doluysa yalnızca KRİTİK vakada ve MÜSAİT CERRAHİ EKİP varsa planlı operasyonu ertele
                if (
                    self.hedef_birim in AMELIYATHANE_BIRIMLERI
                    and hd.bos_ameliyathane <= 0
                    and hd.musait_cerrahi_ekip > 0
                    and hd.planli_ameliyat_sayisi > 0
                    and self.aciliyet_puani >= KRITIK_ACILIYET_ESIGI
                ):
                    yeni_hd = hd.kopyala()
                    yeni_hd.planli_ameliyat_sayisi -= 1
                    yeni_hd.musait_cerrahi_ekip -= 1
                    cocuklar.append(
                        OyunDurumu(
                            yeni_hd, self.hedef_birim, self.aciliyet_puani,
                            "MIN", self.adim + 1, True, self.hedef_birim, False,
                            self.ertelenen_planli + 1, self.ek_acil_karsilanan,
                            self.ek_acil_kacirilan, f"PLANLI_ERTELE:{self.hedef_birim}"
                        )
                    )

                # 4. Hamle: Tahsisi reddet / hastayı beklemeye al
                cocuklar.append(
                    OyunDurumu(
                        hd.kopyala(), self.hedef_birim, self.aciliyet_puani,
                        "MIN", self.adim + 1, False, None, False,
                        self.ertelenen_planli, self.ek_acil_karsilanan,
                        self.ek_acil_kacirilan, "REDDET_BEKLET"
                    )
                )

            else:
                # Sonraki MAX katmanları (adim >= 2): Gelecekteki olası kritik vakaları karşılama öngörüsü
                if hd.bos_ybu_yatagi > 0:
                    yeni_hd = hd.kopyala()
                    yeni_hd.bos_ybu_yatagi -= 1
                    cocuklar.append(
                        OyunDurumu(
                            yeni_hd, self.hedef_birim, self.aciliyet_puani,
                            "MIN", self.adim + 1, self.tahsis_edildi_mi, self.atanan_birim,
                            self.alternatif_mi, self.ertelenen_planli,
                            self.ek_acil_karsilanan + 1, self.ek_acil_kacirilan, "EK_ACIL_YBU"
                        )
                    )
                if hd.bos_ameliyathane > 0 and hd.musait_cerrahi_ekip > 0:
                    yeni_hd = hd.kopyala()
                    yeni_hd.bos_ameliyathane -= 1
                    yeni_hd.musait_cerrahi_ekip -= 1
                    cocuklar.append(
                        OyunDurumu(
                            yeni_hd, self.hedef_birim, self.aciliyet_puani,
                            "MIN", self.adim + 1, self.tahsis_edildi_mi, self.atanan_birim,
                            self.alternatif_mi, self.ertelenen_planli,
                            self.ek_acil_karsilanan + 1, self.ek_acil_kacirilan, "EK_ACIL_CERRAHI"
                        )
                    )
                cocuklar.append(
                    OyunDurumu(
                        hd.kopyala(), self.hedef_birim, self.aciliyet_puani,
                        "MIN", self.adim + 1, self.tahsis_edildi_mi, self.atanan_birim,
                        self.alternatif_mi, self.ertelenen_planli,
                        self.ek_acil_karsilanan, self.ek_acil_kacirilan + 1, "MAX_BEKLE"
                    )
                )

        # --- MIN OYUNCUSU: PLANLI OPERASYON YÖNETİMİ ---
        else:
            if hd.planli_ameliyat_sayisi > 0 and hd.bos_ameliyathane > 0 and hd.musait_cerrahi_ekip > 0:
                yeni_hd = hd.kopyala()
                yeni_hd.planli_ameliyat_sayisi -= 1
                yeni_hd.bos_ameliyathane -= 1
                yeni_hd.musait_cerrahi_ekip -= 1
                cocuklar.append(
                    OyunDurumu(
                        yeni_hd, self.hedef_birim, self.aciliyet_puani,
                        "MAX", self.adim + 1, self.tahsis_edildi_mi, self.atanan_birim,
                        self.alternatif_mi, self.ertelenen_planli,
                        self.ek_acil_karsilanan, self.ek_acil_kacirilan, "PLANLI_AMELIYAT_BASLAT"
                    )
                )

            if hd.planli_ameliyat_sayisi > 0 and hd.bos_ybu_yatagi > 0:
                yeni_hd = hd.kopyala()
                yeni_hd.planli_ameliyat_sayisi -= 1
                yeni_hd.bos_ybu_yatagi -= 1
                cocuklar.append(
                    OyunDurumu(
                        yeni_hd, self.hedef_birim, self.aciliyet_puani,
                        "MAX", self.adim + 1, self.tahsis_edildi_mi, self.atanan_birim,
                        self.alternatif_mi, self.ertelenen_planli,
                        self.ek_acil_karsilanan, self.ek_acil_kacirilan, "PLANLI_YBU_REZERVE"
                    )
                )

            cocuklar.append(
                OyunDurumu(
                    hd.kopyala(), self.hedef_birim, self.aciliyet_puani,
                    "MAX", self.adim + 1, self.tahsis_edildi_mi, self.atanan_birim,
                    self.alternatif_mi, self.ertelenen_planli,
                    self.ek_acil_karsilanan, self.ek_acil_kacirilan, "MIN_BEKLE"
                )
            )

        return cocuklar


def yedek_statik_degerlendir(durum):
    """
    Yaprak düğümlerdeki klinik faydayı sıfır toplamlı mantıkla hesaplayan değerlendirme fonksiyonu.
    """
    hd = durum.hastane_durumu

    if durum.aciliyet_puani >= 75:
        agirlik = 1.8
    elif durum.aciliyet_puani >= 50:
        agirlik = 1.3
    elif durum.aciliyet_puani >= 25:
        agirlik = 1.0
    else:
        agirlik = 0.7

    skor = 0.0

    if durum.tahsis_edildi_mi:
        skor += durum.aciliyet_puani * agirlik
        if durum.alternatif_mi:
            skor -= 12.0
    else:
        skor -= durum.aciliyet_puani * agirlik * 1.3

    # Planlı ameliyat erteleme cezası yüksek tutularak yalnızca kritik vakalarda anlamlı kılınır
    skor -= durum.ertelenen_planli * 65.0

    # İleri derinliklerde (adim >= 2) gelecek acil vakaları karşılama ödülü / kaçırma cezası
    skor += durum.ek_acil_karsilanan * 28.0
    skor -= durum.ek_acil_kacirilan * 12.0

    # Kalan serbest kapasite ve bekleyen planlı operasyon yükü
    skor += (hd.bos_ybu_yatagi * 10.0) + (hd.bos_ameliyathane * 12.0) + (hd.musait_cerrahi_ekip * 8.0)
    skor -= hd.planli_ameliyat_sayisi * 6.0

    return round(skor, 2)


def minimax_hesapla(durum, derinlik, maximizing_mi=None, degerlendir_fonk=None, sayac=None):
    """
    Saf Minimax özyinelemeli arama algoritması.
    derinlik <= 0 ve durum.sira tutarlılık kontrollerini içerir.
    """
    if degerlendir_fonk is None:
        degerlendir_fonk = yedek_statik_degerlendir
    if sayac is None:
        sayac = {"dugum_sayisi": 0}

    if durum.sira not in ("MAX", "MIN"):
        raise ValueError(f"Geçersiz durum sırası: {durum.sira}")

    # maximizing_mi verilmemişse veya durum.sira ile çelişiyorsa durum.sira esas alınır
    aktif_max_mi = (durum.sira == "MAX") if maximizing_mi is None else bool(maximizing_mi)
    if aktif_max_mi != (durum.sira == "MAX"):
        aktif_max_mi = (durum.sira == "MAX")

    sayac["dugum_sayisi"] += 1

    if derinlik <= 0 or durum.oyun_bitti_mi():
        return degerlendir_fonk(durum), None

    olasi_durumlar = durum.olasi_hamleleri_getir()
    en_iyi_cocuk = None

    if aktif_max_mi:
        en_yuksek_puan = float("-inf")
        for cocuk in olasi_durumlar:
            puan, _ = minimax_hesapla(cocuk, derinlik - 1, False, degerlendir_fonk, sayac)
            if puan > en_yuksek_puan:
                en_yuksek_puan = puan
                en_iyi_cocuk = cocuk
        return en_yuksek_puan, en_iyi_cocuk
    else:
        en_dusuk_puan = float("inf")
        for cocuk in olasi_durumlar:
            puan, _ = minimax_hesapla(cocuk, derinlik - 1, True, degerlendir_fonk, sayac)
            if puan < en_dusuk_puan:
                en_dusuk_puan = puan
                en_iyi_cocuk = cocuk
        return en_dusuk_puan, en_iyi_cocuk


def kaynak_tahsis_et(hastane_durumu, aciliyet_puani, hedef_birim, derinlik=4):
    """modul3_minimax.py tek başına test edildiğinde ortak.py imzasıyla çalışır."""
    kok_durum = OyunDurumu(
        hastane_durumu=hastane_durumu.kopyala(),
        hedef_birim=hedef_birim,
        aciliyet_puani=aciliyet_puani,
        sira="MAX",
        adim=0,
    )

    sayac = {"dugum_sayisi": 0}
    fayda_puani, secilen = minimax_hesapla(
        kok_durum, derinlik, True, yedek_statik_degerlendir, sayac
    )

    if secilen is not None and secilen.tahsis_edildi_mi:
        hastane_durumu.bos_ybu_yatagi = secilen.hastane_durumu.bos_ybu_yatagi
        hastane_durumu.bos_ameliyathane = secilen.hastane_durumu.bos_ameliyathane
        hastane_durumu.musait_cerrahi_ekip = secilen.hastane_durumu.musait_cerrahi_ekip
        hastane_durumu.planli_ameliyat_sayisi = secilen.hastane_durumu.planli_ameliyat_sayisi
        return KaynakKarari(
            True, secilen.atanan_birim, fayda_puani,
            sayac["dugum_sayisi"], sayac["dugum_sayisi"]
        )

    return KaynakKarari(
        False, None, fayda_puani,
        sayac["dugum_sayisi"], sayac["dugum_sayisi"]
    )


if __name__ == "__main__":
    print("=" * 78)
    print("MODÜL 3 - REKABETÇİ KARAR AJANI (MİNİMAX) DOĞRULAMA RAPORU")
    print("=" * 78)

    # 1. Ardışık vaka + ayrı yedek havuz testi
    hastane = HastaneDurumu(
        bos_ybu_yatagi=1,
        bos_ameliyathane=1,
        musait_cerrahi_ekip=2,
        planli_ameliyat_sayisi=3,
    )

    senaryolar = [
        ("H-001 (Kritik - Ali Veli)", 92.0, "kardiyoloji_ybu"),
        ("H-002 (Orta - Ayşe Demir)", 54.0, "DAHILIYE_SERVISI"),
        ("H-003 (Düşük - Mehmet Kaya)", 18.0, "YESIL_ALAN"),
        ("H-004 (YBÜ Dolu -> Ayrı Yedek Havuz)", 88.0, "GENEL_YBU"),
    ]

    for vaka_adi, puan, hedef in senaryolar:
        baslangic = time.perf_counter()
        karar = kaynak_tahsis_et(hastane, aciliyet_puani=puan, hedef_birim=hedef, derinlik=4)
        sure_ms = round((time.perf_counter() - baslangic) * 1000, 4)
        print(f"\nVaka: {vaka_adi} | İstenen: {hedef} | Aciliyet: {puan}")
        print(
            f"  Tahsis: {karar.tahsis_edildi_mi} | Atanan: {karar.atanan_birim} | "
            f"Fayda: {karar.fayda_puani} | Düğüm: {karar.minimax_dugum_sayisi} | Süre: {sure_ms:.4f} ms"
        )
        print(
            f"  Kalan -> YBÜ: {hastane.bos_ybu_yatagi}, Ameliyathane: {hastane.bos_ameliyathane}, "
            f"Ekip: {hastane.musait_cerrahi_ekip}, Planlı: {hastane.planli_ameliyat_sayisi}"
        )

    # 2. Sınır durum testleri: (0,0,0,2) ekip kontrolü ve 20/100 aciliyet erteleme kontrolü
    print("\n" + "-" * 78)
    print("SINIR DURUM TESTLERİ (Ekip Kontrolü & Düşük Aciliyet Erteleme Kontrolü)")
    print("-" * 78)

    sifir_ekip_hastane = HastaneDurumu(0, 0, 0, 2)
    k_ekip = kaynak_tahsis_et(sifir_ekip_hastane, 95.0, "AMELIYATHANE_1", derinlik=4)
    print(f"(0,0,0,2) 0 Ekip Testi -> Tahsis: {k_ekip.tahsis_edildi_mi} | Atanan: {k_ekip.atanan_birim} (Beklenen: False, None)")

    dusuk_aciliyet_hastane = HastaneDurumu(0, 0, 2, 2)
    k_dusuk = kaynak_tahsis_et(dusuk_aciliyet_hastane, 20.0, "AMELIYATHANE_1", derinlik=4)
    print(f"20/100 Aciliyet Testi -> Tahsis: {k_dusuk.tahsis_edildi_mi} | Atanan: {k_dusuk.atanan_birim} | Kalan Planlı: {dusuk_aciliyet_hastane.planli_ameliyat_sayisi} (Beklenen: Planlı=2)")

    # 3. Derinlik duyarlılığı testi (d=2 vs d=4)
    for d in (2, 4):
        h_derinlik = HastaneDurumu(1, 1, 1, 2)
        k_d = kaynak_tahsis_et(h_derinlik, 78.0, "GENEL_YBU", derinlik=d)
        print(f"Derinlik d={d} -> Karar: {k_d.atanan_birim} | Fayda: {k_d.fayda_puani} | Düğüm: {k_d.minimax_dugum_sayisi}")