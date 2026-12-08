# Modül 1 - Ajan Mimarisi (PEAS), Ortam Analizi ve Hastane Grafı
# Metehan Şahin (feat/modul1-ajan-graf)
#
# akıllı hastane sisteminin peas analizini ortam özelliklerini ve
# 2 bloklu 3 katlı hastane grafını g=(v,e) burada tutuyoruz
# akış: modül 4-5 -> modül 3 -> modül 1-2 -> gui

# burda list.pop(0) yavas kalmasin diye deque kullandim
from collections import deque
# koordinat ve maliyetlerde sonlu sayi (isfinite) kontrolu icin
import math

try:
    # main.py gibi kök dizinden çalıştırınca models.py doğrudan bulunuyor.
    from models import Dugum
except ImportError:
    # dosyayi tek basina calistirinca models bulunmuyor o yuzden ust klasoru ekledim
    import os
    import sys

    sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
    from models import Dugum


def sistem_genel_peas_getir():
    """Tüm sistemin genel PEAS özetini sözlük olarak döndürür."""
    # not: lidar, canli monitor ve robot hareketleri kavramsal tasarim
    # calisan kodda ornek hasta verisi ve guncellenen graf maliyetleri var
    return {
        "ajan_adi": "Akıllı Hastane ve Otonom Acil Müdahale Sistemi (Bütünleşik Sistem)",
        "ajan_tipi": "Çoklu Ajan Mimarisi (Kural Tabanlı + Bulanık + Rekabetçi + Hedef Tabanlı)",
        "ilgili_moduller": "Modül 1, 2, 3, 4 ve 5 (Tüm Sistem)",
        "kod_karsiligi": "SistemOrtak.vaka_analiz_et(hasta)",
        "P": (
            "Kritik hastaları doğru birime en kısa sürede ve yüksek doğrulukla "
            "ulaştırmak, kısıtlı yatak/ameliyathane kullanımında faydayı artırmak "
            "ve verilen kararları açıklanabilir üretmek."
        ),
        "E": (
            "Acil servis, 3 katlı ve 2 bloklu hastane yerleşkesi, anlık boş yatak ve "
            "ekip kapasitesi, hastaların vital/tahlil verileri ve koridor trafiği."
        ),
        "A": (
            "Ön tanı ve triyaj etiketi atama, yatak/ameliyathane tahsis kararı verme, "
            "planlı operasyonu koruma ya da erteleme, transfer robotu için rota çıkarma."
        ),
        "S": (
            "Simülasyonda: Hasta ve HastaneDurumu nesne alanları, HastaneGrafi düğüm/maliyet "
            "verileri. (Kavramsal donanım karşılığı: vital monitörler, laboratuvar sistemleri, "
            "kaynak doluluk ekranları, konum/engel sensörleri ve asansör durum sinyali.)"
        ),
        # her bilesenin secilme sebebi burada
        "gerekceler": {
            "P": (
                "Acilde vakayı geciktirmek ya da yanlış servise yollamak büyük risk "
                "taşır. Başarıyı sadece hızla değil doğruluk ve açıklanabilirlikle "
                "birlikte ölçmek gerekir."
            ),
            "E": (
                "Kararları hem tıbbi bulgular hem boş yatak/ekip durumu hem de bina "
                "içi fiziksel trafik etkilediği için ortam bu üç katmanı kapsar."
            ),
            "A": (
                "Sistem dışarıyı sadece uyarı basarak değil, klinik yönlendirme, "
                "kaynak ayırma ve robot hareketi başlatarak etkiler."
            ),
            "S": (
                "Doğru karar verebilmek için hasta cihazlarından, hastane kaynak "
                "sisteminden ve koridor algılayıcılarından aynı anda veri gelmelidir."
            ),
        },
    }


def ajan_peas_tablosunu_getir():
    # Triyaj, kaynak paylaşımı ve transfer aşamalarının sensör ve aksiyonları farklı olduğu için
    # sistemi 3 alt ajana böldüm (ortak.py akışıyla uyumlu).
    # donanim sensorleri kavramsal tasarim, kodda ornek veriyle simule ediliyor
    return [
        # 1. alt ajan: modul 4 (said, agah) ve modul 5 (yusuf islam)
        # keskin siniri olmayan degerler ve tibbi kurallar icin model + fayda hibrit secildi
        {
            "ajan_adi": "Akıllı Triyaj ve Klinik Karar Ajanı",
            "ajan_tipi": "Model Tabanlı + Fayda Tabanlı Hibrit Ajan",
            "ilgili_moduller": "Modül 4 (Kural Tabanlı Çıkarım) ve Modül 5 (Bulanık Mantık)",
            "kod_karsiligi": "cikarim_yap(hasta), bulanik_triyaj_hesapla(hasta)",
            "P": (
                "Kritik vakaları (kırmızı alan) kaçırmadan yakalama, ön tanıların "
                "tahlillerle tutarlı olması, 0-100 bulanık puanın gerçek riske "
                "uyması ve adım adım gerekçe üretebilme."
            ),
            "E": (
                "Acil triyaj masası; hastanın vital bulguları, tahlil sonuçları, "
                "tıbbi kurallar ve keskin sınırı olmayan semptom aralıkları "
                "(Hasta, CikarimSonucu, BulanikSonuc)."
            ),
            "A": (
                "Ön tanı listesi çıkarma, risk seviyesi (düşük/orta/yüksek/kritik) "
                "belirleme, hedef klinik birim seçme ve neden-sonuç açıklama izi oluşturma."
            ),
            "S": (
                "Simülasyonda: Hasta sınıfındaki ateş, nabız, tansiyon, ağrı, göğüs ağrısı "
                "ve tahlil alanları. (Kavramsal donanım karşılığı: ateş ölçer, EKG/nabız "
                "monitörü, tansiyon cihazı ve laboratuvar analizörleri.)"
            ),
            "gerekceler": {
                "P": (
                    "Ağır hastayı düşük riskli diye yeşil alana almak en tehlikeli "
                    "hatadır. Doktorun güvenmesi için kararın gerekçesi de görünmelidir."
                ),
                "E": (
                    "37.9 ile 38.1 derece ateş arasında keskin bir sınır yoktur. Ortam "
                    "hem kesin IF-THEN kuralları hem bulanık aralıklar içerir."
                ),
                "A": (
                    "Bu ajan fiziksel taşıma yapmaz; sonraki adımları tetikleyecek "
                    "klinik karar ve öncelik etiketi üretir."
                ),
                "S": (
                    "models.py içindeki Hasta sınıfında tutulan ateş, nabız, tansiyon "
                    "ve tahlil alanları doğrudan bu sensörlere karşılık gelir."
                ),
            },
        },
        # 2. Alt Ajan: Modül 3 (Eren Utku, Yavuz Selim - Minimax ve Alfa-Beta).
        # acil hasta ile planli ameliyat cakismasi sifir toplamli oyun oluyor
        {
            "ajan_adi": "Acil Müdahale ve Kaynak Koordinasyon Ajanı",
            "ajan_tipi": "Fayda Tabanlı ve Rekabetçi Ajan",
            "ilgili_moduller": "Modül 3 (Minimax ve Alfa-Beta Budama)",
            "kod_karsiligi": "minimax_hesapla(...), kaynak_tahsis_et(...)",
            "P": (
                "Kısıtlı YBÜ yatağı, ameliyathane ve cerrahi ekip dağıtımında yüksek "
                "fayda skoru üretme; kritik hastayı bekletmeden planlı ameliyatları "
                "dengede tutma ve Alfa-Beta ile yüksek budama oranı (%) yakalama."
            ),
            "E": (
                "Anlık boş YBÜ yatağı, boş ameliyathane, müsait cerrahi ekip sayısı, "
                "planlı operasyon yükü ve Acil Triyaj Masası ile Planlı Operasyon "
                "Yönetimi arasındaki rekabet (HastaneDurumu, KaynakKarari)."
            ),
            "A": (
                "Yatak veya ameliyathane tahsisini onaylama ya da reddetme, alternatif "
                "uygun birime yönlendirme, gerekirse planlı ameliyatı erteleme."
            ),
            "S": (
                "Simülasyonda: HastaneDurumu kaynak sayaçları, BulanikSonuc.aciliyet_puani "
                "ve CikarimSonucu.hedef_birim girdileri. (Kavramsal donanım karşılığı: "
                "hastane kaynak yönetim ve ameliyat takvimi sistemi.)"
            ),
            "gerekceler": {
                "P": (
                    "Her talebe onay verilemez; acil hasta ile planlı operasyon "
                    "arasında denge kurulmalı ve oyun ağacı gereksiz dallardan arınmalıdır."
                ),
                "E": (
                    "Modül 3 sıfır toplamlı iki oyunculu problem olduğu için ortamın "
                    "odağı kısıtlı HastaneDurumu kaynakları üzerindeki çatışmadır."
                ),
                "A": (
                    "Kaynak yöneticisinin sahaya etkisi sadece birim atama ve ameliyat "
                    "takvimini güncelleme kararlarıdır."
                ),
                "S": (
                    "Tahsis yaparken hem eldeki boş yatak sayısını hem de gelen "
                    "vakanın aciliyet derecesini bilmek zorundadır."
                ),
            },
        },
        # 3. alt ajan: modül 1 ve modül 2 (hüseyin, ahmed)
        # sadece hedefe gitmek yetmiyo, yol + yogunluk + asansor beklemeyi azaltmak lazim
        {
            "ajan_adi": "Otonom Sedye ve İlaç Transfer Robotu",
            "ajan_tipi": "Hedef Tabanlı + Maliyet Duyarlı Ajan",
            "ilgili_moduller": "Modül 1 (Graf Modeli) ve Modül 2 (Arama Algoritmaları)",
            "kod_karsiligi": "HastaneGrafi, bfs/dfs/ucs/greedy/a_star_ara(...)",
            "P": (
                "Başlangıçtan hedef birime ulaşma başarısı, en düşük toplam geçiş maliyeti "
                "g(n) (birim: eşdeğer transfer süresi/puanı = mesafe + yoğunluk + asansör), "
                "sıfır sedye/steril kural ihlali ve A* ile daha az düğüm genişletme."
            ),
            "E": (
                "2 bloklu ve 3 katlı akıllı hastane yerleşke grafı G=(V,E); "
                "ayrı transfer koridorları, zemin ana holü, 1. kat geçiş köprüsü, "
                "3 ayrı asansör çekirdeği ve 2 personel acil merdiveni."
            ),
            "A": (
                "Simülasyonda: geçerli komşu düğüm seçimi ve sedye/steril kısıtlı rota "
                "üretimi (sadece_sedye_uygun, steril_izin filtreleriyle). (Kavramsal donanım: "
                "robot sürüş/dönüş eyleyicileri ve kartlı kapı geçiş isteği.)"
            ),
            "S": (
                "Simülasyonda: başlangıç/hedef düğüm ID'si, HastaneGrafi koordinatları "
                "(x, y, kat), kenar maliyetleri ve kısıt bayrakları. (Kavramsal donanım: "
                "RFID/beacon iç konum, koridor LiDAR'ı ve asansör arıza/doluluk sinyali.)"
            ),
            "gerekceler": {
                "P": (
                    "En az düğüm geçen yol kalabalıksa hastayı geciktirir. O yüzden "
                    "hem eşdeğer transfer süresi/puanı g(n), hem kural uyumu hem genişletilen düğüm sayısı ölçülmelidir."
                ),
                "E": (
                    "Hastaneler tek katlı düz bir grid değildir; klinik odalardan ayrı "
                    "transfer koridorları, bloklar arası köprü, asansörler ve steril hatlar bulunur."
                ),
                "A": (
                    "Graf katmanında geçerli geçiş seçimleri komsulari_getir() filtreleriyle "
                    "kısıtlanır; fiziksel motor ve kartlı kapı kontrolü kavramsal katmandadır."
                ),
                "S": (
                    "Gerçek binada GPS çekmeyeceği için RFID/LiDAR/asansör sensörleri "
                    "kavramsal olarak tanımlanmış, yazılımda ise graf verileriyle simüle edilmiştir."
                ),
            },
        },
    ]


def ortam_karakterizasyonunu_getir():
    """Hastane ortamının 5 temel ve 2 ek özelliğini gerekçeleriyle döndürür."""
    # gercek hastane kismi gozlemlenebilir, stokastik ve dinamik iken
    # graf ustunde rota arama alt problemi tam gozlemlenebilir, deterministik ve statik kaliyor
    return [
        {
            "ozellik": "Gözlemlenebilirlik",
            "deger": "Kısmi Gözlemlenebilir (Partially Observable | Rota Alt Problemi: Tam Gözlemlenebilir)",
            "gerekce": (
                "Sensörler vital bulguları ve boş yatak sayısını okur; ancak tam tetkik "
                "çıkmadan iç patolojiler, hastanenin anlık koridor yoğunluğu veya yoldaki "
                "yeni ambulanslar tümüyle görülemez (anlık yoğunluğun tam görülememesi kısmi "
                "gözlemlenebilirliğe örnektir). Sabit haritada ise tüm düğümler, geçişler "
                "ve maliyetler görülebildiği için rota arama alt problemi tam "
                "gözlemlenebilir kabul edilir."
            ),
        },
        {
            "ozellik": "Belirlenebilirlik",
            "deger": "Stokastik (Stochastic | Rota Alt Problemi: Deterministik)",
            "gerekce": (
                "Hastanın durumu müdahaleye rağmen kötüleşebilir, asansör arızalanabilir "
                "ya da aynı anda birden fazla acil gelebilir. Aynı karar her seferinde "
                "aynı sonucu garantilemez. Sabit maliyetli graf araması kendi içinde "
                "deterministik bir alt problemdir."
            ),
        },
        {
            "ozellik": "Karar Bağlılığı",
            "deger": "Ardışık (Sequential)",
            "gerekce": (
                "Şimdi verilen bir YBÜ yatağı ya da ameliyathane tahsisi sonraki "
                "vakaların kullanabileceği kaynağı azaltır, seçilen birim sonraki rota "
                "süresini etkiler. Kararlar birbirinden kopuk değildir."
            ),
        },
        {
            "ozellik": "Zaman Değişimi",
            "deger": "Dinamik (Rota Alt Problemi: Statik)",
            "gerekce": (
                "Gerçek hastane ajan hesaplama yaparken bile değiştiği için dinamiktir. "
                "Ancak yazılımda arama sırasında graf sabit olduğundan Modül 1-2 rota bulma "
                "alt problemi statiktir; dinamiklik aramalar arası koridor_yogunlugu_guncelle(), "
                "asansor_gecikmesi_uygula() ve asansor_arizasi_uygula() ile simüle edilir."
            ),
        },
        {
            "ozellik": "Ajan Yapısı",
            "deger": "Çoklu Ajan (İşbirlikçi + Rekabetçi | Rota Alt Problemi: Tek Ajanlı)",
            "gerekce": (
                "Bütün sistemde Triyaj Ajanı ile Transfer Robotu işbirlikçi, Modül 3'te "
                "Acil Triyaj Masası ile Planlı Operasyon Yönetimi rekabetçidir. Yalnızca "
                "graf üzerinde rota arama alt problemi ise tek ajanlı (Single-Agent) çözülür."
            ),
        },
        {
            "ozellik": "Durum Uzayı Yapısı (Ek)",
            "deger": "Hibrit (Ayrık + Sürekli)",
            "gerekce": (
                "Odalar ve yatak sayıları ayrık; ateş, nabız, tansiyon ve süre "
                "süreklidir. Modül 5'te bulanık mantık kurmamızın sebebi de budur."
            ),
        },
        {
            "ozellik": "Ortam Bilgisi (Ek)",
            "deger": "Kısmen Bilinen (Partially Known | Rota Alt Problemi: Bilinen)",
            "gerekce": (
                "Sabit haritada kat planı, düğüm geçişleri ve yol maliyetleri baştan "
                "tanımlıdır ve tamamen bilinir (rota alt problemi bilinen ortamdır). "
                "Hastane genelinde ise klinik müdahale eyleminin hastayı kesin "
                "iyileştirme veya kötüleştirme olasılığı, yoğun saatlerde asansör çağırma "
                "veya koridor kullanımının gecikme olasılık dağılımı ve acil kaynak "
                "tahsisinin planlı ameliyatları erteleme olasılığı baştan tam "
                "bilinmediği için genel ortam kısmen bilinen kabul edilir."
            ),
        },
    ]


def peas_ozetini_yazdir():
    # bunu ayri fonksiyon yaptim ki gui cagirirken terminale yazi basmasin
    print("=" * 72)
    print("MODÜL 1 - PEAS ANALİZİ VE ORTAM KARAKTERİZASYONU")
    print("=" * 72)

    # genel sistem ozeti
    genel = sistem_genel_peas_getir()
    print(f"\n[GENEL SİSTEM] {genel['ajan_adi']} ({genel['ajan_tipi']})")
    for harf, baslik in [("P", "Performans"), ("E", "Ortam"), ("A", "Eyleyiciler"), ("S", "Sensörler")]:
        print(f"  {harf} ({baslik}): {genel[harf]}")
        print(f"     Gerekçe: {genel['gerekceler'][harf]}")

    # alt ajanlar tek tek
    for i, ajan in enumerate(ajan_peas_tablosunu_getir(), 1):
        print(f"\n[{i}] {ajan['ajan_adi']} ({ajan['ajan_tipi']})")
        print(f"  Modül: {ajan['ilgili_moduller']} -> {ajan['kod_karsiligi']}")
        for harf, baslik in [("P", "Performans"), ("E", "Ortam"), ("A", "Eyleyiciler"), ("S", "Sensörler")]:
            print(f"  {harf} ({baslik}): {ajan[harf]}")
            print(f"     Gerekçe: {ajan['gerekceler'][harf]}")

    # Ortam özelliklerinin çıktısı.
    print("\n--- ORTAM ÖZELLİKLERİ ---")
    for m in ortam_karakterizasyonunu_getir():
        print(f"- {m['ozellik']}: {m['deger']}")
        print(f"  Gerekçe: {m['gerekce']}")
    print("=" * 72)


_BELIRTILMEDI = object()


class HastaneGrafi:
    """Hastaneyi katlı ve ağırlıklı graf G = (V, E) olarak tutar."""

    _SEZGISEL_TOLERANS = 0.001

    def __init__(self, hastane_adi="Akıllı Sağlık Yerleşkesi (A & B Blok)"):
        self.hastane_adi = hastane_adi

        # id -> Dugum
        self.dugumler = {}

        # buyuk matris yerine komsuluk listesi kullandim, set yerine sirali liste tutuyorum ki bfs/dfs her seferinde ayni sirada gezsin
        self.komsuluk = {}

        # models.py dosyasına dokunmamak için blok ve bölge bilgisini ayrı tutuyorum.
        self.dugum_detaylari = {}
        # kenar ek bilgileri
        self.kenar_detaylari = {}

        # kısa ad gelirse gercek idye cevir
        self.takma_adlar = {
            "POLIKLINIK": "YESIL_ALAN",
            "ACIL_GOZLEM": "SARI_ALAN",
            "YOGUN_BAKIM": "GENEL_YBU",
            "YBU": "GENEL_YBU",
            "AMELIYATHANE": "AMELIYATHANE_1",
            "RESUSITASYON": "KIRMIZI_ALAN",
            "ECZANE": "ECZANE_ROBOT_USSU",
            "INME_UNITESI": "NOROLOJI_INME",
            "NOROLOJI": "NOROLOJI_INME",
            "DAHILIYE": "DAHILIYE_SERVISI",
        }

    def id_duzenle(self, dugum_id, takma_ad_kullan=True):
        """Farklı modüllerden gelen küçük harfli veya Türkçe karakterli ID'leri standartlaştırır."""
        if dugum_id is None:
            return ""

        # turkce harfler upper() da bozulmasin diye tek tek degistiriyorum
        temiz = str(dugum_id).strip()
        harfler = {
            "ç": "c", "Ç": "C",
            "ğ": "g", "Ğ": "G",
            "ı": "i", "İ": "I",
            "ö": "o", "Ö": "O",
            "ş": "s", "Ş": "S",
            "ü": "u", "Ü": "U",
        }
        aday = "_".join(
            "".join(harfler.get(ch, ch) for ch in temiz)
            .replace("-", " ")
            .replace("_", " ")
            .upper()
            .split()
        )

        if aday in self.dugumler:
            return aday
        if takma_ad_kullan and aday in self.takma_adlar:
            hedef_id = self.takma_adlar[aday]
            if hedef_id in self.dugumler:
                return hedef_id
        return aday

    @staticmethod
    def _dugum_kopyala(dugum, dugum_id=None):
        return Dugum(
            dugum_id if dugum_id is not None else dugum.dugum_id,
            dugum.ad,
            dugum.x,
            dugum.y,
            dugum.kat,
        )

    @staticmethod
    def _kenar_asgari_maliyeti(dugum_u, dugum_v, kat_carpani=10):
        # Tum alt sinir denetimlerinde ortak Manhattan + kat * carpan kurali
        return (
            abs(dugum_u.x - dugum_v.x)
            + abs(dugum_u.y - dugum_v.y)
            + abs(dugum_u.kat - dugum_v.kat) * kat_carpani
        )

    def _alt_sinirla_dogrula(self, maliyet, asgari, hata_mesaji):
        # 0.001 toleransi asarsa reddet; tolerans icindeyse alt sinirin altinda saklama
        if maliyet + self._SEZGISEL_TOLERANS < asgari:
            raise ValueError(hata_mesaji)
        if maliyet < asgari:
            return asgari
        return maliyet

    def dugum_ekle(
        self,
        dugum,
        blok=_BELIRTILMEDI,
        bolge=_BELIRTILMEDI,
        birim_tipi=_BELIRTILMEDI,
        aciklama=_BELIRTILMEDI,
        uzerine_yaz=False,
    ):
        # Düğüm ekler veya uzerine_yaz=True iken günceller.
        if not isinstance(dugum, Dugum):
            raise TypeError("Düğüm bilgisi Dugum nesnesi olmalıdır.")
        if not isinstance(dugum.ad, str) or not dugum.ad.strip():
            raise ValueError("Düğüm adı boş olmayan bir metin olmalıdır.")
        dugum_id = self.id_duzenle(dugum.dugum_id, takma_ad_kullan=False)
        if not dugum_id:
            raise ValueError("Düğüm ID boş olamaz.")
        if not uzerine_yaz and dugum_id in self.dugumler:
            raise ValueError(f"Bu düğüm ID zaten mevcut: {dugum_id}")
        if not (self._sonlu_sayi_mi(dugum.x) and self._sonlu_sayi_mi(dugum.y)):
            raise TypeError(f"Koordinatlar sonlu bir sayı olmalıdır: x={dugum.x}, y={dugum.y}")
        if isinstance(dugum.kat, bool) or not isinstance(dugum.kat, int):
            raise TypeError(f"Kat bilgisi tam sayı (int) olmalıdır: kat={dugum.kat}")

        yeni_kopya = self._dugum_kopyala(dugum, dugum_id=dugum_id)

        # guncellerken konum degistiyse hem guncel hem varsayilan maliyet a* alt sinirinin altina dusmesin
        degisecek_kenarlar = []
        if dugum_id in self.dugumler:
            eski_dugum = self.dugumler[dugum_id]
            konum_degisti = (
                eski_dugum.x != yeni_kopya.x
                or eski_dugum.y != yeni_kopya.y
                or eski_dugum.kat != yeni_kopya.kat
            )
            if konum_degisti:
                for (a, b), detay in self.kenar_detaylari.items():
                    if a == dugum_id or b == dugum_id:
                        da = yeni_kopya if a == dugum_id else self.dugumler[a]
                        db = yeni_kopya if b == dugum_id else self.dugumler[b]
                        fiziksel = abs(da.x - db.x) + abs(da.y - db.y)
                        asgari = self._kenar_asgari_maliyeti(da, db)

                        mevcut_maliyet = self.maliyet_getir(a, b)
                        yeni_mevcut = mevcut_maliyet
                        if mevcut_maliyet is not None:
                            yeni_mevcut = self._alt_sinirla_dogrula(
                                mevcut_maliyet,
                                asgari,
                                f"Düğüm güncellemesi ({dugum_id}) {a}->{b} kenarının güncel maliyetinde A* alt sınırını ({asgari}) ihlal ediyor.",
                            )

                        varsayilan_maliyet = detay.get("varsayilan_maliyet")
                        yeni_varsayilan = varsayilan_maliyet
                        if varsayilan_maliyet is not None:
                            yeni_varsayilan = self._alt_sinirla_dogrula(
                                varsayilan_maliyet,
                                asgari,
                                f"Düğüm güncellemesi ({dugum_id}) {a}->{b} kenarının varsayılan maliyetinde A* alt sınırını ({asgari}) ihlal ediyor.",
                            )

                        degisecek_kenarlar.append(
                            (a, b, fiziksel, asgari, yeni_mevcut, yeni_varsayilan)
                        )

        varsayilan_detay = {
            "blok": "A Blok",
            "bolge": "genel",
            "birim_tipi": "birim",
            "aciklama": "",
        }
        mevcut_detay = (
            self.dugum_detaylari.get(dugum_id, {})
            if dugum_id in self.dugumler
            else {}
        )
        guncel_detay = {
            "blok": mevcut_detay.get("blok", varsayilan_detay["blok"]) if blok is _BELIRTILMEDI else blok,
            "bolge": mevcut_detay.get("bolge", varsayilan_detay["bolge"]) if bolge is _BELIRTILMEDI else bolge,
            "birim_tipi": mevcut_detay.get("birim_tipi", varsayilan_detay["birim_tipi"]) if birim_tipi is _BELIRTILMEDI else birim_tipi,
            "aciklama": mevcut_detay.get("aciklama", varsayilan_detay["aciklama"]) if aciklama is _BELIRTILMEDI else aciklama,
        }

        self.dugumler[dugum_id] = yeni_kopya
        # eski komsular silinmesin
        if dugum_id not in self.komsuluk:
            self.komsuluk[dugum_id] = []

        self.dugum_detaylari[dugum_id] = guncel_detay

        # dugumun yeri degistiyse bagli kenarlarin mesafe hesabini da yeniliyoruz
        for a, b, fiziksel, asgari, yeni_mevcut, yeni_varsayilan in degisecek_kenarlar:
            detay = self.kenar_detaylari[(a, b)]
            detay["fiziksel_mesafe"] = fiziksel
            detay["asgari_maliyet"] = asgari
            if yeni_varsayilan is not None:
                detay["varsayilan_maliyet"] = yeni_varsayilan
            if yeni_mevcut is not None:
                for i, (komsu_id, _) in enumerate(self.komsuluk[a]):
                    if komsu_id == b:
                        self.komsuluk[a][i] = (b, yeni_mevcut)
                        break
                detay["ek_maliyet"] = round(yeni_mevcut - fiziksel, 2)

    @staticmethod
    def _sonlu_sayi_mi(deger):
        return not isinstance(deger, bool) and isinstance(deger, (int, float)) and math.isfinite(deger)

    def kenar_ekle(
        self,
        kaynak_id,
        hedef_id,
        maliyet,
        cift_yonlu=True,
        gecis_tipi="koridor",
        sedye_uygun=True,
        aciklama="",
        asgari_maliyet_kontrolu=True,
    ):
        # iki dugum arasi agirlikli baglanti kurar (sedye_uygun=False ise sadece yaya)
        u = self.id_duzenle(kaynak_id)
        v = self.id_duzenle(hedef_id)

        if u not in self.dugumler or v not in self.dugumler:
            raise ValueError(f"Kenar eklenemedi, düğüm bulunamadı: {kaynak_id} -> {hedef_id}")
        if u == v:
            raise ValueError(f"Bir düğüm kendisine bağlanamaz: {u}")
        if not self._sonlu_sayi_mi(maliyet) or maliyet <= 0:
            raise ValueError(f"Kenar maliyeti sonlu ve pozitif (> 0) bir sayı olmalıdır: {maliyet}")

        # yatay mesafe manhattan ile hesaplaniyo asansorde x ve y ayni oldugu icin 0 cikar
        dugum_u = self.dugumler[u]
        dugum_v = self.dugumler[v]
        fiziksel_mesafe = abs(dugum_u.x - dugum_v.x) + abs(dugum_u.y - dugum_v.y)

        # A* sezgiseli asilmasin diye ortak alt sinir kurali; tolerans icindeyse alt sinira ceker.
        asgari_maliyet = self._kenar_asgari_maliyeti(dugum_u, dugum_v)
        if asgari_maliyet_kontrolu:
            maliyet = self._alt_sinirla_dogrula(
                maliyet,
                asgari_maliyet,
                f"Kenar maliyeti ({maliyet}) A* alt sınırından ({asgari_maliyet}) küçük olamaz: {u} -> {v}",
            )
        ek_maliyet = round(maliyet - fiziksel_mesafe, 2)

        yonler = [(u, v), (v, u)] if cift_yonlu else [(u, v)]
        for a, b in yonler:
            komsu_listesi = self.komsuluk[a]
            guncellendi = False
            # varsa sadece maliyeti degistir
            for i, (mevcut_id, _) in enumerate(komsu_listesi):
                if mevcut_id == b:
                    komsu_listesi[i] = (b, maliyet)
                    guncellendi = True
                    break
            if not guncellendi:
                komsu_listesi.append((b, maliyet))

            # sifirlama yapinca lazim oluyo diye ilk maliyeti koruyoruz
            self.kenar_detaylari[(a, b)] = {
                "gecis_tipi": gecis_tipi,
                "fiziksel_mesafe": fiziksel_mesafe,
                "asgari_maliyet": asgari_maliyet,
                "ek_maliyet": ek_maliyet,
                "varsayilan_maliyet": maliyet,
                "sedye_uygun": sedye_uygun,
                "aciklama": aciklama,
            }

    def kenar_kaldir(self, kaynak_id, hedef_id, cift_yonlu=True):
        """Karantina senaryosunda belirtilen kenarı komşuluktan ve detaylardan siler."""
        u = self.id_duzenle(kaynak_id)
        v = self.id_duzenle(hedef_id)
        kaldirilan = 0

        yonler = [(u, v), (v, u)] if cift_yonlu else [(u, v)]
        for a, b in yonler:
            if a in self.komsuluk:
                eski_say = len(self.komsuluk[a])
                self.komsuluk[a] = [(k, m) for k, m in self.komsuluk[a] if k != b]
                if len(self.komsuluk[a]) < eski_say:
                    kaldirilan += 1
            if (a, b) in self.kenar_detaylari:
                del self.kenar_detaylari[(a, b)]

        return kaldirilan > 0

    def dugum_getir(self, dugum_id):
        # disardan degistirirlerse asil graf bozulmasin diye kopya donuyorum
        dugum = self.dugumler.get(self.id_duzenle(dugum_id))
        return self._dugum_kopyala(dugum) if dugum is not None else None

    def komsulari_getir(self, dugum_id, sadece_sedye_uygun=True, steril_izin=True):
        """Modül 2 algoritmaları için filtrelenmiş komşu (hedef_id, maliyet) listesini döndürür."""
        # liste bozulmasin diye kopya donuyoruz
        kanonik = self.id_duzenle(dugum_id)
        komsular = self.komsuluk.get(kanonik, [])
        if not sadece_sedye_uygun and steril_izin:
            return list(komsular)

        uygunlar = []
        for komsu_id, maliyet in komsular:
            detay = self.kenar_detaylari.get((kanonik, komsu_id), {})
            if sadece_sedye_uygun and not detay.get("sedye_uygun", True):
                continue
            if not steril_izin and detay.get("gecis_tipi") == "steril_koridor":
                continue
            uygunlar.append((komsu_id, maliyet))
        return uygunlar

    def maliyet_getir(self, kaynak_id, hedef_id, sadece_sedye_uygun=False, steril_izin=True):
        """İki düğüm arası geçiş maliyetini döndürür."""
        u = self.id_duzenle(kaynak_id)
        v = self.id_duzenle(hedef_id)
        for komsu_id, maliyet in self.komsulari_getir(
            u, sadece_sedye_uygun=sadece_sedye_uygun, steril_izin=steril_izin
        ):
            if komsu_id == v:
                return maliyet
        return None

    def tum_dugumleri_getir(self):
        # tum dugumlerin kopyasi
        return [self._dugum_kopyala(d) for d in self.dugumler.values()]

    def dugum_idlerini_getir(self):
        # sadece id listesi
        return list(self.dugumler.keys())

    def kata_gore_dugumler(self, kat):
        # Seçilen kattaki düğümleri kopya olarak döndürür.
        return [self._dugum_kopyala(d) for d in self.dugumler.values() if d.kat == kat]

    def dugum_detayi_getir(self, dugum_id):
        # kopya dict don
        return dict(self.dugum_detaylari.get(self.id_duzenle(dugum_id), {}))

    def kenar_detayi_getir(self, kaynak_id, hedef_id):
        # iki komsu arasindaki detaylar (kopya)
        u = self.id_duzenle(kaynak_id)
        v = self.id_duzenle(hedef_id)
        return dict(self.kenar_detaylari.get((u, v), {}))

    def tum_kenarlari_getir(self, sadece_sedye_uygun=False, steril_izin=True):
        # Arayüz çiziminde aynı çift yönlü yol iki kez çıkmasın diye tamamen simetrik olanları
        # tek kayıt yapıyoruz; maliyeti veya tipi farklıysa iki yönü ayrı bırakıyoruz.
        gorulen = set()
        kenarlar = []
        for (u, v), detay in self.kenar_detaylari.items():
            ters_detay = self.kenar_detaylari.get((v, u))
            simetrik = (
                ters_detay is not None
                and self.maliyet_getir(u, v) == self.maliyet_getir(v, u)
                and detay.get("gecis_tipi") == ters_detay.get("gecis_tipi")
                and detay.get("sedye_uygun", True) == ters_detay.get("sedye_uygun", True)
            )
            anahtar = tuple(sorted((u, v))) if simetrik else (u, v)
            if anahtar in gorulen:
                continue
            gorulen.add(anahtar)

            if sadece_sedye_uygun and not detay.get("sedye_uygun", True):
                continue
            if not steril_izin and detay.get("gecis_tipi") == "steril_koridor":
                continue

            du = self.dugumler[u]
            dv = self.dugumler[v]
            kenarlar.append(
                {
                    "kaynak": u,
                    "hedef": v,
                    "maliyet": self.maliyet_getir(u, v),
                    "kat_kaynak": du.kat,
                    "kat_hedef": dv.kat,
                    "gecis_tipi": detay.get("gecis_tipi", "koridor"),
                    "sedye_uygun": detay.get("sedye_uygun", True),
                    "cift_yonlu": simetrik,
                    "aciklama": detay.get("aciklama", ""),
                }
            )
        return kenarlar

    def kata_gore_kenarlar(self, kat, sadece_sedye_uygun=False, steril_izin=True):
        # sadece bu kattaki kenarlar
        return [
            k
            for k in self.tum_kenarlari_getir(
                sadece_sedye_uygun=sadece_sedye_uygun, steril_izin=steril_izin
            )
            if k["kat_kaynak"] == kat and k["kat_hedef"] == kat
        ]

    def dikey_kenarlari_getir(self, sadece_sedye_uygun=False, steril_izin=True):
        # katlar arasi asansor ve merdiven kenarlari
        return [
            k
            for k in self.tum_kenarlari_getir(
                sadece_sedye_uygun=sadece_sedye_uygun, steril_izin=steril_izin
            )
            if k["kat_kaynak"] != k["kat_hedef"]
        ]

    def koridor_yogunlugu_guncelle(self, kaynak_id, hedef_id, ek_maliyet, cift_yonlu=True):
        # arka arkaya cagrinca ceza ust uste binmesin diye hep ilk varsayilan maliyetin ustune ekliyoz
        if not self._sonlu_sayi_mi(ek_maliyet) or ek_maliyet < 0:
            raise ValueError(f"Ek maliyet sonlu ve negatif olmayan bir sayı olmalıdır: {ek_maliyet}")

        u = self.id_duzenle(kaynak_id)
        v = self.id_duzenle(hedef_id)
        guncellenen = 0

        yonler = [(u, v), (v, u)] if cift_yonlu else [(u, v)]
        for a, b in yonler:
            detay = self.kenar_detaylari.get((a, b))
            if detay is None:
                continue
            yeni_maliyet = max(detay["asgari_maliyet"], detay["varsayilan_maliyet"] + ek_maliyet)
            for i, (komsu_id, _) in enumerate(self.komsuluk[a]):
                if komsu_id == b:
                    self.komsuluk[a][i] = (b, yeni_maliyet)
                    guncellenen += 1
                    break
            detay["ek_maliyet"] = round(yeni_maliyet - detay["fiziksel_mesafe"], 2)

        return guncellenen > 0

    def _gecerli_asansor_saftlari(self):
        # graftaki dikey asansör kenarlarından geçerli asansör isimlerini çıkarıyo
        saftlar = set()
        for (u, v), detay in self.kenar_detaylari.items():
            if (
                "asansor" in detay.get("gecis_tipi", "")
                and "_K" in u
                and self.dugumler[u].kat != self.dugumler[v].kat
            ):
                saftlar.add(u.rsplit("_K", 1)[0])
        return saftlar

    def asansor_arizasi_uygula(self, asansor_koku):
        """Geçerli asansör şaftının dikey bağlantılarını kapatır; etkilenen yönlü kenar sayısını döner."""
        # bos ya da yanlis asansor adi gelirse hic biseye dokunmadan 0 doner
        kok = self.id_duzenle(asansor_koku, takma_ad_kullan=False)
        if not kok or kok not in self._gecerli_asansor_saftlari():
            return 0

        on_ek = f"{kok}_K"
        kapatilacak_hatlar = [
            (u, v)
            for (u, v), detay in self.kenar_detaylari.items()
            if (
                "asansor" in detay["gecis_tipi"]
                and u.startswith(on_ek)
                and v.startswith(on_ek)
                and self.dugumler[u].kat != self.dugumler[v].kat
            )
        ]
        kapatilan = 0
        for u, v in kapatilacak_hatlar:
            if self.kenar_kaldir(u, v, cift_yonlu=False):
                kapatilan += 1
        return kapatilan

    def asansor_gecikmesi_uygula(self, asansor_koku, ek_gecikme=40):
        """Geçerli asansör şaftının dikey bağlantılarına gecikme ekler; etkilenen yönlü kenar sayısını döner."""
        # asansör bozulmamış ama sıra çoksa sadece maliyetini artırır
        if not self._sonlu_sayi_mi(ek_gecikme) or ek_gecikme < 0:
            raise ValueError(f"Asansör gecikmesi sonlu ve negatif olmayan sayı olmalıdır: {ek_gecikme}")

        kok = self.id_duzenle(asansor_koku, takma_ad_kullan=False)
        if not kok or kok not in self._gecerli_asansor_saftlari():
            return 0

        on_ek = f"{kok}_K"
        etkilenen = 0
        for (u, v), detay in self.kenar_detaylari.items():
            if (
                "asansor" in detay["gecis_tipi"]
                and u.startswith(on_ek)
                and v.startswith(on_ek)
                and self.dugumler[u].kat != self.dugumler[v].kat
            ):
                yeni_maliyet = max(detay["asgari_maliyet"], detay["varsayilan_maliyet"] + ek_gecikme)
                for i, (komsu_id, _) in enumerate(self.komsuluk[u]):
                    if komsu_id == v:
                        self.komsuluk[u][i] = (v, yeni_maliyet)
                        etkilenen += 1
                        break
                detay["ek_maliyet"] = round(yeni_maliyet - detay["fiziksel_mesafe"], 2)
        return etkilenen

    def maliyetleri_sifirla(self):
        # acik kenarlari ilk maliyete cek (silinenleri acmak icin varsayilan_graf_olustur lazim)
        for (u, v), detay in self.kenar_detaylari.items():
            varsayilan = detay["varsayilan_maliyet"]
            for i, (komsu_id, _) in enumerate(self.komsuluk[u]):
                if komsu_id == v:
                    self.komsuluk[u][i] = (v, varsayilan)
                    break
            detay["ek_maliyet"] = round(varsayilan - detay["fiziksel_mesafe"], 2)

    def ulasilabilir_mi(self, baslangic_id, hedef_id, sadece_sedye_uygun=True, steril_izin=True):
        """BFS ile iki düğüm arasında geçerli bir yol olup olmadığını kontrol eder."""
        # dönüp durmasın diye gezilenleri set içinde tutuyoruz
        baslangic = self.id_duzenle(baslangic_id)
        hedef = self.id_duzenle(hedef_id)
        if baslangic not in self.dugumler or hedef not in self.dugumler:
            return False
        if baslangic == hedef:
            return True

        ziyaret = {baslangic}
        kuyruk = deque([baslangic])

        while kuyruk:
            su_anki = kuyruk.popleft()
            for komsu_id, _ in self.komsulari_getir(
                su_anki, sadece_sedye_uygun=sadece_sedye_uygun, steril_izin=steril_izin
            ):
                if komsu_id == hedef:
                    return True
                if komsu_id not in ziyaret:
                    ziyaret.add(komsu_id)
                    kuyruk.append(komsu_id)

        return False

    def ulasilamayan_dugumleri_getir(
        self, baslangic_id="ACIL_GIRIS", sadece_sedye_uygun=True, steril_izin=True
    ):
        # baslangictan ulasilamayan izole dugumleri doner (baslangic yoksa hepsini doner)
        baslangic = self.id_duzenle(baslangic_id)
        if baslangic not in self.dugumler:
            return list(self.dugumler.keys())

        ziyaret = {baslangic}
        kuyruk = deque([baslangic])

        while kuyruk:
            su_anki = kuyruk.popleft()
            for komsu_id, _ in self.komsulari_getir(
                su_anki, sadece_sedye_uygun=sadece_sedye_uygun, steril_izin=steril_izin
            ):
                if komsu_id not in ziyaret:
                    ziyaret.add(komsu_id)
                    kuyruk.append(komsu_id)

        return [dugum_id for dugum_id in self.dugumler if dugum_id not in ziyaret]

    def graf_bagli_mi(
        self,
        baslangic_id=None,
        sadece_sedye_uygun=True,
        steril_izin=True,
        guclu_baglilik=True,
    ):
        """Grafın güçlü veya tek yönlü bağlı olup olmadığını döndürür."""
        # guclu_baglilik=True iken gidiş + dönüş (ters bfs) kontrolü yapıyor.
        if not self.dugumler:
            return False

        if baslangic_id is None:
            baslangic = "ACIL_GIRIS" if "ACIL_GIRIS" in self.dugumler else next(iter(self.dugumler))
        else:
            baslangic = self.id_duzenle(baslangic_id)
            if baslangic not in self.dugumler:
                return False

        if self.ulasilamayan_dugumleri_getir(
            baslangic, sadece_sedye_uygun=sadece_sedye_uygun, steril_izin=steril_izin
        ):
            return False

        if not guclu_baglilik:
            return True

        ters_komsuluk = {dugum_id: [] for dugum_id in self.dugumler}
        for u in self.dugumler:
            for v, _ in self.komsulari_getir(
                u, sadece_sedye_uygun=sadece_sedye_uygun, steril_izin=steril_izin
            ):
                ters_komsuluk[v].append(u)

        ziyaret = {baslangic}
        kuyruk = deque([baslangic])
        while kuyruk:
            su_anki = kuyruk.popleft()
            for kaynak in ters_komsuluk.get(su_anki, []):
                if kaynak not in ziyaret:
                    ziyaret.add(kaynak)
                    kuyruk.append(kaynak)

        return len(ziyaret) == len(self.dugumler)

    def sezgisel_uygunluk_kontrolu(self, kat_carpani=10):
        # A* dogru calissin diye h(n) gercek maliyeti gecemez, kenar_ekle ile ayni alt sinir kurali kullanilir
        if not self._sonlu_sayi_mi(kat_carpani) or kat_carpani < 0:
            raise ValueError(
                f"Kat çarpanı sonlu ve negatif olmayan bir sayı olmalıdır: {kat_carpani}"
            )
        ihlaller = []
        for (u, v), detay in self.kenar_detaylari.items():
            maliyet = self.maliyet_getir(u, v)
            varsayilan = detay.get("varsayilan_maliyet")
            d1 = self.dugumler[u]
            d2 = self.dugumler[v]
            en_az = self._kenar_asgari_maliyeti(d1, d2, kat_carpani=kat_carpani)

            if maliyet < en_az:
                ihlaller.append(
                    f"{u}->{v}: maliyet ({maliyet}) < asgari ({en_az:.2f})"
                )
            if varsayilan is not None and varsayilan < en_az:
                ihlaller.append(
                    f"{u}->{v}: varsayilan_maliyet ({varsayilan}) < asgari ({en_az:.2f})"
                )

        return len(ihlaller) == 0, ihlaller

    def graf_ozeti_getir(self):
        # Graf özetini sözlük olarak döner (simetrik kenarlar tum_kenarlari_getir ile tek sayılır).
        kat_sayilari = {}
        for dugum in self.dugumler.values():
            kat_sayilari[dugum.kat] = kat_sayilari.get(dugum.kat, 0) + 1

        kenar_listesi = self.tum_kenarlari_getir(sadece_sedye_uygun=False, steril_izin=True)
        sedye_uygun = sum(1 for k in kenar_listesi if k.get("sedye_uygun", True))
        merdiven = sum(1 for k in kenar_listesi if k.get("gecis_tipi") == "personel_merdiveni")

        sezgisel_ok, _ = self.sezgisel_uygunluk_kontrolu()
        return {
            "hastane_adi": self.hastane_adi,
            "dugum_sayisi": len(self.dugumler),
            "benzersiz_kenar_sayisi": len(kenar_listesi),
            "sedye_uygun_kenar_sayisi": sedye_uygun,
            "personel_merdiveni_sayisi": merdiven,
            "yonlu_kenar_sayisi": len(self.kenar_detaylari),
            "kat_dagilimi": dict(sorted(kat_sayilari.items())),
            "bagli_mi": self.graf_bagli_mi(),
            "sezgisel_uygun_mu": sezgisel_ok,
        }

    def kat_planini_yazdir(self):
        # kat kat tum dugumleri yazdir
        ozet = self.graf_ozeti_getir()
        print("\n" + "=" * 72)
        print(f"HASTANE GRAFI: {ozet['hastane_adi']}")
        print(
            f"Düğüm: {ozet['dugum_sayisi']} | Bağlantı: {ozet['benzersiz_kenar_sayisi']} "
            f"({ozet['sedye_uygun_kenar_sayisi']} sedye, {ozet['personel_merdiveni_sayisi']} merdiven) | "
            f"Bağlı mı: {ozet['bagli_mi']} | Sezgisel uygun: {ozet['sezgisel_uygun_mu']}"
        )
        print("=" * 72)

        kat_adlari = {
            0: "KAT 0 (Zemin Kat - Acil Servis ve Tanı)",
            1: "KAT 1 (1. Kat - Yoğun Bakım ve Ameliyathaneler)",
            2: "KAT 2 (2. Kat - Servisler ve Eczane Robot Üssü)",
        }

        for kat in sorted(ozet["kat_dagilimi"].keys()):
            print(f"\n--- {kat_adlari.get(kat, f'KAT {kat}')} ---")
            for dugum in self.kata_gore_dugumler(kat):
                detay = self.dugum_detayi_getir(dugum.dugum_id)
                parcalar = []
                for komsu_id, maliyet in self.komsulari_getir(dugum.dugum_id, sadece_sedye_uygun=False):
                    k_detay = self.kenar_detayi_getir(dugum.dugum_id, komsu_id)
                    etiket = "" if k_detay.get("sedye_uygun", True) else " [sadece personel]"
                    parcalar.append(f"{komsu_id}({maliyet}{etiket})")
                print(
                    f"  {dugum.dugum_id} | {dugum.ad} | "
                    f"({dugum.x}, {dugum.y}) [{detay.get('blok', '')}]"
                )
                print("     -> " + ", ".join(parcalar))


def varsayilan_graf_olustur():
    """2 bloklu, 3 katlı, 30 düğümlü varsayılan hastane grafını kurar."""
    # a blokta acil ybu ve servisler, b blokta lab ameliyathane ve eczane var
    # odalar koridora tek kapidan bagli ki baska klinik odanin icinden gecilmesin, asansorler ayni hizada
    graf = HastaneGrafi("Akıllı Sağlık Yerleşkesi (A & B Blok)")

    # kat 0 (13 dugum)
    kat0_dugumler = [
        (Dugum("ACIL_GIRIS", "Ambulans ve Acil Giriş Kapısı", 20, 0, 0),
         "A Blok", "kirmizi", "giris", "112 ambulans ve yürüyerek gelen acil hasta girişi"),
        (Dugum("TRIYAJ_MASASI", "Triyaj ve İlk Değerlendirme Masası", 20, 12, 0),
         "A Blok", "sari", "triyaj", "Vital bulgu ölçümü ve ilk önceliklendirme noktası"),
        (Dugum("ACIL_TRANSFER_KORIDORU", "Acil Servis Sedye Transfer Koridoru", 20, 26, 0),
         "A Blok", "gecis", "koridor", "Kırmızı/Sarı alan, Radyoloji ve Asansörü bağlayan iç koridor"),
        (Dugum("KIRMIZI_ALAN", "Acil Resüsitasyon (Kırmızı Alan)", 5, 22, 0),
         "A Blok", "kirmizi", "mudahale", "Hayati tehlikesi olan kritik vakalar için alan"),
        (Dugum("SARI_ALAN", "Acil Gözlem ve Müdahale (Sarı Alan)", 30, 20, 0),
         "A Blok", "sari", "gozlem", "Orta öncelikli acil gözlem ve serum müdahale alanı"),
        (Dugum("YESIL_ALAN", "Hızlı Bakı ve Poliklinik (Yeşil Alan)", 5, 8, 0),
         "A Blok", "yesil", "poliklinik", "Ayaktan gelen düşük riskli hastalar"),
        (Dugum("RADYOLOJI", "Acil Görüntüleme (BT / MR / Röntgen)", 5, 38, 0),
         "A Blok", "tani", "goruntuleme", "Acil transfer koridoruna bağlı BT/MR odası"),
        (Dugum("ZEMIN_ANA_HOL", "Zemin Kat Merkezi Dağıtım Holü", 45, 26, 0),
         "A Blok", "gecis", "hol", "Ziyaretçi ve poliklinik trafiğinin yoğun olduğu ana hol"),
        (Dugum("B_SERVIS_KORIDORU_K0", "B Blok Zemin Kat Servis Koridoru", 60, 12, 0),
         "B Blok", "gecis", "koridor", "Laboratuvar önü ve B Blok asansör holü bağlantı koridoru"),
        (Dugum("LABORATUVAR", "Acil Laboratuvar ve Kan Bankası", 60, 4, 0),
         "B Blok", "tani", "laboratuvar", "Troponin, CK-MB, tam kan ve çapraz karşılaştırma"),
        (Dugum("ACIL_ASANSOR_K0", "Kırmızı Kod Sedye Asansörü (Kat 0)", 15, 42, 0),
         "A Blok", "kirmizi", "asansor", "Sadece acil sedye ve kritik hasta transfer asansörü"),
        (Dugum("GENEL_ASANSOR_K0", "Genel Hasta/Ziyaretçi Asansörü (Kat 0)", 45, 42, 0),
         "A Blok", "gecis", "asansor", "Genel kullanıma açık yoğun asansör çekirdeği"),
        (Dugum("B_ASANSOR_K0", "B Blok Cerrahi ve Servis Asansörü (Kat 0)", 80, 26, 0),
         "B Blok", "cerrahi", "asansor", "B Blok ameliyathane ve eczane hattına çıkan asansör"),
    ]

    # kat 1 - yogun bakim ve ameliyathaneler (10 dugum)
    kat1_dugumler = [
        (Dugum("ACIL_ASANSOR_K1", "Kırmızı Kod Sedye Asansörü (Kat 1)", 15, 42, 1),
         "A Blok", "kirmizi", "asansor", "Acil asansörün 1. kat yoğun bakım çıkışı"),
        (Dugum("GENEL_ASANSOR_K1", "Genel Hasta/Ziyaretçi Asansörü (Kat 1)", 45, 42, 1),
         "A Blok", "gecis", "asansor", "Genel asansörün 1. kat çıkışı"),
        (Dugum("YBU_KORIDORU_K1", "1. Kat Yoğun Bakım Giriş ve Transfer Holü", 35, 34, 1),
         "A Blok", "gecis", "koridor", "Kardiyoloji YBÜ, Genel YBÜ ve geçiş köprüsünü bağlayan hol"),
        (Dugum("KARDIYOLOJI_YBU", "Koroner / Kardiyoloji Yoğun Bakım", 25, 22, 1),
         "A Blok", "kritik", "ybu", "Akut koroner sendrom ve yüksek troponin vakaları"),
        (Dugum("GENEL_YBU", "Genel Erişkin Yoğun Bakım", 45, 22, 1),
         "A Blok", "kritik", "ybu", "Çoklu travma, sepsis ve genel yoğun bakım ünitesi"),
        (Dugum("GECIS_KOPRUSU_K1", "A-B Blok Kapalı Geçiş Köprüsü (Kat 1)", 62, 26, 1),
         "Köprü", "gecis", "kopru", "A Blok yoğun bakım holü ile B Blok cerrahiyi bağlayan köprü"),
        (Dugum("B_ASANSOR_K1", "B Blok Cerrahi ve Servis Asansörü (Kat 1)", 80, 26, 1),
         "B Blok", "cerrahi", "asansor", "B Blok asansörünün 1. kat ameliyathane çıkışı"),
        (Dugum("STERIL_KORIDOR_K1", "Steril Cerrahi Hazırlık Koridoru", 80, 12, 1),
         "B Blok", "steril", "koridor", "Cerrahi el yıkama ve steril hazırlık koridoru"),
        (Dugum("AMELIYATHANE_1", "Acil Cerrahi Ameliyathane-1", 65, 12, 1),
         "B Blok", "kritik", "ameliyathane", "7/24 acil cerrahi müdahale salonu"),
        (Dugum("AMELIYATHANE_2", "Planlı Operasyon Ameliyathane-2", 95, 12, 1),
         "B Blok", "cerrahi", "ameliyathane", "Elektif/planlı cerrahi operasyon salonu"),
    ]

    # Kat 2: Nöroloji, Dahiliye ve Eczane Robot Üssü (7 düğüm).
    kat2_dugumler = [
        (Dugum("ACIL_ASANSOR_K2", "Kırmızı Kod Sedye Asansörü (Kat 2)", 15, 42, 2),
         "A Blok", "kirmizi", "asansor", "Acil asansörün 2. kat nöroloji/inme çıkışı"),
        (Dugum("GENEL_ASANSOR_K2", "Genel Hasta/Ziyaretçi Asansörü (Kat 2)", 45, 42, 2),
         "A Blok", "gecis", "asansor", "Genel asansörün 2. kat servis çıkışı"),
        (Dugum("SERVIS_KORIDORU_K2", "2. Kat Klinik Servis ve Transfer Koridoru", 45, 34, 2),
         "A Blok", "gecis", "koridor", "Nöroloji/İnme, Dahiliye ve B Blok asansör bağlantısı"),
        (Dugum("NOROLOJI_INME", "Nöroloji ve Akut İnme Ünitesi", 25, 22, 2),
         "A Blok", "kritik", "servis", "Akut inme ve nörolojik aciller birimi"),
        (Dugum("DAHILIYE_SERVISI", "Dahiliye ve Enfeksiyon Servisi", 55, 22, 2),
         "A Blok", "servis", "servis", "Yüksek ateş, enfeksiyon ve dahili yatış servisi"),
        (Dugum("B_ASANSOR_K2", "B Blok Cerrahi ve Servis Asansörü (Kat 2)", 80, 26, 2),
         "B Blok", "servis", "asansor", "B Blok asansörünün 2. kat eczane çıkışı"),
        (Dugum("ECZANE_ROBOT_USSU", "Merkezi Eczane ve Otonom İlaç Robotu Üssü", 80, 12, 2),
         "B Blok", "servis", "eczane", "Acil ilaç ve kan ürünü dağıtım robotu şarj/dolum üssü"),
    ]

    # dugumleri grafa at
    for dugum, blok, bolge, birim_tipi, aciklama in kat0_dugumler + kat1_dugumler + kat2_dugumler:
        graf.dugum_ekle(dugum, blok=blok, bolge=bolge, birim_tipi=birim_tipi, aciklama=aciklama)

    # ana hol (68) ve 3 farkli asansor hizi algoritmalar arasindaki farki gostermek icin ozel secildi
    # mesela bfs adim sayip kalabaliga daliyo, greedy yakinliga kaniyo, a* ve ucs sakin ve ucuz yoldan gidiyo
    kenarlar = [
        # Kat 0 koridorları (15 bağlantı, odalar sadece koridordan açılır).
        ("ACIL_GIRIS", "TRIYAJ_MASASI", 12, "koridor", True, "Acil girişten triyaj bankosuna doğrudan geçiş"),
        ("ACIL_GIRIS", "ZEMIN_ANA_HOL", 68, "kalabalik_koridor", True, "Ziyaretçi ve kayıt sırası yüzünden sıkışık ana hol kestirmesi"),
        ("TRIYAJ_MASASI", "ACIL_TRANSFER_KORIDORU", 15, "acil_koridor", True, "Triyajdan acil iç sedye transfer koridoruna geçiş"),
        ("TRIYAJ_MASASI", "YESIL_ALAN", 20, "kalabalik_koridor", True, "Ayaktan poliklinik bekleme girişi"),
        ("TRIYAJ_MASASI", "B_SERVIS_KORIDORU_K0", 42, "koridor", True, "Triyajdan B Blok servis koridoruna doğrudan geçiş"),
        ("ACIL_TRANSFER_KORIDORU", "KIRMIZI_ALAN", 20, "acil_koridor", True, "Transfer koridorundan Kırmızı Alan girişi"),
        ("ACIL_TRANSFER_KORIDORU", "SARI_ALAN", 17, "koridor", True, "Transfer koridorundan Sarı Gözlem girişi"),
        ("ACIL_TRANSFER_KORIDORU", "RADYOLOJI", 28, "acil_koridor", True, "Transfer koridorundan acil BT/MR odasına geçiş"),
        ("ACIL_TRANSFER_KORIDORU", "ACIL_ASANSOR_K0", 22, "acil_koridor", True, "Transfer koridorundan Kırmızı Kod sedye asansörüne bağlantı"),
        ("ACIL_TRANSFER_KORIDORU", "ZEMIN_ANA_HOL", 35, "kalabalik_koridor", True, "Acil transfer koridorundan zemin ana hole çıkış"),
        ("ZEMIN_ANA_HOL", "GENEL_ASANSOR_K0", 28, "kalabalik_koridor", True, "Ana holden genel asansörlere kalabalık bekleme alanı"),
        ("ZEMIN_ANA_HOL", "B_SERVIS_KORIDORU_K0", 36, "kalabalik_koridor", True, "Zemin ana holden B Blok servis koridoruna geçiş"),
        ("ZEMIN_ANA_HOL", "B_ASANSOR_K0", 40, "koridor", True, "Zemin kattan B Blok asansör holüne geçiş"),
        ("B_SERVIS_KORIDORU_K0", "LABORATUVAR", 10, "koridor", True, "B Blok servis koridorundan Laboratuvar kapısı"),
        ("B_SERVIS_KORIDORU_K0", "B_ASANSOR_K0", 35, "koridor", True, "B Blok servis koridorundan B Blok asansör holüne geçiş"),

        # asansorler (acil 10, b blok 14, genel 26)
        ("ACIL_ASANSOR_K0", "ACIL_ASANSOR_K1", 10, "acil_asansor", True, "Kırmızı Kod sedye asansörü Kat 0 -> Kat 1"),
        ("ACIL_ASANSOR_K1", "ACIL_ASANSOR_K2", 10, "acil_asansor", True, "Kırmızı Kod sedye asansörü Kat 1 -> Kat 2"),
        ("GENEL_ASANSOR_K0", "GENEL_ASANSOR_K1", 26, "genel_asansor", True, "Genel asansör bekleme ve kat çıkış süresi (Kat 0 -> Kat 1)"),
        ("GENEL_ASANSOR_K1", "GENEL_ASANSOR_K2", 26, "genel_asansor", True, "Genel asansör bekleme ve kat çıkış süresi (Kat 1 -> Kat 2)"),
        ("B_ASANSOR_K0", "B_ASANSOR_K1", 14, "servis_asansor", True, "B Blok cerrahi/servis asansörü Kat 0 -> Kat 1"),
        ("B_ASANSOR_K1", "B_ASANSOR_K2", 14, "servis_asansor", True, "B Blok cerrahi/servis asansörü Kat 1 -> Kat 2"),

        # personel merdivenleri (sedye cikamaz)
        ("ACIL_TRANSFER_KORIDORU", "YBU_KORIDORU_K1", 35, "personel_merdiveni", False, "Acil transfer koridorundan YBÜ holüne personel merdiveni (sedye çıkamaz)"),
        ("ZEMIN_ANA_HOL", "YBU_KORIDORU_K1", 30, "personel_merdiveni", False, "Zemin ana holden YBÜ holüne personel merdiveni (sedye çıkamaz)"),

        # Kat 1 bağlantıları (10 yatay geçiş).
        ("ACIL_ASANSOR_K1", "YBU_KORIDORU_K1", 29, "acil_koridor", True, "Acil asansörden 1. kat yoğun bakım transfer holüne çıkış"),
        ("GENEL_ASANSOR_K1", "YBU_KORIDORU_K1", 22, "koridor", True, "Genel asansörden 1. kat yoğun bakım transfer holüne çıkış"),
        ("YBU_KORIDORU_K1", "KARDIYOLOJI_YBU", 23, "steril_koridor", True, "YBÜ transfer holünden Kardiyoloji YBÜ kapısı"),
        ("YBU_KORIDORU_K1", "GENEL_YBU", 23, "steril_koridor", True, "YBÜ transfer holünden Genel YBÜ kapısı"),
        ("YBU_KORIDORU_K1", "GECIS_KOPRUSU_K1", 36, "gecis_koprusu", True, "YBÜ transfer holünden A-B geçiş köprüsüne çıkış"),
        ("GECIS_KOPRUSU_K1", "B_ASANSOR_K1", 19, "gecis_koprusu", True, "Köprüden B Blok 1. kat asansör holüne geçiş"),
        ("GECIS_KOPRUSU_K1", "STERIL_KORIDOR_K1", 34, "steril_koridor", True, "Köprüden steril cerrahi hazırlık koridoruna hava kilidi geçişi"),
        ("B_ASANSOR_K1", "STERIL_KORIDOR_K1", 15, "steril_koridor", True, "B Blok asansörden steril cerrahi hazırlık koridoruna giriş"),
        ("STERIL_KORIDOR_K1", "AMELIYATHANE_1", 16, "steril_koridor", True, "Steril koridordan Ameliyathane-1 kapısı"),
        ("STERIL_KORIDOR_K1", "AMELIYATHANE_2", 16, "steril_koridor", True, "Steril koridordan Ameliyathane-2 kapısı"),

        # kat 2 kenarlari
        ("ACIL_ASANSOR_K2", "SERVIS_KORIDORU_K2", 39, "acil_koridor", True, "Acil asansörden 2. kat servis transfer koridoruna çıkış"),
        ("GENEL_ASANSOR_K2", "SERVIS_KORIDORU_K2", 12, "koridor", True, "Genel asansörden 2. kat servis transfer koridoruna çıkış"),
        ("SERVIS_KORIDORU_K2", "NOROLOJI_INME", 33, "acil_koridor", True, "2. kat servis koridorundan Nöroloji ve İnme Ünitesi girişi"),
        ("SERVIS_KORIDORU_K2", "DAHILIYE_SERVISI", 24, "koridor", True, "2. kat servis koridorundan Dahiliye Servisi girişi"),
        ("SERVIS_KORIDORU_K2", "B_ASANSOR_K2", 45, "koridor", True, "2. kat servis koridorundan B Blok asansör holüne geçiş"),
        ("B_ASANSOR_K2", "ECZANE_ROBOT_USSU", 15, "koridor", True, "Merkezi eczane ve ilaç robotu istasyonu bağlantısı"),
    ]

    # hepsini cift yonlu ekle
    for u, v, maliyet, gecis_tipi, sedye_uygun, aciklama in kenarlar:
        graf.kenar_ekle(
            u, v, maliyet, cift_yonlu=True, gecis_tipi=gecis_tipi, sedye_uygun=sedye_uygun, aciklama=aciklama
        )

    return graf


def alternatif_guzergah_grafi_olustur():
    """Acil asansör arızalı ve ana hol yoğun (+40) iken alternatif rota senaryosunu kurar."""
    graf = varsayilan_graf_olustur()
    graf.hastane_adi = "Akıllı Sağlık Yerleşkesi (Alternatif Güzergah Senaryosu)"
    graf.asansor_arizasi_uygula("ACIL_ASANSOR")
    graf.koridor_yogunlugu_guncelle("ZEMIN_ANA_HOL", "GENEL_ASANSOR_K0", ek_maliyet=40)
    return graf


def baglantisiz_karantina_grafi_olustur():
    # karantina senaryosu: a ve b blok arasi 6 kapiyi kapatinca b blokta 9 dugum izole kaliyo
    # diger algoritmalar yol bulamayinca cokuyor mu diye bunu kullancaz
    graf = varsayilan_graf_olustur()
    graf.hastane_adi = "Akıllı Sağlık Yerleşkesi (B Blok Karantina / Bağlantısız Harita)"

    # a-b blok gecitlerini cift yonlu sil
    kapatilacak_kapilar = [
        ("TRIYAJ_MASASI", "B_SERVIS_KORIDORU_K0"),
        ("ZEMIN_ANA_HOL", "B_SERVIS_KORIDORU_K0"),
        ("ZEMIN_ANA_HOL", "B_ASANSOR_K0"),
        ("GECIS_KOPRUSU_K1", "B_ASANSOR_K1"),
        ("GECIS_KOPRUSU_K1", "STERIL_KORIDOR_K1"),
        ("SERVIS_KORIDORU_K2", "B_ASANSOR_K2"),
    ]
    for u, v in kapatilacak_kapilar:
        graf.kenar_kaldir(u, v, cift_yonlu=True)

    return graf


def test_haritalarini_getir():
    # 3 senaryo haritasini hazir rotalarla birlikte paketler
    return {
        "varsayilan": {
            "graf": varsayilan_graf_olustur(),
            "aciklama": "Normal işleyiş; tüm koridor ve asansörler açık (30 düğüm, 39 bağlantı).",
            "ornek_rotalar": [
                ("acil_giris", "KARDIYOLOJI_YBU"),
                ("acil_giris", "AMELIYATHANE_1"),
                ("acil_giris", "DAHILIYE_SERVISI"),
            ],
        },
        "alternatif_guzergah": {
            "graf": alternatif_guzergah_grafi_olustur(),
            "aciklama": "ACIL_ASANSOR servis dışı (geçiş kapalı) ve ZEMIN_ANA_HOL yoğun (+40); alternatif rota testi.",
            "ornek_rotalar": [
                ("acil_giris", "KARDIYOLOJI_YBU"),
                ("acil_giris", "NOROLOJI_INME"),
            ],
        },
        "baglantisiz_karantina": {
            "graf": baglantisiz_karantina_grafi_olustur(),
            "aciklama": "B Blok karantinada; A Blok içi açık ama B Blok'taki 9 düğüm izole.",
            "ornek_rotalar": [
                ("acil_giris", "KARDIYOLOJI_YBU"),
                ("acil_giris", "AMELIYATHANE_1"),
                ("acil_giris", "ECZANE_ROBOT_USSU"),
            ],
        },
    }


def ornek_kullanim_goster():
    """Üç test haritasında bağlılık ve örnek ulaşılabilirlik sonuçlarını yazdırır."""
    print("\n" + "=" * 72)
    print("ÖRNEK GRAF OKUMA VE TEST HARİTALARI")
    print("=" * 72)

    for anahtar, paket in test_haritalarini_getir().items():
        graf = paket["graf"]
        ozet = graf.graf_ozeti_getir()
        print(f"\n[{anahtar.upper()}] {graf.hastane_adi}")
        print(f"  Açıklama: {paket['aciklama']}")
        print(f"  Durum: bağlı={ozet['bagli_mi']} | sezgisel_uygun={ozet['sezgisel_uygun_mu']}")

        for bas_ham, hed_ham in paket["ornek_rotalar"]:
            bas = graf.dugum_getir(bas_ham)
            hed = graf.dugum_getir(hed_ham)
            if bas is None or hed is None:
                print(f"  Rota: Geçersiz düğüm ({bas_ham} -> {hed_ham})")
                continue
            ulasim = graf.ulasilabilir_mi(bas_ham, hed_ham)
            print(
                f"  Rota: {bas.dugum_id} ({bas.x},{bas.y},K{bas.kat}) -> "
                f"{hed.dugum_id} ({hed.x},{hed.y},K{hed.kat}) | Ulaşılabilir: {ulasim}"
            )

        izoleler = graf.ulasilamayan_dugumleri_getir("ACIL_GIRIS")
        if izoleler:
            print(f"  İzole Düğümler ({len(izoleler)}): {', '.join(izoleler)}")


# tek basina calistirinca test bas, importta basma
if __name__ == "__main__":
    peas_ozetini_yazdir()
    ornek_graf = varsayilan_graf_olustur()
    ornek_graf.kat_planini_yazdir()
    ornek_kullanim_goster()
