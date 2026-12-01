from models import Hasta, HastaneDurumu
from modules.modul1_ajan import HastaneGrafi
from modules.modul2_bilgisiz import bfs_ara, dfs_ara, ucs_ara
from modules.modul2_bilgili import greedy_ara, a_star_ara
from modules.modul3_alfabeta import kaynak_tahsis_et
from modules.modul4_cikarim import cikarim_yap
from modules.modul5_fuzzy import bulanik_triyaj_hesapla

class SistemOrtak:
    """tüm yapay zeka modülleri için ortak bir nokta"""
    def __init__(self,hastane_grafi: HastaneGrafi, hastane_durumu: HastaneDurumu):
        self.graf = hastane_grafi
        self.durum = hastane_durumu
        
    def vaka_analiz_et(self,hasta : Hasta):
        # 1. adım | modül 4 üyeleri (agah ve said) - kural tabanlı ön tanı ve hedef birim
        cikarim_sonucu = cikarim_yap(hasta)
        
        # 2. adım | modül 5 üyeleri (yusuf) - bulanık mantık 0-100 aciliyet sayısı
        bulanik_sonuc = bulanik_triyaj_hesapla(hasta)
        
        # 3. adım | modül 3 üyeleri (eren ve yavuz) - minimax/alfabeta ile kaynak kararı
        kaynak_karari = kaynak_tahsis_et(
            hastane_durumu = self.durum,
            aciliyet_puani = bulanik_sonuc.aciliyet_puani,
            hedef_birim = cikarim_sonucu.hedef_birim
        )
        
        # 4. adım | modül 2 üyeleri (metehan, hüseyin, ahmed) - 5 arama alg. ile rota hesabı
        baslangic = hasta.bulundugu_konum
        hedef = kaynak_karari.atanan_birim
        
        arama_sonuclari = [
            bfs_ara(self.graf, baslangic, hedef),
            dfs_ara(self.graf, baslangic, hedef),
            ucs_ara(self.graf, baslangic, hedef),
            greedy_ara(self.graf, baslangic, hedef),
            a_star_ara(self.graf, baslangic, hedef)
        ] 
        
        #son modül üyeleri (zehra) gui için birleşik sonuç paketi
        return{
            "hasta": hasta,
            "cikarim": cikarim_sonucu,
            "bulanik": bulanik_sonuc,
            "kaynak":kaynak_karari,
            "arama_sonuclari":arama_sonuclari          
        }
        