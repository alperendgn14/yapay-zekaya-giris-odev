# said'in kısmı - modül 4 mantıksal bilgi tabanı
# 1) hastanın ham değerlerinden tıbbi olguları (facts) çıkarır
# 2) 22 adet if-then kuralını tutar (kurallari_getir)
# 3) aynı anda tetiklenen kurallar için çakışma çözümünü yapar (cakisma_coz)


# eşik değerleri
ATES_ESIGI = 38.0             # derece, ateş var
TASIKARDI_ESIGI = 100         # atım/dk üstü taşikardi
BRADIKARDI_ESIGI = 50         # atım/dk altı bradikardi
HIPERTANSIYON_BUYUK = 140     # mmHg
HIPERTANSIYON_KUCUK = 90      # mmHg
KRIZ_BUYUK = 180              # mmHg, hipertansif kriz
KRIZ_KUCUK = 120              # mmHg
HIPOTANSIYON_BUYUK = 90       # mmHg altı hipotansiyon
SIDDETLI_AGRI_ESIGI = 8       # 0-10 skalası
ORTA_AGRI_ESIGI = 5
ILERI_YAS_ESIGI = 65
TROPONIN_ESIGI = 0.04         # ng/mL
CKMB_ESIGI = 5                # ng/mL
WBC_ESIGI = 11000             # lökosit /mm3

# bu olgulardan en az biri varsa hasta "risksiz" sayılmaz.
# her birinin aşağıda kendine ait bir yönlendirme kuralı var,
# böylece her hasta mutlaka bir birime gider.
BELIRTI_OLGULARI = [
    "ates_var", "nabiz_anormal", "hipertansiyon", "hipotansiyon",
    "siddetli_agri", "orta_agri", "gogus_agrisi", "anormal_tahlil",
]


def olgulari_cikar(hasta):
    """hasta nesnesindeki ham ölçümleri sembolik olgulara çevirir.
    ör: ates = 39.1  ->  "ates_var"
    """
    olgular = set()

    # ateş
    if hasta.ates >= ATES_ESIGI:
        olgular.add("ates_var")

    # nabız
    if hasta.nabiz > TASIKARDI_ESIGI:
        olgular.add("tasikardi")
        olgular.add("nabiz_anormal")
    if hasta.nabiz < BRADIKARDI_ESIGI:
        olgular.add("bradikardi")
        olgular.add("nabiz_anormal")

    # tansiyon
    if hasta.buyuk_tansiyon >= HIPERTANSIYON_BUYUK or hasta.kucuk_tansiyon >= HIPERTANSIYON_KUCUK:
        olgular.add("hipertansiyon")
    if hasta.buyuk_tansiyon >= KRIZ_BUYUK or hasta.kucuk_tansiyon >= KRIZ_KUCUK:
        olgular.add("hipertansif_kriz")
    if hasta.buyuk_tansiyon < HIPOTANSIYON_BUYUK:
        olgular.add("hipotansiyon")

    # ağrı
    if hasta.agri_seviyesi >= SIDDETLI_AGRI_ESIGI:
        olgular.add("siddetli_agri")
    elif hasta.agri_seviyesi >= ORTA_AGRI_ESIGI:
        olgular.add("orta_agri")

    if hasta.gogus_agrisi:
        olgular.add("gogus_agrisi")

    # yaş
    if hasta.yas >= ILERI_YAS_ESIGI:
        olgular.add("ileri_yas")

    # tahliller (troponin bazen "normal" yazı olarak geliyor, o yüzden sayı mı diye bakıyorum)
    # isinstance yerine type kullandım çünkü isinstance True/False değerini de sayı kabul ediyor
    tahlil = hasta.tahlil_sonuclari
    if not isinstance(tahlil, dict):
        tahlil = {}

    troponin = tahlil.get("troponin")
    if type(troponin) in (int, float) and troponin >= TROPONIN_ESIGI:
        olgular.add("troponin_yuksek")
        olgular.add("anormal_tahlil")

    ckmb = tahlil.get("ckmb")
    if type(ckmb) in (int, float) and ckmb > CKMB_ESIGI:
        olgular.add("ckmb_yuksek")
        olgular.add("anormal_tahlil")

    wbc = tahlil.get("wbc")
    if type(wbc) in (int, float) and wbc > WBC_ESIGI:
        olgular.add("lokositoz")
        olgular.add("anormal_tahlil")

    # hiçbir belirti yoksa bunu da bir olgu olarak ekliyorum (varsayılan kural için)
    belirti_var = False
    for olgu in BELIRTI_OLGULARI:
        if olgu in olgular:
            belirti_var = True
            break
    if not belirti_var:
        olgular.add("risk_bulgusu_yok")

    return olgular


def kural_olustur(kural_id, kosullar, sonuc, oncelik=0, tani=None, hedef_birim=None, aciklama=""):
    """her kural aynı alanlara sahip olsun diye ortak kalıp.
    kosullar listesindeki olguların HEPSİ doğruysa (VE bağlacı) kural tetiklenir.
    """
    return {
        "id": kural_id,
        "kosullar": kosullar,        # IF kısmı
        "sonuc": sonuc,              # THEN kısmı: olgu listesine eklenecek yeni olgu
        "oncelik": oncelik,          # çakışmada büyük olan kazanır
        "tani": tani,                # ön tanı metni (ara kurallarda None)
        "hedef_birim": hedef_birim,  # graftaki düğüm id'si (ara kurallarda None)
        "aciklama": aciklama,        # açıklama mekanizması için gerekçe cümlesi
    }


def kurallari_getir():
    """bilgi tabanındaki 22 kuralı liste olarak döndürür.
    K01-K05: ara kurallar (yeni olgu üretir, zincirleme için)
    K06-K22: karar kuralları (ön tanı + hedef birim üretir)
    """
    kurallar = [
        # ara kurallar (zincirleme)
        kural_olustur("K01", ["ates_var", "lokositoz"], "enfeksiyon",
                      aciklama="Ateş ve lökositoz birlikte olduğu için enfeksiyon olgusu eklendi."),
        kural_olustur("K02", ["enfeksiyon", "tasikardi"], "sirs",
                      aciklama="Enfeksiyona taşikardi eşlik ettiği için SIRS (sistemik yanıt) olgusu eklendi."),
        kural_olustur("K03", ["gogus_agrisi", "troponin_yuksek"], "akut_koroner_sendrom",
                      aciklama="Göğüs ağrısı ve yüksek troponin akut koroner sendromu gösterir."),
        kural_olustur("K04", ["gogus_agrisi", "ckmb_yuksek"], "akut_koroner_sendrom",
                      aciklama="Göğüs ağrısı ve yüksek CK-MB akut koroner sendromu gösterir."),
        kural_olustur("K05", ["hipertansif_kriz", "ileri_yas"], "inme_riski",
                      aciklama="İleri yaşta hipertansif kriz inme riski oluşturur."),

        # karar kuralları
        kural_olustur("K06", ["akut_koroner_sendrom"], "tani_aks", 100,
                      "Akut Koroner Sendrom", "KARDIYOLOJI_YBU",
                      "Akut koroner sendrom olduğu için koroner yoğun bakıma sevk edildi."),
        kural_olustur("K07", ["bradikardi", "hipotansiyon"], "tani_instabil", 98,
                      "Hemodinamik İnstabilite", "KIRMIZI_ALAN",
                      "Düşük nabız ve düşük tansiyon birlikte olduğu için resüsitasyona alındı."),
        kural_olustur("K08", ["sirs", "hipotansiyon"], "tani_septik_sok", 95,
                      "Septik Şok Şüphesi", "GENEL_YBU",
                      "SIRS tablosuna hipotansiyon eklendiği için genel yoğun bakıma sevk edildi."),
        kural_olustur("K09", ["siddetli_agri", "tasikardi", "hipotansiyon"], "tani_ic_kanama", 90,
                      "İç Kanama Şüphesi", "AMELIYATHANE_1",
                      "Şiddetli ağrı, taşikardi ve hipotansiyon iç kanamayı düşündürdüğü için acil cerrahiye yönlendirildi."),
        kural_olustur("K10", ["inme_riski"], "tani_inme", 85,
                      "İnme Şüphesi", "NOROLOJI_INME",
                      "İnme riski olduğu için nöroloji inme ünitesine sevk edildi."),
        kural_olustur("K11", ["hipotansiyon"], "tani_hipotansiyon", 80,
                      "Hipotansiyon", "KIRMIZI_ALAN",
                      "Büyük tansiyon 90'ın altında olduğu için resüsitasyon alanına alındı."),
        kural_olustur("K12", ["sirs"], "tani_sirs", 70,
                      "SIRS / Sistemik Enfeksiyon", "DAHILIYE_SERVISI",
                      "Sistemik enfeksiyon yanıtı olduğu için dahiliye servisine yatırıldı."),
        kural_olustur("K13", ["enfeksiyon"], "tani_enfeksiyon", 50,
                      "Akut Enfeksiyon", "DAHILIYE_SERVISI",
                      "Enfeksiyon bulgusu olduğu için dahiliye servisine yönlendirildi."),
        kural_olustur("K14", ["gogus_agrisi"], "tani_gogus_agrisi", 45,
                      "Göğüs Ağrısı - EKG/Troponin Takibi", "SARI_ALAN",
                      "Göğüs ağrısı olduğu için EKG ve troponin takibiyle gözleme alındı."),
        kural_olustur("K15", ["siddetli_agri"], "tani_siddetli_agri", 40,
                      "Şiddetli Ağrı", "SARI_ALAN",
                      "Ağrı seviyesi 8 ve üstü olduğu için gözlem alanına alındı."),
        kural_olustur("K16", ["ates_var"], "tani_ates", 35,
                      "Ateş Takibi", "SARI_ALAN",
                      "Ateş 38 ve üstü olduğu için gözlem alanına alındı."),
        kural_olustur("K17", ["nabiz_anormal"], "tani_nabiz", 30,
                      "Nabız Bozukluğu", "SARI_ALAN",
                      "Nabız normal aralık dışında olduğu için gözlem alanına alındı."),
        kural_olustur("K18", ["orta_agri"], "tani_orta_agri", 30,
                      "Orta Düzey Ağrı", "SARI_ALAN",
                      "Orta düzey ağrı olduğu için gözlem alanına alındı."),
        kural_olustur("K19", ["hipertansiyon"], "tani_hipertansiyon", 25,
                      "Hipertansiyon Takibi", "SARI_ALAN",
                      "Tansiyon yüksek olduğu için gözlem alanında takibe alındı."),
        kural_olustur("K20", ["risk_bulgusu_yok"], "tani_risksiz", 0,
                      "Ayaktan Poliklinik Muayenesi", "YESIL_ALAN",
                      "Vital bulgular normal olduğu için yeşil alana yönlendirildi."),
        kural_olustur("K21", ["hipertansif_kriz"], "tani_hipertansif_kriz", 75,
                      "Hipertansif Kriz", "KIRMIZI_ALAN",
                      "Tansiyon 180/120 ve üstü olduğu için resüsitasyon alanına alındı."),
        kural_olustur("K22", ["anormal_tahlil"], "tani_anormal_tahlil", 42,
                      "Anormal Tahlil Takibi", "SARI_ALAN",
                      "Tahlil sonuçları normal değil (troponin, CK-MB veya WBC yüksek) olduğu için gözleme alındı."),
    ]
    return kurallar


def cakisma_coz(tetiklenen_kurallar):
    """aynı anda birden fazla karar kuralı tetiklenirse hangisinin
    hedef birimi belirleyeceğine karar verir.
    1. strateji: önceliği (oncelik) büyük olan kazanır
    2. strateji: öncelik eşitse koşul sayısı fazla olan (daha özel) kazanır
    3. strateji: o da eşitse listede önce gelen kazanır (ilk gelen korunur)
    """
    kazanan = None
    for kural in tetiklenen_kurallar:
        if kural["hedef_birim"] is None:
            continue  # ara kurallar birim belirlemez, yarışmaya girmez

        if kazanan is None:
            kazanan = kural
        elif kural["oncelik"] > kazanan["oncelik"]:
            kazanan = kural
        elif kural["oncelik"] == kazanan["oncelik"] and len(kural["kosullar"]) > len(kazanan["kosullar"]):
            kazanan = kural

    return kazanan
