from models import Hasta, HastaneDurumu
from modules.modul1_ajan import varsayilan_graf_olustur
from ortak import SistemOrtak

def ornek_hastane_durumu_getir():
    """kısıtlı kaynak rekabetini test etmek için başlangıç"""
    return HastaneDurumu(
        bos_ybu_yatagi=1,
        bos_ameliyathane=1,
        musait_cerrahi_ekip=2,
        planli_ameliyat_sayisi=3
    )
    
def test_vakalarini_getir():
    "kritik,orta,düşük riskli"
    vaka_1_kritik = Hasta(
        hasta_id = "H-001",
        ad_soyad = "Ali Veli",
        yas = 64,
        ates = 39.1,
        nabiz=132,
        buyuk_tansiyon=165,
        kucuk_tansiyon=100,
        agri_seviyesi=9,
        gogus_agrisi=True,
        tahlil_sonuclari={"troponin":0.8,"ckmb":12},
        bulundugu_konum="acil_giris"
    )
    
    vaka_2_orta = Hasta(
        hasta_id="H-002",
        ad_soyad="Ayşe Demir",
        yas=42,
        ates=38.0,
        nabiz=104,
        buyuk_tansiyon=135,
        kucuk_tansiyon=85,
        agri_seviyesi=5,
        gogus_agrisi=False,
        tahlil_sonuclari={"troponin": "normal", "wbc": 11400},
        bulundugu_konum="ACIL_GIRIS"
    )
    
    vaka_3_dusuk = Hasta(
        hasta_id="H-003",
        ad_soyad="Mehmet Kaya",
        yas=24,
        ates=36.8,
        nabiz=76,
        buyuk_tansiyon=115,
        kucuk_tansiyon=75,
        agri_seviyesi=2,
        gogus_agrisi=False,
        tahlil_sonuclari={"troponin": "normal", "wbc": 7200},
        bulundugu_konum="ACIL_GIRIS"
    )
    
    return [vaka_1_kritik, vaka_2_orta, vaka_3_dusuk]

if __name__ == "__main__":
    graf = varsayilan_graf_olustur()
    hastane = ornek_hastane_durumu_getir()
    koordinator = SistemOrtak(graf, hastane)
    
    for vaka in test_vakalarini_getir():
        sonuc = koordinator.vaka_analiz_et(vaka)
        print(f"[{vaka.hasta_id} - {vaka.ad_soyad}] -> "
              f"Puan: {sonuc['bulanik'].aciliyet_puani}, "
              f"Birim: {sonuc['kaynak'].atanan_birim}, "
              f"Budama: %{sonuc['kaynak'].budama_orani}")