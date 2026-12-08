# Modül 5 - Bulanık Mantık (Fuzzy Logic) Triyaj Sistemi (9. Rol)
# Yusuf İslam Kaya
# Hastanın vital bulgularını, ağrı seviyesini ve tahlil sonuçlarını bulanıklaştırır.
# Mamdani kural tabanlı çıkarım motoru ile risk derecelerini değerlendirir.
# Centroid durulaştırma yöntemiyle 0-100 arası aciliyet puanı hesaplar.

import os
import sys

try:
    from models import Hasta, BulanikSonuc
except ImportError:
    UST_DIZIN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if UST_DIZIN not in sys.path:
        sys.path.insert(0, UST_DIZIN)
    from models import Hasta, BulanikSonuc


def ucgen_uyelik(x, a, b, c):
    # Üçgen üyelik fonksiyonu: a ve c taban, b tepe noktasıdır
    if x == b:
        return 1.0
    if x <= a or x >= c:
        return 0.0
    if a < x < b:
        return (x - a) / (b - a)
    return (c - x) / (c - b)


def yamuk_uyelik(x, a, b, c, d):
    # Yamuk üyelik fonksiyonu: omuz noktalarında (a==b veya c==d) 1.0 dönebilmesi için önce tavan kontrol edilir
    if b <= x <= c:
        return 1.0
    if x <= a or x >= d:
        return 0.0
    if a < x < b:
        return (x - a) / (b - a)
    return (d - x) / (d - c)


def girdileri_bulaniklastir(hasta):
    # Hastanın sayısal verilerini 0-1 arası bulanık üyelik derecelerine dönüştürür
    ates = {
        "dusuk": yamuk_uyelik(hasta.ates, 30.0, 30.0, 35.5, 36.2),
        "normal": ucgen_uyelik(hasta.ates, 36.0, 36.8, 37.6),
        "yuksek": ucgen_uyelik(hasta.ates, 37.3, 38.3, 39.3),
        "kritik": yamuk_uyelik(hasta.ates, 38.8, 39.5, 43.0, 43.0),
    }

    nabiz = {
        "dusuk": yamuk_uyelik(hasta.nabiz, 20, 20, 50, 60),
        "normal": ucgen_uyelik(hasta.nabiz, 55, 75, 100),
        "yuksek": ucgen_uyelik(hasta.nabiz, 90, 115, 135),
        "kritik": yamuk_uyelik(hasta.nabiz, 125, 145, 220, 220),
    }

    tansiyon = {
        "dusuk": yamuk_uyelik(hasta.buyuk_tansiyon, 40, 40, 85, 95),
        "normal": ucgen_uyelik(hasta.buyuk_tansiyon, 90, 115, 135),
        "yuksek": ucgen_uyelik(hasta.buyuk_tansiyon, 130, 150, 175),
        "kritik": yamuk_uyelik(hasta.buyuk_tansiyon, 165, 185, 260, 260),
    }

    kucuk_tansiyon = {
        "dusuk": yamuk_uyelik(hasta.kucuk_tansiyon, 20, 20, 55, 65),
        "normal": ucgen_uyelik(hasta.kucuk_tansiyon, 60, 75, 88),
        "yuksek": ucgen_uyelik(hasta.kucuk_tansiyon, 85, 95, 110),
        "kritik": yamuk_uyelik(hasta.kucuk_tansiyon, 105, 115, 160, 160),
    }

    agri = {
        "hafif": yamuk_uyelik(hasta.agri_seviyesi, 0, 0, 2, 4),
        "orta": ucgen_uyelik(hasta.agri_seviyesi, 3, 5, 7),
        "siddetli": yamuk_uyelik(hasta.agri_seviyesi, 6, 8, 10, 10),
    }

    troponin_degeri = 0.0
    if isinstance(hasta.tahlil_sonuclari, dict):
        ham_trop = hasta.tahlil_sonuclari.get("troponin", 0.0)
        if isinstance(ham_trop, (int, float)) and not isinstance(ham_trop, bool):
            troponin_degeri = float(ham_trop)

    troponin = {
        "normal": yamuk_uyelik(troponin_degeri, 0.0, 0.0, 0.03, 0.05),
        "yuksek": yamuk_uyelik(troponin_degeri, 0.04, 0.1, 5.0, 5.0),
    }

    return {
        "ates": ates,
        "nabiz": nabiz,
        "tansiyon": tansiyon,
        "kucuk_tansiyon": kucuk_tansiyon,
        "agri": agri,
        "troponin": troponin,
    }


def mamdani_cikarim(uyelikler, gogus_agrisi, yas=35):
    # Mamdani kural motoru: VE için min, VEYA için max kullanarak risk seviyelerini tetikler
    ates = uyelikler["ates"]
    nabiz = uyelikler["nabiz"]
    tansiyon = uyelikler["tansiyon"]
    kucuk_tansiyon = uyelikler["kucuk_tansiyon"]
    agri = uyelikler["agri"]
    troponin = uyelikler["troponin"]

    cikti = {
        "dusuk": [],
        "orta": [],
        "yuksek": [],
        "kritik": [],
    }

    # K01: Tüm temel bulgular normal ve ağrı hafifse düşük risk
    cikti["dusuk"].append(min(ates["normal"], nabiz["normal"], tansiyon["normal"], agri["hafif"]))

    # K02: Ateş yüksek veya ağrı ortaysa orta risk
    cikti["orta"].append(max(ates["yuksek"], agri["orta"]))

    # K03-K06: Yüksek risk kuralları
    cikti["yuksek"].append(min(nabiz["yuksek"], tansiyon["yuksek"]))
    cikti["yuksek"].append(agri["siddetli"])
    cikti["yuksek"].append(min(ates["yuksek"], nabiz["yuksek"]) * 0.65)
    cikti["yuksek"].append(kucuk_tansiyon["yuksek"])

    # K07: Kritik yükseklikteki vital bulgular
    cikti["kritik"].append(max(ates["kritik"], nabiz["kritik"], tansiyon["kritik"], kucuk_tansiyon["kritik"]))

    # K08: Hipotermi (düşük ateş), hipotansiyon (düşük tansiyon) veya bradikardi (düşük nabız)
    cikti["kritik"].append(max(ates["dusuk"], tansiyon["dusuk"], kucuk_tansiyon["dusuk"], nabiz["dusuk"]))

    # K09: Göğüs ağrısı eşlik eden nabız/ağrı durumu
    if gogus_agrisi:
        cikti["kritik"].append(max(nabiz["yuksek"], nabiz["kritik"], agri["orta"], agri["siddetli"]))
        cikti["yuksek"].append(0.5)

    # K10: 65 yaş üstü hastalarda yüksek bulguların risk ağırlığı
    if yas >= 65 and (ates["yuksek"] > 0.4 or tansiyon["yuksek"] > 0.4):
        cikti["yuksek"].append(0.75)

    # K11: Troponin tahlili yüksekliği (miyokard hasarı şüphesi)
    if troponin["yuksek"] > 0:
        cikti["kritik"].append(troponin["yuksek"])

    sonuc = {k: (max(v) if v else 0.0) for k, v in cikti.items()}

    # Kritik bulgu baskınsa alt risk kümelerinin ağırlık merkezini aşağı çekmesini sınırla
    if sonuc["kritik"] >= 0.7:
        sonuc["orta"] = 0.0
        sonuc["yuksek"] = min(sonuc["yuksek"], 0.15)

    return sonuc

def cikti_uyeligi(x, etiket):
    # 0-100 arası aciliyet puanı için çıktı üyelik fonksiyonları
    if etiket == "dusuk":
        return yamuk_uyelik(x, 0, 0, 20, 35)
    if etiket == "orta":
        return ucgen_uyelik(x, 25, 45, 65)
    if etiket == "yuksek":
        return ucgen_uyelik(x, 55, 72, 88)
    if etiket == "kritik":
        return yamuk_uyelik(x, 80, 90, 100, 100)
    return 0.0


def centroid_hesapla(kesilmis_kumeler):
    # Durulaştırma: Kırpılmış çıktı kümelerinin ağırlık merkezini (0-100) hesaplar
    pay = 0.0
    payda = 0.0
    x = 0.0

    while x <= 100.0:
        mu_x = 0.0
        for etiket, alpha in kesilmis_kumeler.items():
            if alpha > 0:
                val = min(alpha, cikti_uyeligi(x, etiket))
                if val > mu_x:
                    mu_x = val
        pay += x * mu_x
        payda += mu_x
        x += 0.5

    if payda == 0:
        return 50.0

    sonuc = max(0.0, min(100.0, pay / payda))
    return round(sonuc, 2)


def risk_seviyesi_bul(puan):
    # Sayısal aciliyet puanını risk etiketine dönüştürür
    if puan < 30:
        return "Düşük"
    if puan < 55:
        return "Orta"
    if puan < 80:
        return "Yüksek"
    return "Kritik"


def bulanik_triyaj_hesapla(hasta: Hasta) -> BulanikSonuc:
    # Bulanıklaştırma, çıkarım ve durulaştırma adımlarını çalıştırıp triyaj sonucunu döndürür
    uyelik_degerleri = girdileri_bulaniklastir(hasta)
    aktivasyonlar = mamdani_cikarim(uyelik_degerleri, hasta.gogus_agrisi, hasta.yas)
    aciliyet_puani = centroid_hesapla(aktivasyonlar)
    risk_seviyesi = risk_seviyesi_bul(aciliyet_puani)

    uyelik_degerleri["cikti_aktivasyonlari"] = aktivasyonlar

    return BulanikSonuc(
        aciliyet_puani=aciliyet_puani,
        risk_seviyesi=risk_seviyesi,
        uyelik_degerleri=uyelik_degerleri
    )


if __name__ == "__main__":
    ornek_hasta = Hasta("H-TEST", "Test Hasta", 64, 39.1, 132, 165, 100, 9, True, {"troponin": 0.8}, "ACIL_GIRIS")
    sonuc = bulanik_triyaj_hesapla(ornek_hasta)
    print(f"Aciliyet Puani: {sonuc.aciliyet_puani} | Risk: {sonuc.risk_seviyesi}")