from models import Hasta, BulanikSonuc


def ucgen_uyelik(x, a, b, c):
    if x <= a or x >= c:
        return 0.0
    if a < x <= b:
        return (x - a) / (b - a) if b != a else 1.0
    return (c - x) / (c - b) if c != b else 1.0


def yamuk_uyelik(x, a, b, c, d):
    if x <= a or x >= d:
        return 0.0
    if b <= x <= c:
        return 1.0
    if a < x < b:
        return (x - a) / (b - a) if b != a else 1.0
    return (d - x) / (d - c) if d != c else 1.0


def girdileri_bulaniklastir(hasta):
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

    agri = {
        "hafif": yamuk_uyelik(hasta.agri_seviyesi, 0, 0, 2, 4),
        "orta": ucgen_uyelik(hasta.agri_seviyesi, 3, 5, 7),
        "siddetli": yamuk_uyelik(hasta.agri_seviyesi, 6, 8, 10, 10),
    }

    return {
        "ates": ates,
        "nabiz": nabiz,
        "tansiyon": tansiyon,
        "agri": agri,
    }


def mamdani_cikarim(uyelikler, gogus_agrisi):
    ates = uyelikler["ates"]
    nabiz = uyelikler["nabiz"]
    tansiyon = uyelikler["tansiyon"]
    agri = uyelikler["agri"]

    cikti = {
        "dusuk": [],
        "orta": [],
        "yuksek": [],
        "kritik": [],
    }

    # Bulgular normal ve ağrı hafifse düşük risk
    cikti["dusuk"].append(min(ates["normal"], nabiz["normal"], tansiyon["normal"], agri["hafif"]))

    # Ateş yüksek veya ağrı ortaysa orta risk
    cikti["orta"].append(max(ates["yuksek"], agri["orta"]))

    # Nabız ve tansiyon yüksekse yüksek risk
    cikti["yuksek"].append(min(nabiz["yuksek"], tansiyon["yuksek"]))

    # Ağrı şiddetliyse yüksek risk
    cikti["yuksek"].append(agri["siddetli"])

    # Ateş ve nabız birlikte yüksekse yüksek risk
    cikti["yuksek"].append(min(ates["yuksek"], nabiz["yuksek"]))

    # Herhangi bir vital bulgu kritik seviyede veya çok düşükse kritik risk
    cikti["kritik"].append(max(ates["kritik"], nabiz["kritik"], tansiyon["kritik"]))
    cikti["kritik"].append(max(tansiyon["dusuk"], nabiz["dusuk"]))

    # Göğüs ağrısı eşlik eden yüksek nabız/ağrı durumu
    if gogus_agrisi:
        cikti["kritik"].append(max(nabiz["yuksek"], nabiz["kritik"], agri["orta"], agri["siddetli"]))
        cikti["yuksek"].append(0.5)

    return {k: (max(v) if v else 0.0) for k, v in cikti.items()}


def cikti_uyeligi(x, etiket):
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
    if puan < 30:
        return "Düşük"
    if puan < 55:
        return "Orta"
    if puan < 80:
        return "Yüksek"
    return "Kritik"


def bulanik_triyaj_hesapla(hasta: Hasta) -> BulanikSonuc:
    uyelik_degerleri = girdileri_bulaniklastir(hasta)
    aktivasyonlar = mamdani_cikarim(uyelik_degerleri, hasta.gogus_agrisi)
    aciliyet_puani = centroid_hesapla(aktivasyonlar)
    risk_seviyesi = risk_seviyesi_bul(aciliyet_puani)

    uyelik_degerleri["cikti_aktivasyonlari"] = aktivasyonlar

    return BulanikSonuc(
        aciliyet_puani=aciliyet_puani,
        risk_seviyesi=risk_seviyesi,
        uyelik_degerleri=uyelik_degerleri
    )