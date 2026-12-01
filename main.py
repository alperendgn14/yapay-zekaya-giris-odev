from modules.modul1_ajan import varsayilan_graf_olustur
from ortak import SistemOrtak 
from test_senaryolari import ornek_hastane_durumu_getir, test_vakalarini_getir
from gui.app import arayuzu_baslat


def main():
    graf = varsayilan_graf_olustur()
    hastane_durumu = ornek_hastane_durumu_getir()
    test_vakalari = test_vakalarini_getir()

    koordinator = SistemOrtak(graf, hastane_durumu) 
    arayuzu_baslat(koordinator, test_vakalari)


if __name__ == "__main__":
    main()