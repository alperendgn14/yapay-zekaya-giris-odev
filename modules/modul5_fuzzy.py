from models import Hasta, BulanikSonuc


def ucgen_uyelik(x, a, b, c):
    # Üçgen üyelik fonksiyonu: a ve c taban, b tepe noktasıdır
    if x <= a or x >= c:
        return 0.0
    if a < x <= b:
        return (x - a) / (b - a) if b != a else 1.0
    return (c - x) / (c - b) if c != b else 1.0


def yamuk_uyelik(x, a, b, c, d):
    # Yamuk üyelik fonksiyonu: a-d alt taban, b-c üst tavan aralığıdır
    if x <= a or x >= d:
        return 0.0
    if b <= x <= c:
        return 1.0
    if a < x < b:
        return (x - a) / (b - a) if b != a else 1.0
    return (d - x) / (d - c) if d != c else 1.0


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

    return {
        "ates": ates,
        "nabiz": nabiz,
        "tansiyon": tansiyon,
        "kucuk_tansiyon": kucuk_tansiyon,
        "agri": agri,
    }


def mamdani_cikarim(uyelikler, gogus_agrisi, yas=35):
    # Mamdani kural motoru: VE için min, VEYA için max kullanarak risk seviyelerini tetikler
    ates = uyelikler["ates"]
    nabiz = uyelikler["nabiz"]
    tansiyon = uyelikler["tansiyon"]
    kucuk_tansiyon = uyelikler["kucuk_tansiyon"]
    agri = uyelikler["agri"]

    cikti = {
        "dusuk": [],
        "orta": [],
        "yuksek": [],
        "kritik": [],
    }
    # Temel triyaj kuralları
    cikti["dusuk"].append(min(ates["normal"], nabiz["normal"], tansiyon["normal"], agri["hafif"]))
    cikti["orta"].append(max(ates["yuksek"], agri["orta"]))

    cikti["yuksek"].append(min(nabiz["yuksek"], tansiyon["yuksek"]))
    cikti["yuksek"].append(agri["siddetli"])
    cikti["yuksek"].append(min(ates["yuksek"], nabiz["yuksek"]))
    cikti["yuksek"].append(kucuk_tansiyon["yuksek"])

    cikti["kritik"].append(max(ates["kritik"], nabiz["kritik"], tansiyon["kritik"], kucuk_tansiyon["kritik"]))
    cikti["kritik"].append(max(tansiyon["dusuk"], kucuk_tansiyon["dusuk"], nabiz["dusuk"]))

    # Göğüs ağrısı varsa riski yükselt
    if gogus_agrisi:
        cikti["kritik"].append(max(nabiz["yuksek"], nabiz["kritik"], agri["orta"], agri["siddetli"]))
        cikti["yuksek"].append(0.5)

    # 65 yaş üstü hastalarda yüksek bulguların risk ağırlığını artır
    if yas >= 65 and (ates["yuksek"] > 0.4 or tansiyon["yuksek"] > 0.4):
        cikti["yuksek"].append(0.75)

    return {k: (max(v) if v else 0.0) for k, v in cikti.items()}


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

    return round(pay / payda, 2)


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