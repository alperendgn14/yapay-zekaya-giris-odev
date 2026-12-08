# Modül 3 - Alfa-Beta Budama, Statik Değerlendirme ve Performans Analizi (6. Rol)
# Yavuz Selim Erim
# Eren'in (5. Rol) kurduğu OyunDurumu ağacı üzerinde Alfa-Beta budama
# prosedürünü işletir, nihai statik değerlendirme fonksiyonunu hesaplar ve
# Minimax ile karşılaştırmalı budama performans analizini üretir.

import time

try:
    # kök dizinden (main.py, test_senaryolari.py, ortak.py) çalıştırıldığında
    from models import HastaneDurumu, KaynakKarari
    from modules.modul3_minimax import OyunDurumu, minimax_hesapla
except ImportError:
    # dosya Spyder'da veya modules/ alt klasöründen tek başına çalıştırıldığında
    import os
    import sys

    sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
    from models import HastaneDurumu, KaynakKarari
    from modules.modul3_minimax import OyunDurumu, minimax_hesapla


# ---------------------------------------------------------------------------
# 1) STATİK DEĞERLENDİRME FONKSİYONU (Heuristic Evaluation Function)
# ---------------------------------------------------------------------------

def statik_degerlendir(durum):
    """
    Oyun ağacında derinlik sınırına veya yaprak düğüme ulaşıldığında mevcut
    hastane kaynak dağılımının sıfır toplamlı fayda puanını hesaplar.

    MAX (Acil Triyaj Masası): Acil vakanın kritikliğine göre yüksek skor ister.
    MIN (Planlı Operasyon Yönetimi): Planlı ameliyatların ertelenmemesini ve
    kendi kaynaklarının korunmasını (skoru düşürmeyi) ister.
    """
    hd = durum.hastane_durumu

    # 1. Aciliyet katsayısı (Kırmızı/Sarı/Yeşil alan öncelik ağırlığı)
    if durum.aciliyet_puani >= 80:
        oncelik_katsayisi = 2.0      # Kritik (Kırmızı alan / hayati risk)
    elif durum.aciliyet_puani >= 55:
        oncelik_katsayisi = 1.4      # Yüksek / Orta-üst öncelik
    elif durum.aciliyet_puani >= 30:
        oncelik_katsayisi = 1.0      # Orta öncelik
    else:
        oncelik_katsayisi = 0.6      # Düşük öncelik (Yeşil alan)

    skor = 0.0

    # 2. Acil hastaya tahsis yapılma durumu (MAX kazancı / kaybı)
    if durum.tahsis_edildi_mi:
        skor += durum.aciliyet_puani * oncelik_katsayisi
        # Yedek/alternatif birime yönlendirildiyse transfer ve uyum cezası
        if durum.alternatif_mi:
            skor -= 12.0
    else:
        # Acil hastayı bekletme/reddetme cezası (aciliyet arttıkça ceza katlanır)
        skor -= durum.aciliyet_puani * oncelik_katsayisi * 1.35

    # 3. Planlı operasyonların korunması (MIN oyuncusunun temel hedefi)
    # Acil müdahale için planlı ameliyat iptal edildiyse ciddi ceza uygulanır
    skor -= durum.ertelenen_planli * 65.0
    # Henüz yapılamamış bekleyen planlı ameliyat yükü
    skor -= hd.planli_ameliyat_sayisi * 6.0

    # 4. İleri derinliklerde (adim >= 2) gelecek olası acil vakaları karşılama öngörüsü
    skor += durum.ek_acil_karsilanan * 28.0
    skor -= durum.ek_acil_kacirilan * 12.0

    # 5. Gelecek acil vakalar için elde tutulan kritik kaynak rezervi bonusu
    kaynak_rezervi = (
        (hd.bos_ybu_yatagi * 10.0)
        + (hd.bos_ameliyathane * 12.0)
        + (hd.musait_cerrahi_ekip * 8.0)
    )
    skor += kaynak_rezervi

    return round(skor, 2)


# ---------------------------------------------------------------------------
# 2) ALFA-BETA BUDAMA PROSEDÜRÜ
# ---------------------------------------------------------------------------

def alfabeta_hesapla(
    durum,
    derinlik,
    alfa=float("-inf"),
    beta=float("inf"),
    maximizing_mi=None,
    degerlendir_fonk=None,
    sayac=None,
):
    """
    Minimax ağacı üzerinde Alfa-Beta budama (Alpha-Beta Pruning) uygular.
    - alfa: MAX oyuncusunun şu ana kadar garanti altına aldığı en yüksek puan.
    - beta: MIN oyuncusunun şu ana kadar garanti altına aldığı en düşük puan.
    - beta <= alfa koşulu sağlandığında geride taranmamış kardeş dal varsa budanır.
    """
    if degerlendir_fonk is None:
        degerlendir_fonk = statik_degerlendir
    if sayac is None:
        sayac = {"dugum_sayisi": 0, "budanan_dal": 0}
    else:
        sayac.setdefault("dugum_sayisi", 0)
        sayac.setdefault("budanan_dal", 0)

    if durum.sira not in ("MAX", "MIN"):
        raise ValueError(f"Geçersiz durum sırası: {durum.sira}")

    # maximizing_mi parametresi durum.sira ile her zaman tutarlı tutulur
    aktif_max_mi = (durum.sira == "MAX") if maximizing_mi is None else bool(maximizing_mi)
    if aktif_max_mi != (durum.sira == "MAX"):
        aktif_max_mi = (durum.sira == "MAX")

    sayac["dugum_sayisi"] += 1

    # Bitiş koşulu: Derinlik sınırına gelindi (derinlik <= 0) veya kaynaklar tamamen tükendi
    if derinlik <= 0 or durum.oyun_bitti_mi():
        return degerlendir_fonk(durum), None

    olasi_durumlar = durum.olasi_hamleleri_getir()
    toplam_cocuk = len(olasi_durumlar)
    en_iyi_cocuk = None

    if aktif_max_mi:
        en_yuksek_puan = float("-inf")
        for idx, cocuk in enumerate(olasi_durumlar):
            puan, _ = alfabeta_hesapla(
                cocuk, derinlik - 1, alfa, beta, False, degerlendir_fonk, sayac
            )
            if puan > en_yuksek_puan:
                en_yuksek_puan = puan
                en_iyi_cocuk = cocuk

            if en_yuksek_puan > alfa:
                alfa = en_yuksek_puan

            # Beta kesmesi (Beta cut-off): Yalnızca geride budanacak kardeş dal varsa sayacı artır
            if beta <= alfa:
                kalan_dal = toplam_cocuk - 1 - idx
                if kalan_dal > 0:
                    sayac["budanan_dal"] += kalan_dal
                break

        return en_yuksek_puan, en_iyi_cocuk

    else:
        en_dusuk_puan = float("inf")
        for idx, cocuk in enumerate(olasi_durumlar):
            puan, _ = alfabeta_hesapla(
                cocuk, derinlik - 1, alfa, beta, True, degerlendir_fonk, sayac
            )
            if puan < en_dusuk_puan:
                en_dusuk_puan = puan
                en_iyi_cocuk = cocuk

            if en_dusuk_puan < beta:
                beta = en_dusuk_puan

            # Alfa kesmesi (Alpha cut-off): Yalnızca geride budanacak kardeş dal varsa sayacı artır
            if beta <= alfa:
                kalan_dal = toplam_cocuk - 1 - idx
                if kalan_dal > 0:
                    sayac["budanan_dal"] += kalan_dal
                break

        return en_dusuk_puan, en_iyi_cocuk


# ---------------------------------------------------------------------------
# 3) NİHAİ KAYNAK TAHSİS KARARI VE PERFORMANS KIYASLAMASI
# ---------------------------------------------------------------------------

def kaynak_tahsis_et(hastane_durumu, aciliyet_puani, hedef_birim, derinlik=4):
    """
    Hem Minimax hem Alfa-Beta budamayı aynı oyun ağacı üzerinde çalıştırır,
    düğüm tasarrufunu hesaplar, hastane kapasitesini günceller ve
    ortak.py / GUI ile uyumlu KaynakKarari nesnesini döndürür.
    """
    kok_durum = OyunDurumu(
        hastane_durumu=hastane_durumu.kopyala(),
        hedef_birim=hedef_birim,
        aciliyet_puani=aciliyet_puani,
        sira="MAX",
        adim=0,
    )

    # 1. Kıyaslama için standart Minimax'ı aynı statik fonksiyonla çalıştır
    mm_sayac = {"dugum_sayisi": 0}
    mm_puan, _ = minimax_hesapla(
        kok_durum, derinlik, True, statik_degerlendir, mm_sayac
    )

    # 2. Asıl karar için Alfa-Beta budamayı çalıştır
    ab_sayac = {"dugum_sayisi": 0, "budanan_dal": 0}
    ab_puan, secilen = alfabeta_hesapla(
        kok_durum, derinlik, float("-inf"), float("inf"), True, statik_degerlendir, ab_sayac
    )

    # 3. Seçilen hamleye göre gerçek hastane kaynaklarını güncelle
    if secilen is not None and secilen.tahsis_edildi_mi:
        hastane_durumu.bos_ybu_yatagi = secilen.hastane_durumu.bos_ybu_yatagi
        hastane_durumu.bos_ameliyathane = secilen.hastane_durumu.bos_ameliyathane
        hastane_durumu.musait_cerrahi_ekip = secilen.hastane_durumu.musait_cerrahi_ekip
        hastane_durumu.planli_ameliyat_sayisi = secilen.hastane_durumu.planli_ameliyat_sayisi
        return KaynakKarari(
            True,
            secilen.atanan_birim,
            ab_puan,
            mm_sayac["dugum_sayisi"],
            ab_sayac["dugum_sayisi"],
        )

    return KaynakKarari(
        False,
        None,
        ab_puan,
        mm_sayac["dugum_sayisi"],
        ab_sayac["dugum_sayisi"],
    )


def performans_analizi_yap(hastane_durumu, aciliyet_puani, hedef_birim, derinlik=4):
    """
    Teknik rapor ve sunum tablosu için Minimax ve Alfa-Beta'nın düğüm sayısı,
    budanan dal adedi, çalışma süresi (ms) ve tasarruf yüzdesini döndürür.
    """
    kok_durum = OyunDurumu(
        hastane_durumu=hastane_durumu.kopyala(),
        hedef_birim=hedef_birim,
        aciliyet_puani=aciliyet_puani,
        sira="MAX",
        adim=0,
    )

    # Minimax ölçümü
    t1 = time.perf_counter()
    mm_sayac = {"dugum_sayisi": 0}
    mm_skor, _ = minimax_hesapla(kok_durum, derinlik, True, statik_degerlendir, mm_sayac)
    mm_sure_ms = round((time.perf_counter() - t1) * 1000, 4)

    # Alfa-Beta ölçümü
    t2 = time.perf_counter()
    ab_sayac = {"dugum_sayisi": 0, "budanan_dal": 0}
    ab_skor, secilen = alfabeta_hesapla(
        kok_durum, derinlik, float("-inf"), float("inf"), True, statik_degerlendir, ab_sayac
    )
    ab_sure_ms = round((time.perf_counter() - t2) * 1000, 4)

    mm_dugum = mm_sayac["dugum_sayisi"]
    ab_dugum = ab_sayac["dugum_sayisi"]
    budanan_dugum = max(0, mm_dugum - ab_dugum)
    tasarruf_yuzdesi = round((budanan_dugum / mm_dugum) * 100, 2) if mm_dugum > 0 else 0.0

    return {
        "hedef_birim": hedef_birim,
        "aciliyet_puani": aciliyet_puani,
        "derinlik": derinlik,
        "tahsis_edildi_mi": bool(secilen and secilen.tahsis_edildi_mi),
        "atanan_birim": secilen.atanan_birim if (secilen and secilen.tahsis_edildi_mi) else None,
        "minimax_skor": mm_skor,
        "alfabeta_skor": ab_skor,
        "minimax_dugum": mm_dugum,
        "alfabeta_dugum": ab_dugum,
        "budanan_dugum": budanan_dugum,
        "budama_kesme_sayisi": ab_sayac["budanan_dal"],
        "tasarruf_yuzdesi": tasarruf_yuzdesi,
        "minimax_sure_ms": mm_sure_ms,
        "alfabeta_sure_ms": ab_sure_ms,
    }


# ---------------------------------------------------------------------------
# 4) SPYDER TEST VE PERFORMANS KIYASLAMA ÇIKTISI
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    print("=" * 88)
    print("MODÜL 3 - ALFA-BETA BUDAMA & PERFORMANS ANALİZİ RAPORU (6. ROL)")
    print("=" * 88)

    # 1. Tekil senaryolarda Minimax vs Alfa-Beta detaylı kıyaslama tablosu
    test_vakalar = [
        ("Vaka-1: Akut Miyokard İnfarktüsü", 92.0, "KARDIYOLOJI_YBU"),
        ("Vaka-2: Acil İç Kanama (Cerrahi)", 96.0, "AMELIYATHANE_1"),
        ("Vaka-3: Orta Riskli Enfeksiyon", 58.0, "DAHILIYE_SERVISI"),
        ("Vaka-4: Düşük Riskli Poliklinik", 20.0, "YESIL_ALAN"),
    ]

    print(
        f"\n{'Vaka':<34}{'Skor(MM/AB)':>14}{'MM Düğüm':>10}"
        f"{'AB Düğüm':>10}{'Budanan':>9}{'Tasarruf':>10}"
    )
    print("-" * 88)

    for ad, puan, birim in test_vakalar:
        ornek_hd = HastaneDurumu(
            bos_ybu_yatagi=2,
            bos_ameliyathane=1,
            musait_cerrahi_ekip=2,
            planli_ameliyat_sayisi=3,
        )
        analiz = performans_analizi_yap(ornek_hd, puan, birim, derinlik=4)
        skor_str = f"{analiz['minimax_skor']}/{analiz['alfabeta_skor']}"
        tasarruf_str = f"%{analiz['tasarruf_yuzdesi']:.2f}"
        print(
            f"{ad:<34}{skor_str:>14}{analiz['minimax_dugum']:>10}"
            f"{analiz['alfabeta_dugum']:>10}{analiz['budanan_dugum']:>9}"
            f"{tasarruf_str:>10}"
        )

    # 2. Ardışık kriz simülasyonu (kaynaklar tükenirken karar değişimi)
    print("\n" + "-" * 88)
    print("ARDIŞIK KRİZ SİMÜLASYONU (kaynak_tahsis_et Entegrasyon Testi)")
    print("=" * 88)

    hastane = HastaneDurumu(
        bos_ybu_yatagi=1,
        bos_ameliyathane=1,
        musait_cerrahi_ekip=2,
        planli_ameliyat_sayisi=3,
    )

    kriz_sirasi = [
        # H-001: Ana YBÜ müsait -> doğrudan KARDIYOLOJI_YBU tahsis edilir (bos_ybu_yatagi: 1 -> 0)
        ("H-001 (Kritik - Kardiyoloji)", 92.0, "kardiyoloji_ybu"),
        # H-002: Ana YBÜ dolu (0) -> ayrı yedek havuz olan KIRMIZI_ALAN tahsis edilir (ekip: 2 -> 1)
        ("H-002 (Kritik - İkinci YBÜ Talebi)", 89.0, "KARDIYOLOJI_YBU"),
        # H-003: YBÜ (0) ve KIRMIZI_ALAN ekip (1) müsait -> alternatif KIRMIZI_ALAN tahsis edilir (ekip: 1 -> 0)
        ("H-003 (Kritik - Üçüncü YBÜ Talebi)", 85.0, "GENEL_YBU"),
        # H-004: Ameliyathane var (1) ama ekip (0) tükendiği için tahsis reddedilir -> None
        ("H-004 (Kritik - Acil Ameliyat)", 95.0, "AMELIYATHANE_1"),
    ]

    for vaka_adi, puan, hedef in kriz_sirasi:
        karar = kaynak_tahsis_et(hastane, puan, hedef, derinlik=4)
        tasarruf = (
            round(
                ((karar.minimax_dugum_sayisi - karar.alfabeta_dugum_sayisi)
                 / karar.minimax_dugum_sayisi) * 100,
                2,
            )
            if karar.minimax_dugum_sayisi > 0
            else 0.0
        )
        print(
            f"{vaka_adi:<36} | Tahsis: {str(karar.tahsis_edildi_mi):<5} | "
            f"Birim: {str(karar.atanan_birim):<16} | "
            f"Düğüm (MM->AB): {karar.minimax_dugum_sayisi}->{karar.alfabeta_dugum_sayisi} (%{tasarruf:.2f} tasarruf)"
        )
