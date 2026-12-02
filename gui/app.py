import os
import sys
import random
import tkinter as tk
from tkinter import ttk, messagebox

# dosya doğrudan çalıştırıldığında üst dizindeki models modülünü bulabilmesi için
UST_DIZIN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if UST_DIZIN not in sys.path:
    sys.path.insert(0, UST_DIZIN)

from models import (
    Hasta,
    HastaneDurumu,
    CikarimSonucu,
    BulanikSonuc,
    KaynakKarari,
    Dugum,
    AramaSonucu,
)


VARSAYILAN_KONUMLAR = [
    "ACIL_GIRIS",
    "TRIYAJ_ALANI",
    "KORIDOR_ZEMIN",
    "POLIKLINIK_1",
    "RADYOLOJI",
    "LABORATUVAR",
]


class HastaneArayuzu:
    """akıllı hastane karar destek ve navigasyon sistemi ana arayüz sınıfı."""

    def __init__(self, pencere, koordinator=None, test_vakalari=None):
        self.pencere = pencere
        self.koordinator = koordinator
        self.test_vakalari = test_vakalari if test_vakalari is not None else self._ornek_vakalari_olustur()

        if self.koordinator is not None and getattr(self.koordinator, "durum", None) is not None:
            self.hastane_durumu = self.koordinator.durum
        else:
            self.hastane_durumu = HastaneDurumu(
                bos_ybu_yatagi=1,
                bos_ameliyathane=1,
                musait_cerrahi_ekip=2,
                planli_ameliyat_sayisi=3,
            )

        self.son_analiz_paketi = None

        self._pencere_ayarla()
        self._ust_baslik_olustur()
        self._ana_govde_olustur()

        if self.test_vakalari:
            self.vaka_secici.current(0)
            self.secili_vakayi_yukle()

    def _pencere_ayarla(self):
        self.pencere.title("ISE 315 - Akıllı Hastane ve Otonom Acil Müdahale Sistemi")
        self.pencere.geometry("1360x820")
        self.pencere.minsize(1160, 720)
        self.pencere.configure(bg="#f2f4f8")

        stil = ttk.Style()
        try:
            stil.theme_use("clam")
        except tk.TclError:
            pass

        stil.configure("TFrame", background="#f2f4f8")
        stil.configure("TLabelframe", background="#ffffff", padding=8)
        stil.configure("TLabelframe.Label", background="#ffffff", foreground="#1b365d", font=("Segoe UI", 10, "bold"))
        stil.configure("TLabel", background="#ffffff", foreground="#222222", font=("Segoe UI", 9))
        stil.configure("Baslik.TLabel", background="#1b365d", foreground="#ffffff", font=("Segoe UI", 13, "bold"))
        stil.configure("AltBaslik.TLabel", background="#1b365d", foreground="#dbe4f0", font=("Segoe UI", 9))
        stil.configure("AnaButon.TButton", font=("Segoe UI", 10, "bold"), padding=6)
        stil.configure("Treeview.Heading", font=("Segoe UI", 9, "bold"))
        stil.configure("Treeview", rowheight=24, font=("Segoe UI", 9))

    def _ust_baslik_olustur(self):
        ust_cerceve = tk.Frame(self.pencere, bg="#1b365d", padx=16, pady=10)
        ust_cerceve.pack(side=tk.TOP, fill=tk.X)

        sol_baslik = tk.Frame(ust_cerceve, bg="#1b365d")
        sol_baslik.pack(side=tk.LEFT)

        ttk.Label(
            sol_baslik,
            text="Akıllı Hastane ve Otonom Acil Müdahale Sistemi",
            style="Baslik.TLabel",
        ).pack(anchor="w")

        ttk.Label(
            sol_baslik,
            text="Bulanık Triyaj | Kural Tabanlı Ön Tanı | Minimax & Alfa-Beta Kaynak Tahsisi | Durum Uzayı Rota Arama",
            style="AltBaslik.TLabel",
        ).pack(anchor="w")

        sag_bilgi = tk.Frame(ust_cerceve, bg="#1b365d")
        sag_bilgi.pack(side=tk.RIGHT)

        self.calisma_modu_etiketi = tk.Label(
            sag_bilgi,
            text="Sistem Durumu: Hazır",
            bg="#2b4c7e",
            fg="#ffffff",
            font=("Segoe UI", 9, "bold"),
            padx=10,
            pady=5,
        )
        self.calisma_modu_etiketi.pack(side=tk.RIGHT)

    def _ana_govde_olustur(self):
        govde = ttk.Frame(self.pencere, padding=10)
        govde.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        # sol taraf: hasta ve hastane parametre girişleri
        self.sol_panel = ttk.Frame(govde, width=370)
        self.sol_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        self.sol_panel.pack_propagate(False)

        # sağ taraf: modül sonuçları, karşılaştırma tablosu ve hastane grafı
        self.sag_panel = ttk.Frame(govde)
        self.sag_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self._sol_form_olustur()

    def _sol_form_olustur(self):
        # 1. hazır senaryo seçimi
        senaryo_kutu = ttk.LabelFrame(self.sol_panel, text="1. Hazır Senaryo / Hızlı Test")
        senaryo_kutu.pack(fill=tk.X, pady=(0, 8))

        vaka_isimleri = [f"{v.hasta_id} - {v.ad_soyad}" for v in self.test_vakalari]
        self.vaka_secici = ttk.Combobox(senaryo_kutu, values=vaka_isimleri, state="readonly")
        self.vaka_secici.pack(fill=tk.X, pady=(0, 6))
        self.vaka_secici.bind("<<ComboboxSelected>>", lambda _e: self.secili_vakayi_yukle())

        senaryo_butonlar = tk.Frame(senaryo_kutu, bg="#ffffff")
        senaryo_butonlar.pack(fill=tk.X)

        ttk.Button(
            senaryo_butonlar,
            text="Seçili Vakayı Yükle",
            command=self.secili_vakayi_yukle,
        ).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 4))

        ttk.Button(
            senaryo_butonlar,
            text="Rastgele Acil Vaka",
            command=self.rastgele_vaka_doldur,
        ).pack(side=tk.LEFT, fill=tk.X, expand=True)

        # 2. hasta bilgileri ve vital bulgular formu
        hasta_kutu = ttk.LabelFrame(self.sol_panel, text="2. Hasta Bilgileri ve Klinik Bulgular")
        hasta_kutu.pack(fill=tk.X, pady=(0, 8))

        self.girdi_degiskenleri = {}
        alanlar = [
            ("hasta_id", "Hasta Kodu:", "H-001"),
            ("ad_soyad", "Ad Soyad:", "Ali Veli"),
            ("yas", "Yaş:", "64"),
            ("ates", "Vücut Sıcaklığı (°C):", "39.1"),
            ("nabiz", "Nabız (atım/dk):", "132"),
            ("buyuk_tansiyon", "Büyük Tansiyon (mmHg):", "165"),
            ("kucuk_tansiyon", "Küçük Tansiyon (mmHg):", "100"),
            ("agri_seviyesi", "Ağrı Seviyesi (0-10):", "9"),
            ("troponin", "Troponin (ng/mL):", "0.8"),
            ("wbc", "WBC / Lökosit:", "11400"),
            ("ckmb", "CK-MB:", "12"),
        ]

        form_izgara = tk.Frame(hasta_kutu, bg="#ffffff")
        form_izgara.pack(fill=tk.X)
        form_izgara.columnconfigure(1, weight=1)

        for satir_no, (anahtar, etiket, varsayilan) in enumerate(alanlar):
            ttk.Label(form_izgara, text=etiket).grid(row=satir_no, column=0, sticky="w", pady=2, padx=(0, 6))
            degisken = tk.StringVar(value=varsayilan)
            self.girdi_degiskenleri[anahtar] = degisken
            ttk.Entry(form_izgara, textvariable=degisken, width=18).grid(row=satir_no, column=1, sticky="ew", pady=2)

        # göğüs ağrısı onay kutusu
        self.gogus_agrisi_var = tk.BooleanVar(value=True)
        ttk.Label(form_izgara, text="Göğüs Ağrısı Var mı?:").grid(
            row=len(alanlar), column=0, sticky="w", pady=3, padx=(0, 6)
        )
        tk.Checkbutton(
            form_izgara,
            text="Evet (Kardiyak Bulgular)",
            variable=self.gogus_agrisi_var,
            bg="#ffffff",
            activebackground="#ffffff",
            font=("Segoe UI", 9),
        ).grid(row=len(alanlar), column=1, sticky="w", pady=2)

        # başlangıç konumu seçimi
        ttk.Label(form_izgara, text="Başlangıç Konumu:").grid(
            row=len(alanlar) + 1, column=0, sticky="w", pady=3, padx=(0, 6)
        )
        self.konum_var = tk.StringVar(value="ACIL_GIRIS")
        self.konum_secici = ttk.Combobox(
            form_izgara,
            textvariable=self.konum_var,
            values=self._mevcut_konum_listesi(),
        )
        self.konum_secici.grid(row=len(alanlar) + 1, column=1, sticky="ew", pady=2)

        # 3. hastane kaynak durumu (modül 3 girdisi)
        kaynak_kutu = ttk.LabelFrame(self.sol_panel, text="3. Hastane Kaynak Kısıtları (Minimax)")
        kaynak_kutu.pack(fill=tk.X, pady=(0, 8))

        kaynak_izgara = tk.Frame(kaynak_kutu, bg="#ffffff")
        kaynak_izgara.pack(fill=tk.X)
        kaynak_izgara.columnconfigure(1, weight=1)

        self.kaynak_degiskenleri = {}
        kaynak_alanlari = [
            ("bos_ybu_yatagi", "Boş YBÜ Yatağı:", self.hastane_durumu.bos_ybu_yatagi),
            ("bos_ameliyathane", "Boş Ameliyathane:", self.hastane_durumu.bos_ameliyathane),
            ("musait_cerrahi_ekip", "Müsait Cerrahi Ekip:", self.hastane_durumu.musait_cerrahi_ekip),
            ("planli_ameliyat_sayisi", "Planlı Ameliyat Sayısı:", self.hastane_durumu.planli_ameliyat_sayisi),
        ]

        for sira, (anahtar, etiket, deger) in enumerate(kaynak_alanlari):
            ttk.Label(kaynak_izgara, text=etiket).grid(row=sira, column=0, sticky="w", pady=2, padx=(0, 6))
            degisken = tk.StringVar(value=str(deger))
            self.kaynak_degiskenleri[anahtar] = degisken
            tk.Spinbox(kaynak_izgara, from_=0, to=20, textvariable=degisken, width=10).grid(
                row=sira, column=1, sticky="ew", pady=2
            )

        # 4. işlem butonları
        islem_kutu = tk.Frame(self.sol_panel, bg="#f2f4f8")
        islem_kutu.pack(fill=tk.X, pady=(2, 0))

        ttk.Button(
            islem_kutu,
            text="Vakayı Analiz Et ve Rota Hesapla",
            style="AnaButon.TButton",
            command=self.analizi_calistir,
        ).pack(fill=tk.X, pady=(0, 5))

        alt_butonlar = tk.Frame(islem_kutu, bg="#f2f4f8")
        alt_butonlar.pack(fill=tk.X)

        ttk.Button(
            alt_butonlar,
            text="Formu Temizle",
            command=self.formu_temizle,
        ).pack(side=tk.LEFT, fill=tk.X, expand=True)

    def _mevcut_konum_listesi(self):
        if self.koordinator is not None and getattr(self.koordinator, "graf", None) is not None:
            graf = self.koordinator.graf
            dugumler = getattr(graf, "dugumler", None)
            if isinstance(dugumler, dict) and dugumler:
                return list(dugumler.keys())
            if isinstance(dugumler, list) and dugumler:
                return [ getattr(d, "dugum_id", str(d)) for d in dugumler ]
        return list(VARSAYILAN_KONUMLAR)

    def _konum_adini_eslestir(self, girilen_konum):
        """büyük-küçük harf farkı varsa graftaki gerçek düğüm id'siyle eşleştirir."""
        temiz = girilen_konum.strip()
        mevcutlar = self._mevcut_konum_listesi()
        for dugum_id in mevcutlar:
            if dugum_id.lower() == temiz.lower():
                return dugum_id
        return temiz if temiz else "ACIL_GIRIS"

    def _sayisal_veya_metin(self, metin):
        deger = metin.strip()
        if deger == "":
            return None
        try:
            if "." in deger:
                return float(deger)
            return int(deger)
        except ValueError:
            return deger

    def _formdan_hasta_olustur(self):
        try:
            hasta_id = self.girdi_degiskenleri["hasta_id"].get().strip() or "H-YENI"
            ad_soyad = self.girdi_degiskenleri["ad_soyad"].get().strip() or "İsimsiz Hasta"
            yas = int(float(self.girdi_degiskenleri["yas"].get().strip()))
            ates = float(self.girdi_degiskenleri["ates"].get().strip().replace(",", "."))
            nabiz = int(float(self.girdi_degiskenleri["nabiz"].get().strip()))
            buyuk_tansiyon = int(float(self.girdi_degiskenleri["buyuk_tansiyon"].get().strip()))
            kucuk_tansiyon = int(float(self.girdi_degiskenleri["kucuk_tansiyon"].get().strip()))
            agri_seviyesi = float(self.girdi_degiskenleri["agri_seviyesi"].get().strip().replace(",", "."))
        except ValueError:
            messagebox.showerror(
                "Hatalı Giriş",
                "Lütfen yaş, ateş, nabız, tansiyon ve ağrı alanlarına geçerli sayısal değerler girin.",
            )
            return None

        if not (0 <= agri_seviyesi <= 10):
            messagebox.showwarning("Uyarı", "Ağrı seviyesi 0 ile 10 arasında olmalıdır.")
            return None

        tahliller = {}
        for tahlil_adi in ("troponin", "wbc", "ckmb"):
            islenecek = self._sayisal_veya_metin(self.girdi_degiskenleri[tahlil_adi].get())
            if islenecek is not None:
                tahliller[tahlil_adi] = islenecek

        konum = self._konum_adini_eslestir(self.konum_var.get())

        return Hasta(
            hasta_id=hasta_id,
            ad_soyad=ad_soyad,
            yas=yas,
            ates=ates,
            nabiz=nabiz,
            buyuk_tansiyon=buyuk_tansiyon,
            kucuk_tansiyon=kucuk_tansiyon,
            agri_seviyesi=agri_seviyesi,
            gogus_agrisi=bool(self.gogus_agrisi_var.get()),
            tahlil_sonuclari=tahliller,
            bulundugu_konum=konum,
        )

    def _hastane_durumunu_guncelle(self):
        try:
            ybu = max(0, int(self.kaynak_degiskenleri["bos_ybu_yatagi"].get()))
            ameliyathane = max(0, int(self.kaynak_degiskenleri["bos_ameliyathane"].get()))
            ekip = max(0, int(self.kaynak_degiskenleri["musait_cerrahi_ekip"].get()))
            planli = max(0, int(self.kaynak_degiskenleri["planli_ameliyat_sayisi"].get()))
        except ValueError:
            messagebox.showerror("Hatalı Giriş", "Hastane kaynak sayıları tam sayı olmalıdır.")
            return False

        self.hastane_durumu.bos_ybu_yatagi = ybu
        self.hastane_durumu.bos_ameliyathane = ameliyathane
        self.hastane_durumu.musait_cerrahi_ekip = ekip
        self.hastane_durumu.planli_ameliyat_sayisi = planli

        if self.koordinator is not None:
            self.koordinator.durum = self.hastane_durumu
        return True

    def secili_vakayi_yukle(self):
        indeks = self.vaka_secici.current()
        if indeks < 0 or indeks >= len(self.test_vakalari):
            return
        vaka = self.test_vakalari[indeks]
        self._hasta_nesnesini_forma_yaz(vaka)

    def _hasta_nesnesini_forma_yaz(self, vaka):
        self.girdi_degiskenleri["hasta_id"].set(str(vaka.hasta_id))
        self.girdi_degiskenleri["ad_soyad"].set(str(vaka.ad_soyad))
        self.girdi_degiskenleri["yas"].set(str(vaka.yas))
        self.girdi_degiskenleri["ates"].set(str(vaka.ates))
        self.girdi_degiskenleri["nabiz"].set(str(vaka.nabiz))
        self.girdi_degiskenleri["buyuk_tansiyon"].set(str(vaka.buyuk_tansiyon))
        self.girdi_degiskenleri["kucuk_tansiyon"].set(str(vaka.kucuk_tansiyon))
        self.girdi_degiskenleri["agri_seviyesi"].set(str(vaka.agri_seviyesi))

        tahlil = vaka.tahlil_sonuclari if isinstance(vaka.tahlil_sonuclari, dict) else {}
        self.girdi_degiskenleri["troponin"].set(str(tahlil.get("troponin", "")))
        self.girdi_degiskenleri["wbc"].set(str(tahlil.get("wbc", "")))
        self.girdi_degiskenleri["ckmb"].set(str(tahlil.get("ckmb", "")))

        self.gogus_agrisi_var.set(bool(vaka.gogus_agrisi))
        self.konum_var.set(self._konum_adini_eslestir(str(vaka.bulundugu_konum)))

    def rastgele_vaka_doldur(self):
        isimler = ["Zeynep Yılmaz", "Mustafa Aydın", "Elif Çelik", "Burak Öztürk", "Selin Arslan"]
        gogus = random.choice([True, False])
        rastgele_hasta = Hasta(
            hasta_id=f"H-{random.randint(100, 999)}",
            ad_soyad=random.choice(isimler),
            yas=random.randint(19, 82),
            ates=round(random.uniform(36.3, 40.1), 1),
            nabiz=random.randint(62, 148),
            buyuk_tansiyon=random.randint(100, 185),
            kucuk_tansiyon=random.randint(65, 115),
            agri_seviyesi=random.randint(1, 10),
            gogus_agrisi=gogus,
            tahlil_sonuclari={
                "troponin": round(random.uniform(0.02, 1.2), 2) if gogus else 0.03,
                "wbc": random.randint(5500, 16500),
                "ckmb": random.randint(4, 28),
            },
            bulundugu_konum=random.choice(self._mevcut_konum_listesi()),
        )
        self._hasta_nesnesini_forma_yaz(rastgele_hasta)

    def formu_temizle(self):
        for anahtar, degisken in self.girdi_degiskenleri.items():
            degisken.set("")
        self.girdi_degiskenleri["hasta_id"].set("H-YENI")
        self.gogus_agrisi_var.set(False)
        self.konum_var.set("ACIL_GIRIS")

    def analizi_calistir(self):
        if not self._hastane_durumunu_guncelle():
            return
        hasta = self._formdan_hasta_olustur()
        if hasta is None:
            return
        self.calisma_modu_etiketi.config(text=f"Son İncelenen: {hasta.hasta_id} - {hasta.ad_soyad}")

    def _ornek_vakalari_olustur(self):
        return [
            Hasta(
                hasta_id="H-001",
                ad_soyad="Ali Veli",
                yas=64,
                ates=39.1,
                nabiz=132,
                buyuk_tansiyon=165,
                kucuk_tansiyon=100,
                agri_seviyesi=9,
                gogus_agrisi=True,
                tahlil_sonuclari={"troponin": 0.8, "ckmb": 12},
                bulundugu_konum="ACIL_GIRIS",
            ),
            Hasta(
                hasta_id="H-002",
                ad_soyad="Ayşe Demir",
                yas=42,
                ates=38.0,
                nabiz=104,
                buyuk_tansiyon=135,
                kucuk_tansiyon=85,
                agri_seviyesi=5,
                gogus_agrisi=False,
                tahlil_sonuclari={"troponin": 0.04, "wbc": 11400},
                bulundugu_konum="ACIL_GIRIS",
            ),
            Hasta(
                hasta_id="H-003",
                ad_soyad="Mehmet Kaya",
                yas=24,
                ates=36.8,
                nabiz=76,
                buyuk_tansiyon=115,
                kucuk_tansiyon=75,
                agri_seviyesi=2,
                gogus_agrisi=False,
                tahlil_sonuclari={"troponin": 0.02, "wbc": 7200},
                bulundugu_konum="ACIL_GIRIS",
            ),
        ]


def arayuzu_baslat(koordinator=None, test_vakalari=None):
    pencere = tk.Tk()
    HastaneArayuzu(pencere, koordinator=koordinator, test_vakalari=test_vakalari)
    pencere.mainloop()


if __name__ == "__main__":
    arayuzu_baslat()
