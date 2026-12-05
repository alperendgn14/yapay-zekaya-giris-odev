# Modül 4 - Kural Tabanlı Çıkarım Motoru (8. Rol)
# Agah Faruk Küçük
# Hastadan elde edilen olguları IF-THEN kurallarıyla değerlendirir.
# Modus Ponens ve ileri zincirleme ile ön tanı ve hedef birim çıkarır.
# Çıkarım adımlarını açıklama izleriyle birlikte raporlar.

from models import CikarimSonucu
from modules.modul4_kurallar import cakisma_coz, kurallari_getir, olgulari_cikar


def _kural_izini_olustur(kural):
    if kural["aciklama"]:
        return "{}: {}".format(kural["id"], kural["aciklama"])

    kosullar = " ve ".join(kural["kosullar"])
    return "{}: {} olguları sağlandığı için '{}' sonucu çıkarıldı.".format(
        kural["id"], kosullar, kural["sonuc"]
    )


def cikarim_yap(hasta):
    # Hasta ölçümlerini başlangıç olgularına çevir.
    baslangic_olgular = olgulari_cikar(hasta)
    olgular = set(baslangic_olgular)
    kurallar = kurallari_getir()
    aciklama_izleri = []

    if baslangic_olgular:
        aciklama_izleri.append(
            "Başlangıç olguları: "
            + ", ".join(sorted(baslangic_olgular))
            + "."
        )

    calisan_kurallar = set()
    tetiklenen_karar_kurallari = []

    # IF: tüm koşullar olgular arasındaysa, THEN: kuralın sonucunu ekle (Modus Ponens).
    while True:
        uygun_kurallar = [
            kural
            for kural in kurallar
            if kural["id"] not in calisan_kurallar
            and all(kosul in olgular for kosul in kural["kosullar"])
        ]
        if not uygun_kurallar:
            break

        # Yeni sonuçlar eklenir; bu sonuçları kullanan kurallar sonraki turda çalışır.
        for kural in uygun_kurallar:
            calisan_kurallar.add(kural["id"])
            olgular.add(kural["sonuc"])
            aciklama_izleri.append(_kural_izini_olustur(kural))

            if kural["hedef_birim"] is not None:
                tetiklenen_karar_kurallari.append(kural)

    # Aynı anda tetiklenen karar kuralları arasından öncelikli olanı seç.
    kazanan = cakisma_coz(tetiklenen_karar_kurallari)
    on_tanilar = []
    for kural in tetiklenen_karar_kurallari:
        tani = kural["tani"]
        if tani and tani not in on_tanilar:
            on_tanilar.append(tani)

    if kazanan is None:
        hedef_birim = None
        aciklama_izleri.append(
            "Uygun bir karar kuralı tetiklenmediği için hedef birim belirlenemedi."
        )
    else:
        hedef_birim = kazanan["hedef_birim"]
        aciklama_izleri.append(
            "Öncelik çözümlemesi: {} kuralı (öncelik {}) hedef birim olarak "
            "{} seçildi.".format(
                kazanan["id"], kazanan["oncelik"], hedef_birim
            )
        )

    return CikarimSonucu(on_tanilar, hedef_birim, aciklama_izleri)
