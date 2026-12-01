class Hasta:
    """sisteme giren acil hastaların bilgilerini tutar."""
    def __init__(self,hasta_id, ad_soyad,yas,ates,nabiz,
    buyuk_tansiyon,kucuk_tansiyon,agri_seviyesi,
    gogus_agrisi,tahlil_sonuclari,bulundugu_konum):
        self.hasta_id = hasta_id
        self.ad_soyad = ad_soyad
        self.yas = yas
        self.ates = ates          #37 derece
        self.nabiz = nabiz        #120 atım/dk
        self.buyuk_tansiyon = buyuk_tansiyon     #150mmHg
        self.kucuk_tansiyon = kucuk_tansiyon     #95mmHg
        self.agri_seviyesi = agri_seviyesi       #0-10 arası
        self.gogus_agrisi = gogus_agrisi         #true-false
        self.tahlil_sonuclari = tahlil_sonuclari #sözlük yapısı kullanılacak
        self.bulundugu_konum = bulundugu_konum   #başlangıç düğümünün id'si (acil_giris gibi)
    
class HastaneDurumu:
    """hastanedeki acil hastaların durumunu tutar."""
    def __init__(self,bos_ybu_yatagi, bos_ameliyathane, musait_cerrahi_ekip, planli_ameliyat_sayisi):
        self.bos_ybu_yatagi = bos_ybu_yatagi
        self.bos_ameliyathane = bos_ameliyathane
        self.musait_cerrahi_ekip = musait_cerrahi_ekip
        self.planli_ameliyat_sayisi = planli_ameliyat_sayisi
    
    def kopyala(self):
        """minimax'ta dallanma yaparken mevcut durumu bozmamak için kopya üretimi."""
        return HastaneDurumu(
            self.bos_ybu_yatagi,
            self.bos_ameliyathane,
            self.musait_cerrahi_ekip,
            self.planli_ameliyat_sayisi
        )
        
class CikarimSonucu:
    """kural tabanlı sistemin çıktısı"""
    def __init__ (self,on_tanilar,hedef_birim,aciklama_izleri):
        self.on_tanilar = on_tanilar  #tanılar için liste kullanılabilir
        self.hedef_birim = hedef_birim #hedef düğüm id'si (kardiyoloji_ybu)
        self.aciklama_izleri = aciklama_izleri #adım adım geçilen kurallar listesi
        
class BulanikSonuc:
    """bulanık mantık sistemi çıktısı"""
    def __init__ (self,aciliyet_puani,risk_seviyesi,uyelik_degerleri):
        self.aciliyet_puani = aciliyet_puani #0-100 arası
        self.risk_seviyesi = risk_seviyesi #düşük,orta,yüksek,kritik
        self.uyelik_degerleri = uyelik_degerleri #grafik için üyelik dereceleri sözlüğü
        
class KaynakKarari:
    """minimax çıktısı"""
    def __init__(self,tahsis_edildi_mi, atanan_birim,fayda_puani,
                 minimax_dugum_sayisi,alfabeta_dugum_sayisi):
        self.tahsis_edildi_mi = tahsis_edildi_mi #true-false
        self.atanan_birim = atanan_birim #hedef düğüm id'si (kardiyoloji_ybu)
        self.fayda_puani = fayda_puani #statik değerlendirme fonk.skoru
        self.minimax_dugum_sayisi = minimax_dugum_sayisi 
        self.alfabeta_dugum_sayisi = alfabeta_dugum_sayisi
        self.budama_orani = self._hesapla_budama_orani()
        
    def _hesapla_budama_orani(self):
        if self.minimax_dugum_sayisi == 0:
            return 0.0
        tasarruf = self.minimax_dugum_sayisi - self.alfabeta_dugum_sayisi
        return round((tasarruf/self.minimax_dugum_sayisi) * 100, 2)
        
class Dugum:
    """her bir hastane birimi, koridor kesişimi"""
    def __init__(self,dugum_id,ad,x,y,kat):
        self.dugum_id = dugum_id #AMELIYATHANE_1
        self.ad = ad #kat 1 ameliyathane
        self.x = x #sezgisel için x koord.
        self.y = y #y koord.
        self.kat = kat #asansör maliyeti için kat
    
class AramaSonucu:
    """bfs,dfs,ucs v.b karşılaştırma çıktısı"""
    def __init__(self,algoritma_adi,rota,toplam_maliyet,
                 genisletilen_dugum_sayisi,islem_suresi_ms):
        self.algoritma_adi = algoritma_adi #bfs,dfs
        self.rota = rota #düğüm id listesi
        self.toplam_maliyet = toplam_maliyet #g(n) toplam yol maliyeti
        self.genisletilen_dugum_sayisi = genisletilen_dugum_sayisi
        self.islem_suresi_ms = islem_suresi_ms
        