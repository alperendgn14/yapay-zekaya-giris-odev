import os
import sys
import math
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


# diğer modüller tamamlanana kadar harita ve rota simülasyonunda kullanılacak gerçekçi yerleşke topolojisi
ORNEK_YERLESKE_DUGUMLERI = {
    "ACIL_GIRIS": Dugum("ACIL_GIRIS", "Acil Ambulans Girişi", 70, 210, 0),
    "TRIYAJ_KIRMIZI": Dugum("TRIYAJ_KIRMIZI", "Triyaj ve Resüsitasyon", 205, 130, 0),
    "POLIKLINIK_1": Dugum("POLIKLINIK_1", "Acil Muayene Polikliniği", 205, 275, 0),
    "MERKEZ_KORIDOR": Dugum("MERKEZ_KORIDOR", "Zemin Ana Koridor", 355, 200, 0),
    "RADYOLOJI_BT": Dugum("RADYOLOJI_BT", "Radyoloji ve Tomografi", 355, 90, 0),
    "ACIL_GOZLEM": Dugum("ACIL_GOZLEM", "Acil Müşahade Ünitesi", 355, 295, 0),
    "SEDYE_ASANSORU": Dugum("SEDYE_ASANSORU", "Acil Sedye Asansörü", 520, 195, 0),
    "UST_KORIDOR": Dugum("UST_KORIDOR", "1. Kat Yoğun Bakım Koridoru", 680, 195, 1),
    "KARDIYOLOJI_YBU": Dugum("KARDIYOLOJI_YBU", "Koroner Yoğun Bakım", 855, 95, 1),
    "AMELIYATHANE_1": Dugum("AMELIYATHANE_1", "Acil Travma Ameliyathanesi", 855, 195, 1),
    "DAHILIYE_SERVIS": Dugum("DAHILIYE_SERVIS", "Enfeksiyon ve İç Hastalıkları", 855, 295, 1),
}

ORNEK_YERLESKE_KENARLARI = [
    ("ACIL_GIRIS", "TRIYAJ_KIRMIZI", 4),
    ("ACIL_GIRIS", "POLIKLINIK_1", 5),
    ("TRIYAJ_KIRMIZI", "MERKEZ_KORIDOR", 5),
    ("TRIYAJ_KIRMIZI", "RADYOLOJI_BT", 6),
    ("POLIKLINIK_1", "MERKEZ_KORIDOR", 4),
    ("POLIKLINIK_1", "ACIL_GOZLEM", 5),
    ("RADYOLOJI_BT", "MERKEZ_KORIDOR", 4),
    ("RADYOLOJI_BT", "SEDYE_ASANSORU", 7),
    ("MERKEZ_KORIDOR", "ACIL_GOZLEM", 4),
    ("MERKEZ_KORIDOR", "SEDYE_ASANSORU", 5),
    ("SEDYE_ASANSORU", "UST_KORIDOR", 8),
    ("UST_KORIDOR", "KARDIYOLOJI_YBU", 5),
    ("UST_KORIDOR", "AMELIYATHANE_1", 4),
    ("UST_KORIDOR", "DAHILIYE_SERVIS", 6),
]


class HastaneArayuzu:
    """akıllı hastane acil triyaj, kaynak tahsisi ve navigasyon konsolu."""

    RENK_ARKAPLAN = "#f1f5f9"
    RENK_SOL_PANEL = "#0f172a"
    RENK_SOL_KUTU = "#1e293b"
    RENK_SOL_KENAR = "#334155"
    RENK_KART = "#ffffff"
    RENK_KART_KENAR = "#cbd5e1"
    RENK_METIN_KOYU = "#0f172a"
    RENK_METIN_GRI = "#475569"
    RENK_MAVI = "#2563eb"
    RENK_MAVI_KOYU = "#1d4ed8"
    RENK_TEAL = "#0d9488"
    RENK_MOR = "#4f46e5"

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
        self.secili_rota = []
        self.secili_algoritma_adi = ""

        self._pencere_ayarla()
        self._ust_bar_olustur()
        self._ana_duzeni_olustur()

        if self.test_vakalari:
            self.vaka_secici.current(0)
            self.secili_vakayi_yukle()
            self.analizi_calistir()

    def _pencere_ayarla(self):
        self.pencere.title("ISE 315 | Akıllı Hastane Acil Triyaj ve Otonom Sevk Konsolu")
        self.pencere.geometry("1360x730")
        self.pencere.minsize(1180, 660)
        self.pencere.configure(bg=self.RENK_ARKAPLAN)

        # ekran açıldığında pencereyi tam ekran / maksimize başlat
        try:
            self.pencere.state("zoomed")
        except tk.TclError:
            pass

        stil = ttk.Style()
        try:
            stil.theme_use("clam")
        except tk.TclError:
            pass

        # klasik gri tablo görünümünü düz modern tablo başlığına çevir
        stil.configure(
            "Modern.Treeview",
            background="#ffffff",
            fieldbackground="#ffffff",
            foreground=self.RENK_METIN_KOYU,
            rowheight=24,
            borderwidth=0,
            font=("Segoe UI", 9),
        )
        stil.configure(
            "Modern.Treeview.Heading",
            background="#1e293b",
            foreground="#f8fafc",
            relief="flat",
            borderwidth=0,
            padding=(8, 5),
            font=("Segoe UI", 9, "bold"),
        )
        stil.map(
            "Modern.Treeview.Heading",
            background=[("active", "#334155")],
        )
        stil.map(
            "Modern.Treeview",
            background=[("selected", "#dbeafe")],
            foreground=[("selected", "#1e3a8a")],
        )

        stil.configure(
            "Koyu.TCombobox",
            fieldbackground="#ffffff",
            background="#e2e8f0",
            foreground="#0f172a",
            arrowsize=13,
        )

    def _ust_bar_olustur(self):
        ust_bar = tk.Frame(self.pencere, bg="#0b1324", height=46, padx=16)
        ust_bar.pack(side=tk.TOP, fill=tk.X)
        ust_bar.pack_propagate(False)

        sol = tk.Frame(ust_bar, bg="#0b1324")
        sol.pack(side=tk.LEFT, fill=tk.Y)

        tk.Label(
            sol,
            text="AKILLI HASTANE OTONOM ACİL TRİYAJ VE SEVK KONSOLU",
            bg="#0b1324",
            fg="#f8fafc",
            font=("Segoe UI", 11, "bold"),
        ).pack(side=tk.LEFT, pady=10)

        tk.Label(
            sol,
            text="  |  Mamdani Bulanık Triyaj  •  Modus Ponens Uzman Sistem  •  Alfa-Beta Kaynak Atama  •  Durum Uzayı Navigasyonu",
            bg="#0b1324",
            fg="#94a3b8",
            font=("Segoe UI", 8),
        ).pack(side=tk.LEFT, pady=10)

        self.calisma_modu_etiketi = tk.Label(
            ust_bar,
            text="Çalışma Modu: Hazırlanıyor",
            bg="#1e293b",
            fg="#38bdf8",
            font=("Segoe UI", 8, "bold"),
            padx=10,
            pady=4,
        )
        self.calisma_modu_etiketi.pack(side=tk.RIGHT, pady=8)

    def _ana_duzeni_olustur(self):
        govde = tk.Frame(self.pencere, bg=self.RENK_ARKAPLAN)
        govde.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        # sol koyu komuta paneli
        self.sol_panel = tk.Frame(govde, bg=self.RENK_SOL_PANEL, width=365, padx=12, pady=10)
        self.sol_panel.pack(side=tk.LEFT, fill=tk.Y)
        self.sol_panel.pack_propagate(False)

        # sağ çalışma alanı
        self.sag_panel = tk.Frame(govde, bg=self.RENK_ARKAPLAN, padx=12, pady=10)
        self.sag_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self._sol_komuta_panelini_olustur()
        self._sag_calisma_alanini_olustur()

    def _koyu_bolum_olustur(self, ebeveyn, baslik):
        dis = tk.Frame(
            ebeveyn,
            bg=self.RENK_SOL_KUTU,
            highlightthickness=1,
            highlightbackground=self.RENK_SOL_KENAR,
            padx=10,
            pady=7,
        )
        dis.pack(fill=tk.X, pady=(0, 8))

        tk.Label(
            dis,
            text=baslik,
            bg=self.RENK_SOL_KUTU,
            fg="#38bdf8",
            font=("Segoe UI", 8, "bold"),
        ).pack(anchor="w", pady=(0, 5))
        return dis

    def _koyu_girdi_kutusu(self, ebeveyn, satir, sutun, etiket, anahtar, varsayilan):
        hucre = tk.Frame(ebeveyn, bg=self.RENK_SOL_KUTU)
        hucre.grid(row=satir, column=sutun, sticky="ew", padx=(0 if sutun == 0 else 5, 0), pady=2)

        tk.Label(
            hucre,
            text=etiket,
            bg=self.RENK_SOL_KUTU,
            fg="#cbd5e1",
            font=("Segoe UI", 8),
        ).pack(anchor="w")

        degisken = tk.StringVar(value=str(varsayilan))
        self.girdi_degiskenleri[anahtar] = degisken

        girdi = tk.Entry(
            hucre,
            textvariable=degisken,
            bg="#0f172a",
            fg="#f8fafc",
            insertbackground="#38bdf8",
            relief=tk.FLAT,
            highlightthickness=1,
            highlightbackground="#475569",
            highlightcolor="#38bdf8",
            font=("Segoe UI", 9),
        )
        girdi.pack(fill=tk.X, ipady=2)

    def _duz_buton_olustur(self, ebeveyn, metin, arka_renk, aktif_renk, komut, kalin=False, ic_bosluk=6):
        yazi_tipi = ("Segoe UI", 9, "bold") if kalin else ("Segoe UI", 8, "bold")
        buton = tk.Button(
            ebeveyn,
            text=metin,
            command=komut,
            bg=arka_renk,
            fg="#ffffff",
            activebackground=aktif_renk,
            activeforeground="#ffffff",
            relief=tk.FLAT,
            bd=0,
            cursor="hand2",
            font=yazi_tipi,
            pady=ic_bosluk,
        )
        buton.bind("<Enter>", lambda _e: buton.config(bg=aktif_renk))
        buton.bind("<Leave>", lambda _e: buton.config(bg=arka_renk))
        return buton

    def _sol_komuta_panelini_olustur(self):
        # 1. klinik senaryo seçici
        senaryo_kutu = self._koyu_bolum_olustur(self.sol_panel, "KLİNİK VAKA PROFİLİ SEÇİMİ")

        vaka_etiketleri = [self._vaka_ozet_etiketi(v) for v in self.test_vakalari]
        self.vaka_secici = ttk.Combobox(
            senaryo_kutu,
            values=vaka_etiketleri,
            state="readonly",
            style="Koyu.TCombobox",
            font=("Segoe UI", 9),
        )
        self.vaka_secici.pack(fill=tk.X)
        self.vaka_secici.bind("<<ComboboxSelected>>", lambda _e: self._senaryo_secildi())

        # 2. hasta vital ve biyokimya parametreleri (2 sütunlu kompakt düzen)
        hasta_kutu = self._koyu_bolum_olustur(self.sol_panel, "HASTA VİTAL BULGULARI VE BİYOKİMYA")

        izgara = tk.Frame(hasta_kutu, bg=self.RENK_SOL_KUTU)
        izgara.pack(fill=tk.X)
        izgara.columnconfigure(0, weight=1)
        izgara.columnconfigure(1, weight=1)

        self.girdi_degiskenleri = {}
        self._koyu_girdi_kutusu(izgara, 0, 0, "Dosya / Hasta Kodu", "hasta_id", "H-001")
        self._koyu_girdi_kutusu(izgara, 0, 1, "Hasta Adı Soyadı", "ad_soyad", "Kemalettin Soylu")
        self._koyu_girdi_kutusu(izgara, 1, 0, "Yaş", "yas", "64")
        self._koyu_girdi_kutusu(izgara, 1, 1, "VAS Ağrı Skoru (0-10)", "agri_seviyesi", "9")
        self._koyu_girdi_kutusu(izgara, 2, 0, "Vücut Sıcaklığı (°C)", "ates", "39.1")
        self._koyu_girdi_kutusu(izgara, 2, 1, "Kalp Hızı / Nabız (/dk)", "nabiz", "132")
        self._koyu_girdi_kutusu(izgara, 3, 0, "Sistolik KB (mmHg)", "buyuk_tansiyon", "165")
        self._koyu_girdi_kutusu(izgara, 3, 1, "Diyastolik KB (mmHg)", "kucuk_tansiyon", "100")
        self._koyu_girdi_kutusu(izgara, 4, 0, "Troponin-I (ng/mL)", "troponin", "0.84")
        self._koyu_girdi_kutusu(izgara, 4, 1, "Lökosit / WBC (/uL)", "wbc", "11400")
        self._koyu_girdi_kutusu(izgara, 5, 0, "CK-MB Enzimi (U/L)", "ckmb", "24")

        # göğüs ağrısı kutusu (5. satır sağ sütun)
        angina_hucre = tk.Frame(izgara, bg=self.RENK_SOL_KUTU)
        angina_hucre.grid(row=5, column=1, sticky="ew", padx=(5, 0), pady=2)
        tk.Label(
            angina_hucre,
            text="Akut Göğüs Ağrısı",
            bg=self.RENK_SOL_KUTU,
            fg="#cbd5e1",
            font=("Segoe UI", 8),
        ).pack(anchor="w")

        self.gogus_agrisi_var = tk.BooleanVar(value=True)
        tk.Checkbutton(
            angina_hucre,
            text="Angina Mevcut",
            variable=self.gogus_agrisi_var,
            bg="#0f172a",
            fg="#f8fafc",
            selectcolor="#1e293b",
            activebackground="#0f172a",
            activeforeground="#f8fafc",
            relief=tk.FLAT,
            font=("Segoe UI", 8),
        ).pack(fill=tk.X, ipady=1)

        # başlangıç düğümü seçimi
        konum_satir = tk.Frame(hasta_kutu, bg=self.RENK_SOL_KUTU)
        konum_satir.pack(fill=tk.X, pady=(4, 0))
        tk.Label(
            konum_satir,
            text="Başvuru / Başlangıç Birimi:",
            bg=self.RENK_SOL_KUTU,
            fg="#cbd5e1",
            font=("Segoe UI", 8),
        ).pack(side=tk.LEFT)

        self.konum_var = tk.StringVar(value="ACIL_GIRIS")
        self.konum_secici = ttk.Combobox(
            konum_satir,
            textvariable=self.konum_var,
            values=self._mevcut_konum_listesi(),
            style="Koyu.TCombobox",
            width=19,
            font=("Segoe UI", 8),
        )
        self.konum_secici.pack(side=tk.RIGHT)

        # 3. anlık hastane kaynak kapasitesi (2x2 kompakt ızgara)
        kaynak_kutu = self._koyu_bolum_olustur(self.sol_panel, "ANLIK HASTANE KAYNAK KAPASİTESİ")

        k_izgara = tk.Frame(kaynak_kutu, bg=self.RENK_SOL_KUTU)
        k_izgara.pack(fill=tk.X)
        k_izgara.columnconfigure(0, weight=1)
        k_izgara.columnconfigure(1, weight=1)

        self.kaynak_degiskenleri = {}
        kaynak_alanlari = [
            (0, 0, "Boş Yoğun Bakım Yatağı", "bos_ybu_yatagi", self.hastane_durumu.bos_ybu_yatagi),
            (0, 1, "Boş Acil Ameliyathane", "bos_ameliyathane", self.hastane_durumu.bos_ameliyathane),
            (1, 0, "Nöbetçi Cerrahi Ekip", "musait_cerrahi_ekip", self.hastane_durumu.musait_cerrahi_ekip),
            (1, 1, "Bekleyen Elektif Ameliyat", "planli_ameliyat_sayisi", self.hastane_durumu.planli_ameliyat_sayisi),
        ]

        for satir, sutun, etiket, anahtar, deger in kaynak_alanlari:
            hucre = tk.Frame(k_izgara, bg=self.RENK_SOL_KUTU)
            hucre.grid(row=satir, column=sutun, sticky="ew", padx=(0 if sutun == 0 else 5, 0), pady=2)
            tk.Label(hucre, text=etiket, bg=self.RENK_SOL_KUTU, fg="#cbd5e1", font=("Segoe UI", 8)).pack(anchor="w")

            degisken = tk.StringVar(value=str(deger))
            self.kaynak_degiskenleri[anahtar] = degisken
            tk.Spinbox(
                hucre,
                from_=0,
                to=20,
                textvariable=degisken,
                bg="#0f172a",
                fg="#f8fafc",
                buttonbackground="#334155",
                relief=tk.FLAT,
                highlightthickness=1,
                highlightbackground="#475569",
                font=("Segoe UI", 9),
            ).pack(fill=tk.X)

        # 4. aksiyon butonları (her çözünürlükte tam görünür)
        buton_alani = tk.Frame(self.sol_panel, bg=self.RENK_SOL_PANEL)
        buton_alani.pack(fill=tk.X, pady=(2, 0))

        self._duz_buton_olustur(
            buton_alani,
            "KLİNİK ANALİZ VE OPTİMAL ROTA HESAPLA",
            self.RENK_MAVI,
            self.RENK_MAVI_KOYU,
            self.analizi_calistir,
            kalin=True,
            ic_bosluk=7,
        ).pack(fill=tk.X, pady=(0, 6))

        alt_satir = tk.Frame(buton_alani, bg=self.RENK_SOL_PANEL)
        alt_satir.pack(fill=tk.X)

        self._duz_buton_olustur(
            alt_satir,
            "Rastgele Acil Vaka",
            "#334155",
            "#475569",
            self.rastgele_vaka_doldur,
            ic_bosluk=5,
        ).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 4))

        self._duz_buton_olustur(
            alt_satir,
            "Tüm Senaryoları Kıyasla",
            self.RENK_TEAL,
            "#0f766e",
            self.toplu_karsilastirma_ac,
            ic_bosluk=5,
        ).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 4))

        self._duz_buton_olustur(
            alt_satir,
            "Temizle",
            "#475569",
            "#64748b",
            self.formu_temizle,
            ic_bosluk=5,
        ).pack(side=tk.LEFT)

    def _modern_kart_olustur(self, ebeveyn, ust_baslik, teknik_alt_baslik, serit_rengi):
        dis = tk.Frame(
            ebeveyn,
            bg=self.RENK_KART,
            highlightthickness=1,
            highlightbackground=self.RENK_KART_KENAR,
        )
        tk.Frame(dis, bg=serit_rengi, height=4).pack(side=tk.TOP, fill=tk.X)

        ic = tk.Frame(dis, bg=self.RENK_KART, padx=12, pady=8)
        ic.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        baslik_satiri = tk.Frame(ic, bg=self.RENK_KART)
        baslik_satiri.pack(fill=tk.X, pady=(0, 4))

        tk.Label(
            baslik_satiri,
            text=ust_baslik,
            bg=self.RENK_KART,
            fg=self.RENK_METIN_KOYU,
            font=("Segoe UI", 9, "bold"),
        ).pack(side=tk.LEFT)

        tk.Label(
            baslik_satiri,
            text=teknik_alt_baslik,
            bg=self.RENK_KART,
            fg="#64748b",
            font=("Segoe UI", 8),
        ).pack(side=tk.RIGHT)

        tk.Frame(ic, bg="#f1f5f9", height=1).pack(fill=tk.X, pady=(0, 6))
        return dis, ic

    def _sag_calisma_alanini_olustur(self):
        # 1. üst satır: 3 modern karar destek kartı
        ust_satir = tk.Frame(self.sag_panel, bg=self.RENK_ARKAPLAN)
        ust_satir.pack(side=tk.TOP, fill=tk.X, pady=(0, 8))
        ust_satir.columnconfigure(0, weight=10)
        ust_satir.columnconfigure(1, weight=10)
        ust_satir.columnconfigure(2, weight=14)

        # kart 1: bulanık mantık klinik aciliyet
        kart1_dis, kart1 = self._modern_kart_olustur(
            ust_satir,
            "KLİNİK TRİYAJ SKORU",
            "Mamdani Bulanık Çıkarım",
            "#ef4444",
        )
        kart1_dis.grid(row=0, column=0, sticky="nsew", padx=(0, 8))

        skor_satir = tk.Frame(kart1, bg=self.RENK_KART)
        skor_satir.pack(fill=tk.X)

        self.aciliyet_puan_etiketi = tk.Label(
            skor_satir,
            text="0.0 / 100",
            bg=self.RENK_KART,
            fg=self.RENK_METIN_KOYU,
            font=("Segoe UI", 15, "bold"),
        )
        self.aciliyet_puan_etiketi.pack(side=tk.LEFT)

        self.risk_etiketi = tk.Label(
            skor_satir,
            text="BEKLENİYOR",
            bg="#e2e8f0",
            fg="#334155",
            font=("Segoe UI", 8, "bold"),
            padx=8,
            pady=3,
        )
        self.risk_etiketi.pack(side=tk.RIGHT, pady=3)

        # özel düz ilerleme göstergesi
        self.puan_bar_tuvali = tk.Canvas(kart1, height=10, bg="#e2e8f0", highlightthickness=0)
        self.puan_bar_tuvali.pack(fill=tk.X, pady=(6, 8))

        tk.Label(
            kart1,
            text="Bulanık Üyelik Dereceleri μ(x):",
            bg=self.RENK_KART,
            fg=self.RENK_METIN_GRI,
            font=("Segoe UI", 8, "bold"),
        ).pack(anchor="w")

        self.uyelik_tuvali = tk.Canvas(kart1, height=64, bg="#f8fafc", highlightthickness=1, highlightbackground="#e2e8f0")
        self.uyelik_tuvali.pack(fill=tk.X, pady=(3, 0))

        # kart 2: rekabetçi kaynak tahsisi (minimax ve alfa-beta)
        kart2_dis, kart2 = self._modern_kart_olustur(
            ust_satir,
            "KRİTİK KAYNAK TAHSİSİ",
            "Minimax / Alfa-Beta",
            self.RENK_MOR,
        )
        kart2_dis.grid(row=0, column=1, sticky="nsew", padx=(0, 8))

        self.tahsis_rozet = tk.Label(
            kart2,
            text="TAHSİS BEKLENİYOR",
            bg="#dcfce7",
            fg="#166534",
            font=("Segoe UI", 8, "bold"),
            padx=8,
            pady=3,
        )
        self.tahsis_rozet.pack(anchor="w")

        self.atanan_birim_etiketi = tk.Label(
            kart2,
            text="Atanan Ünite: -",
            bg=self.RENK_KART,
            fg=self.RENK_METIN_KOYU,
            font=("Segoe UI", 9, "bold"),
            anchor="w",
            justify=tk.LEFT,
            wraplength=255,
        )
        self.atanan_birim_etiketi.pack(fill=tk.X, anchor="w", pady=(5, 2))

        self.fayda_etiketi = tk.Label(
            kart2,
            text="Statik Değerlendirme U(s): -",
            bg=self.RENK_KART,
            fg=self.RENK_METIN_GRI,
            font=("Segoe UI", 8),
        )
        self.fayda_etiketi.pack(anchor="w")

        sayac_cerceve = tk.Frame(kart2, bg="#f8fafc", highlightthickness=1, highlightbackground="#e2e8f0", padx=8, pady=5)
        sayac_cerceve.pack(fill=tk.X, pady=(6, 6))
        sayac_cerceve.columnconfigure(0, weight=1)
        sayac_cerceve.columnconfigure(1, weight=1)

        self.minimax_etiketi = tk.Label(
            sayac_cerceve,
            text="Minimax: - düğüm",
            bg="#f8fafc",
            fg="#334155",
            font=("Segoe UI", 8, "bold"),
        )
        self.minimax_etiketi.grid(row=0, column=0, sticky="w")

        self.alfabeta_etiketi = tk.Label(
            sayac_cerceve,
            text="Alfa-Beta: - düğüm",
            bg="#f8fafc",
            fg=self.RENK_MOR,
            font=("Segoe UI", 8, "bold"),
        )
        self.alfabeta_etiketi.grid(row=0, column=1, sticky="e")

        self.budama_etiketi = tk.Label(
            kart2,
            text="Budanan Düğüm: -  |  Arama Tasarrufu: %0.0",
            bg="#eef2ff",
            fg="#3730a3",
            font=("Segoe UI", 8, "bold"),
            padx=8,
            pady=4,
        )
        self.budama_etiketi.pack(fill=tk.X)

        # kart 3: uzman sistem ön tanı ve açıklama izi
        kart3_dis, kart3 = self._modern_kart_olustur(
            ust_satir,
            "UZMAN SİSTEM ÖN TANI VE AÇIKLAMA İZİ",
            "Modus Ponens Zincirleme",
            self.RENK_TEAL,
        )
        kart3_dis.grid(row=0, column=2, sticky="nsew")

        self.on_tani_etiketi = tk.Label(
            kart3,
            text="Klinik Ön Tanı: -",
            bg=self.RENK_KART,
            fg="#0f766e",
            font=("Segoe UI", 9, "bold"),
            wraplength=420,
            justify=tk.LEFT,
        )
        self.on_tani_etiketi.pack(anchor="w")

        self.onerilen_birim_etiketi = tk.Label(
            kart3,
            text="Hedef Uzmanlık Birimi: -",
            bg=self.RENK_KART,
            fg=self.RENK_METIN_GRI,
            font=("Segoe UI", 8),
        )
        self.onerilen_birim_etiketi.pack(anchor="w", pady=(1, 4))

        aciklama_dis = tk.Frame(kart3, bg="#f8fafc", highlightthickness=1, highlightbackground="#e2e8f0")
        aciklama_dis.pack(fill=tk.BOTH, expand=True)

        self.aciklama_kutusu = tk.Text(
            aciklama_dis,
            height=4,
            bg="#f8fafc",
            fg="#1e293b",
            font=("Segoe UI", 8),
            relief=tk.FLAT,
            padx=6,
            pady=4,
            wrap=tk.WORD,
            state=tk.DISABLED,
        )
        kaydirma = ttk.Scrollbar(aciklama_dis, orient=tk.VERTICAL, command=self.aciklama_kutusu.yview)
        self.aciklama_kutusu.configure(yscrollcommand=kaydirma.set)
        self.aciklama_kutusu.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        kaydirma.pack(side=tk.RIGHT, fill=tk.Y)

        # 2. orta satır: 5 arama algoritması karşılaştırma tablosu
        tablo_dis, tablo_ic = self._modern_kart_olustur(
            self.sag_panel,
            "DURUM UZAYI ARAMA ALGORİTMALARI PERFORMANS KIYASLAMASI",
            "Tablodan seçilen algoritmanın rotası aşağıdaki yerleşke planında çizilir",
            self.RENK_MAVI,
        )
        tablo_dis.pack(side=tk.TOP, fill=tk.X, pady=(0, 8))

        sutunlar = ("algoritma", "maliyet", "genisletilen", "sure", "adim", "rota")
        self.arama_tablosu = ttk.Treeview(
            tablo_ic,
            columns=sutunlar,
            show="headings",
            height=5,
            style="Modern.Treeview",
        )
        self.arama_tablosu.tag_configure("cift", background="#f8fafc")
        self.arama_tablosu.tag_configure("tek", background="#ffffff")

        basliklar = [
            ("algoritma", "Arama Yöntemi", 145, "w"),
            ("maliyet", "Yol Maliyeti g(n)", 115, "center"),
            ("genisletilen", "Genişletilen Düğüm", 125, "center"),
            ("sure", "Çalışma Süresi (ms)", 125, "center"),
            ("adim", "Uğranan Birim", 100, "center"),
            ("rota", "Hesaplanan Sevk Rotası (Başlangıç -> Hedef)", 360, "w"),
        ]
        for kod, metin, genislik, hiza in basliklar:
            self.arama_tablosu.heading(kod, text=metin)
            self.arama_tablosu.column(kod, width=genislik, anchor=hiza)

        self.arama_tablosu.pack(fill=tk.X)
        self.arama_tablosu.bind("<<TreeviewSelect>>", self._tablodan_rota_secildi)

        # 3. alt satır: interaktif hastane yerleşke grafı G=(V,E) ve aktif rota haritası
        harita_dis, harita_ic = self._modern_kart_olustur(
            self.sag_panel,
            "HASTANE YERLEŞKE GRAFI G = (V, E) VE OTONOM SEVK ROTASI",
            "Yeşil: Başlangıç  •  Mavi Oklar: Seçili Rota  •  Kırmızı: Atanan Hedef Birim",
            "#0f172a",
        )
        harita_dis.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        self.harita_bilgi_etiketi = tk.Label(
            harita_ic,
            text="Aktif Rota: -",
            bg=self.RENK_KART,
            fg=self.RENK_MAVI_KOYU,
            font=("Segoe UI", 8, "bold"),
        )
        self.harita_bilgi_etiketi.pack(anchor="w", pady=(0, 4))

        self.harita_tuvali = tk.Canvas(
            harita_ic,
            bg="#f8fafc",
            highlightthickness=1,
            highlightbackground="#e2e8f0",
        )
        self.harita_tuvali.pack(fill=tk.BOTH, expand=True)
        self.harita_tuvali.bind("<Configure>", lambda _e: self._yerleske_haritasini_ciz())

    def _vaka_ozet_etiketi(self, vaka):
        if vaka.gogus_agrisi:
            klinik_not = "Kardiyak Akut Profil"
        elif vaka.ates >= 38.0:
            klinik_not = "Febril Enfeksiyon Profili"
        else:
            klinik_not = "Stabil Ayaktan Muayene"
        return f"{vaka.hasta_id} | {vaka.ad_soyad} ({vaka.yas}Y - {klinik_not})"

    def _senaryo_secildi(self):
        self.secili_vakayi_yukle()
        self.analizi_calistir()

    def _mevcut_konum_listesi(self):
        dugumler, _ = self._aktif_graf_verisini_al()
        return list(dugumler.keys())

    def _aktif_graf_verisini_al(self):
        """koordinatör grafı hazırsa onu okur, henüz boşsa örnek yerleşke grafını döndürür."""
        if self.koordinator is not None and getattr(self.koordinator, "graf", None) is not None:
            graf = self.koordinator.graf
            ham_dugumler = getattr(graf, "dugumler", None)
            dugum_sozlugu = {}

            if isinstance(ham_dugumler, dict) and ham_dugumler:
                for anahtar, nesne in ham_dugumler.items():
                    if hasattr(nesne, "x") and hasattr(nesne, "y"):
                        dugum_sozlugu[str(anahtar)] = nesne
            elif isinstance(ham_dugumler, list) and ham_dugumler:
                for nesne in ham_dugumler:
                    if hasattr(nesne, "dugum_id") and hasattr(nesne, "x"):
                        dugum_sozlugu[str(nesne.dugum_id)] = nesne

            if dugum_sozlugu:
                kenarlar = self._graftan_kenarlari_cikar(graf, dugum_sozlugu)
                return dugum_sozlugu, kenarlar

        return dict(ORNEK_YERLESKE_DUGUMLERI), list(ORNEK_YERLESKE_KENARLARI)

    def _graftan_kenarlari_cikar(self, graf, dugum_sozlugu):
        kenarlar = []
        gorulen = set()

        if hasattr(graf, "komsulari_getir"):
            for kaynak_id in dugum_sozlugu:
                try:
                    komsular = graf.komsulari_getir(kaynak_id)
                except Exception:
                    continue
                if isinstance(komsular, dict):
                    iterasyon = komsular.items()
                elif isinstance(komsular, list):
                    iterasyon = [
                        (eleman[0], eleman[1]) if isinstance(eleman, (tuple, list)) and len(eleman) >= 2 else (eleman, 1)
                        for eleman in komsular
                    ]
                else:
                    continue

                for hedef, maliyet in iterasyon:
                    hedef_id = getattr(hedef, "dugum_id", str(hedef))
                    anahtar = tuple(sorted((str(kaynak_id), str(hedef_id))))
                    if hedef_id in dugum_sozlugu and anahtar not in gorulen:
                        gorulen.add(anahtar)
                        kenarlar.append((str(kaynak_id), str(hedef_id), maliyet))
        return kenarlar

    def _konum_adini_eslestir(self, girilen_konum):
        temiz = girilen_konum.strip()
        mevcutlar = self._mevcut_konum_listesi()
        for dugum_id in mevcutlar:
            if dugum_id.lower() == temiz.lower():
                return dugum_id
        return temiz if temiz else "ACIL_GIRIS"

    def _birim_etiketi_getir(self, dugum_id):
        dugumler, _ = self._aktif_graf_verisini_al()
        if dugum_id in dugumler:
            nesne = dugumler[dugum_id]
            return f"{nesne.ad} ({dugum_id})"
        return str(dugum_id)

    def _sayisal_veya_metin(self, metin):
        deger = metin.strip()
        if deger == "":
            return None
        try:
            if "." in deger or "," in deger:
                return float(deger.replace(",", "."))
            return int(deger)
        except ValueError:
            return deger

    def _formdan_hasta_olustur(self):
        try:
            hasta_id = self.girdi_degiskenleri["hasta_id"].get().strip() or "AT-YENI"
            ad_soyad = self.girdi_degiskenleri["ad_soyad"].get().strip() or "Kayıtsız Acil Hasta"
            yas = int(float(self.girdi_degiskenleri["yas"].get().strip()))
            ates = float(self.girdi_degiskenleri["ates"].get().strip().replace(",", "."))
            nabiz = int(float(self.girdi_degiskenleri["nabiz"].get().strip()))
            buyuk_tansiyon = int(float(self.girdi_degiskenleri["buyuk_tansiyon"].get().strip()))
            kucuk_tansiyon = int(float(self.girdi_degiskenleri["kucuk_tansiyon"].get().strip()))
            agri_seviyesi = float(self.girdi_degiskenleri["agri_seviyesi"].get().strip().replace(",", "."))
        except ValueError:
            messagebox.showerror(
                "Parametre Hatası",
                "Lütfen yaş, vücut sıcaklığı, nabız, kan basıncı ve VAS ağrı alanlarına sayısal değer girin.",
            )
            return None

        if not (0 <= agri_seviyesi <= 10):
            messagebox.showwarning("Sınır Uyarısı", "VAS ağrı skoru 0 ile 10 arasında olmalıdır.")
            return None

        tahliller = {}
        for tahlil_adi in ("troponin", "wbc", "ckmb"):
            deger = self._sayisal_veya_metin(self.girdi_degiskenleri[tahlil_adi].get())
            if deger is not None:
                tahliller[tahlil_adi] = deger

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
            messagebox.showerror("Parametre Hatası", "Hastane kapasite alanları tam sayı olmalıdır.")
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
        if 0 <= indeks < len(self.test_vakalari):
            self._hasta_nesnesini_forma_yaz(self.test_vakalari[indeks])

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
        aday_hastalar = [
            ("AT-204", "Selahattin Kılıç", 69, 37.6, 136, 172, 104, 9, True, 0.92, 12800, 29),
            ("AT-318", "Meryem Aksoy", 53, 39.4, 118, 102, 66, 6, False, 0.03, 17400, 11),
            ("AT-409", "Oğuzhan Yıldırım", 34, 37.1, 124, 168, 98, 8, False, 0.05, 10900, 16),
            ("AT-512", "Büşra Karaca", 27, 36.7, 78, 116, 74, 2, False, 0.01, 6900, 8),
            ("AT-615", "Haldun Çevik", 61, 38.7, 128, 158, 96, 8, True, 0.67, 14200, 22),
        ]
        kod, ad, yas, ates, nabiz, b_tan, k_tan, agri, gogus, trop, wbc, ckmb = random.choice(aday_hastalar)
        baslangic_havuzu = ["ACIL_GIRIS", "TRIYAJ_KIRMIZI", "POLIKLINIK_1"]
        mevcutlar = self._mevcut_konum_listesi()
        uygun_baslangiclar = [k for k in baslangic_havuzu if k in mevcutlar] or mevcutlar

        yeni_vaka = Hasta(
            hasta_id=kod,
            ad_soyad=ad,
            yas=yas,
            ates=ates,
            nabiz=nabiz,
            buyuk_tansiyon=b_tan,
            kucuk_tansiyon=k_tan,
            agri_seviyesi=agri,
            gogus_agrisi=gogus,
            tahlil_sonuclari={"troponin": trop, "wbc": wbc, "ckmb": ckmb},
            bulundugu_konum=random.choice(uygun_baslangiclar),
        )
        self._hasta_nesnesini_forma_yaz(yeni_vaka)
        self.vaka_secici.set(f"{kod} | {ad} (Rastgele Canlı Vaka)")
        self.analizi_calistir()

    def formu_temizle(self):
        for degisken in self.girdi_degiskenleri.values():
            degisken.set("")
        self.girdi_degiskenleri["hasta_id"].set("AT-YENI")
        self.gogus_agrisi_var.set(False)
        self.konum_var.set("ACIL_GIRIS")
        self.vaka_secici.set("Yeni Manuel Hasta Girişi")

    def analizi_calistir(self):
        if not self._hastane_durumunu_guncelle():
            return
        hasta = self._formdan_hasta_olustur()
        if hasta is None:
            return

        paket = self._koordinator_veya_yedek_calistir(hasta)
        self.son_analiz_paketi = paket
        self._panelleri_guncelle(paket)

    def _koordinator_veya_yedek_calistir(self, hasta):
        if self.koordinator is not None:
            try:
                sonuc = self.koordinator.vaka_analiz_et(hasta)
                if isinstance(sonuc, dict) and sonuc.get("bulanik") is not None:
                    self.calisma_modu_etiketi.config(
                        text="Çalışma Modu: Canlı Entegre Modüller",
                        bg="#064e3b",
                        fg="#6ee7b7",
                    )
                    return sonuc
            except Exception as hata:
                self.calisma_modu_etiketi.config(
                    text=f"Simülasyon Modu (Beklenen Modül: {type(hata).__name__})",
                    bg="#78350f",
                    fg="#fde68a",
                )
        else:
            self.calisma_modu_etiketi.config(
                text="Çalışma Modu: Yerleşik Klinik Simülasyon",
                bg="#1e293b",
                fg="#38bdf8",
            )

        return self._ornek_analiz_paketi_uret(hasta)

    def _panelleri_guncelle(self, paket):
        bulanik = paket["bulanik"]
        kaynak = paket["kaynak"]
        cikarim = paket["cikarim"]
        arama_listesi = paket["arama_sonuclari"]

        # 1. klinik triyaj kartı güncellemesi
        puan = round(float(bulanik.aciliyet_puani), 1)
        risk = str(bulanik.risk_seviyesi)
        self.aciliyet_puan_etiketi.config(text=f"{puan} / 100")

        risk_kucuk = risk.lower()
        if "kritik" in risk_kucuk or "yüksek" in risk_kucuk or "yuksek" in risk_kucuk:
            rozet_bg, rozet_fg, bar_renk = "#fee2e2", "#991b1b", "#dc2626"
            alan_adi = f"{risk.upper()} (KIRMIZI ALAN)"
        elif "orta" in risk_kucuk:
            rozet_bg, rozet_fg, bar_renk = "#fef3c7", "#92400e", "#d97706"
            alan_adi = f"{risk.upper()} (SARI ALAN)"
        else:
            rozet_bg, rozet_fg, bar_renk = "#dcfce7", "#166534", "#16a34a"
            alan_adi = f"{risk.upper()} (YEŞİL ALAN)"

        self.risk_etiketi.config(text=alan_adi, bg=rozet_bg, fg=rozet_fg)
        self._puan_cubugunu_ciz(puan, bar_renk)
        self._uyelik_cubuklarini_ciz(bulanik.uyelik_degerleri)

        # 2. kaynak tahsis kartı güncellemesi
        if kaynak.tahsis_edildi_mi:
            self.tahsis_rozet.config(text="KAYNAK TAHSİSİ ONAYLANDI", bg="#dcfce7", fg="#166534")
        else:
            self.tahsis_rozet.config(text="KAPASİTE DOLU -> ALTERNATİF ÜNİTE", bg="#fef3c7", fg="#92400e")

        self.atanan_birim_etiketi.config(text=f"Atanan Ünite: {self._birim_etiketi_getir(kaynak.atanan_birim)}")
        self.fayda_etiketi.config(text=f"Statik Değerlendirme Fonksiyonu U(s): {kaynak.fayda_puani}")
        self.minimax_etiketi.config(text=f"Minimax: {kaynak.minimax_dugum_sayisi} düğüm")
        self.alfabeta_etiketi.config(text=f"Alfa-Beta: {kaynak.alfabeta_dugum_sayisi} düğüm")

        budanan = max(0, kaynak.minimax_dugum_sayisi - kaynak.alfabeta_dugum_sayisi)
        self.budama_etiketi.config(
            text=f"Budanan Dal: {budanan} düğüm  |  Arama Tasarrufu: %{kaynak.budama_orani}"
        )

        # 3. uzman sistem ön tanı ve açıklama izi güncellemesi
        tani_metni = ", ".join(cikarim.on_tanilar) if cikarim.on_tanilar else "Akut Patolojik Risk Saptanmadı"
        self.on_tani_etiketi.config(text=f"Klinik Ön Tanı: {tani_metni}")
        self.onerilen_birim_etiketi.config(text=f"Önerilen Birim: {self._birim_etiketi_getir(cikarim.hedef_birim)}")

        iz_satirlari = [f"[{sira}] {iz}" for sira, iz in enumerate(cikarim.aciklama_izleri or [], start=1)]
        if not iz_satirlari:
            iz_satirlari = ["Tetiklenen kural kaydı bulunamadı."]
        self._metin_yaz(self.aciklama_kutusu, "\n".join(iz_satirlari))

        # 4. arama algoritmaları tablosu güncellemesi
        for satir in self.arama_tablosu.get_children():
            self.arama_tablosu.delete(satir)

        varsayilan_id = None
        for indeks, sonuc in enumerate(arama_listesi or []):
            if sonuc is None:
                continue
            rota_listesi = sonuc.rota if sonuc.rota else []
            rota_metni = " -> ".join(rota_listesi) if rota_listesi else "Ulaşılabilir rota bulunamadı"
            maliyet = round(float(sonuc.toplam_maliyet), 2) if sonuc.toplam_maliyet is not None else "-"
            sure = round(float(sonuc.islem_suresi_ms), 4) if sonuc.islem_suresi_ms is not None else "-"
            etiket_turu = "cift" if indeks % 2 == 1 else "tek"

            satir_id = self.arama_tablosu.insert(
                "",
                tk.END,
                iid=str(indeks),
                tags=(etiket_turu,),
                values=(
                    sonuc.algoritma_adi,
                    maliyet,
                    sonuc.genisletilen_dugum_sayisi,
                    sure,
                    len(rota_listesi),
                    rota_metni,
                ),
            )
            if "a*" in str(sonuc.algoritma_adi).lower() or varsayilan_id is None:
                varsayilan_id = satir_id

        if varsayilan_id is not None:
            self.arama_tablosu.selection_set(varsayilan_id)
            self._tablodan_rota_secildi()
        else:
            self.secili_rota = []
            self._yerleske_haritasini_ciz()

    def _puan_cubugunu_ciz(self, puan, renk):
        self.puan_bar_tuvali.update_idletasks()
        genislik = max(180, self.puan_bar_tuvali.winfo_width())
        self.puan_bar_tuvali.delete("all")
        self.puan_bar_tuvali.create_rectangle(0, 0, genislik, 10, fill="#e2e8f0", width=0)
        dolu = int((max(0.0, min(100.0, puan)) / 100.0) * genislik)
        if dolu > 0:
            self.puan_bar_tuvali.create_rectangle(0, 0, dolu, 10, fill=renk, width=0)

    def _uyelik_cubuklarini_ciz(self, uyelikler):
        self.uyelik_tuvali.update_idletasks()
        genislik = max(210, self.uyelik_tuvali.winfo_width())
        self.uyelik_tuvali.delete("all")

        duz_liste = []
        if isinstance(uyelikler, dict):
            for anahtar, deger in uyelikler.items():
                if isinstance(deger, dict):
                    en_baskini = max(deger.items(), key=lambda x: float(x[1]) if isinstance(x[1], (int, float)) else 0.0)
                    duz_liste.append((f"{anahtar.capitalize()} ({en_baskini[0]})", float(en_baskini[1])))
                elif isinstance(deger, (int, float)):
                    duz_liste.append((str(anahtar), float(deger)))

        for sira, (etiket, oran) in enumerate(duz_liste[:3]):
            y_ust = 6 + sira * 19
            oran_sinirli = max(0.0, min(1.0, oran))
            self.uyelik_tuvali.create_text(6, y_ust + 6, text=etiket[:24], anchor="w", fill="#334155", font=("Segoe UI", 8))

            bar_x1 = 136
            bar_x2 = genislik - 38
            if bar_x2 > bar_x1:
                self.uyelik_tuvali.create_rectangle(bar_x1, y_ust + 2, bar_x2, y_ust + 11, fill="#e2e8f0", width=0)
                dolu_x = bar_x1 + int((bar_x2 - bar_x1) * oran_sinirli)
                bar_rengi = "#ef4444" if oran_sinirli >= 0.7 else ("#f59e0b" if oran_sinirli >= 0.35 else "#10b981")
                self.uyelik_tuvali.create_rectangle(bar_x1, y_ust + 2, dolu_x, y_ust + 11, fill=bar_rengi, width=0)

            self.uyelik_tuvali.create_text(
                genislik - 6,
                y_ust + 6,
                text=f"{oran_sinirli:.2f}",
                anchor="e",
                fill="#0f172a",
                font=("Segoe UI", 8, "bold"),
            )

    def _tablodan_rota_secildi(self, _olay=None):
        secim = self.arama_tablosu.selection()
        if not secim or self.son_analiz_paketi is None:
            return
        indeks = int(secim[0])
        sonuclar = self.son_analiz_paketi.get("arama_sonuclari", [])
        if 0 <= indeks < len(sonuclar) and sonuclar[indeks] is not None:
            secilen = sonuclar[indeks]
            self.secili_rota = secilen.rota or []
            self.secili_algoritma_adi = secilen.algoritma_adi
            adim_metni = " -> ".join(self.secili_rota) if self.secili_rota else "Rota bulunamadı"
            self.harita_bilgi_etiketi.config(
                text=f"Gösterilen Algoritma: {secilen.algoritma_adi}  |  Toplam Maliyet g(n) = {secilen.toplam_maliyet}  |  İzlek: {adim_metni}"
            )
            self._yerleske_haritasini_ciz()

    def _yerleske_haritasini_ciz(self):
        tuval = self.harita_tuvali
        genislik = tuval.winfo_width()
        yukseklik = tuval.winfo_height()
        if genislik < 80 or yukseklik < 80:
            return

        tuval.delete("all")
        dugumler, kenarlar = self._aktif_graf_verisini_al()
        if not dugumler:
            return

        # zemin kat ve 1. kat bölge arka plan şeritleri
        orta_bolme = int(genislik * 0.60)
        tuval.create_rectangle(8, 8, orta_bolme - 4, yukseklik - 8, fill="#f1f5f9", outline="#cbd5e1", dash=(4, 3))
        tuval.create_rectangle(orta_bolme + 4, 8, genislik - 8, yukseklik - 8, fill="#eef2ff", outline="#c7d2fe", dash=(4, 3))

        tuval.create_text(18, 20, text="ZEMİN KAT — Acil Kabul, Triyaj ve Tanı Birimleri", anchor="w", fill="#475569", font=("Segoe UI", 8, "bold"))
        tuval.create_text(orta_bolme + 14, 20, text="1. KAT — Yoğun Bakım, Ameliyathane ve Klinik Servisler", anchor="w", fill="#3730a3", font=("Segoe UI", 8, "bold"))

        # düğüm koordinatlarını mevcut tuval boyutuna doğrusal ölçekle
        x_degerleri = [float(d.x) for d in dugumler.values()]
        y_degerleri = [float(d.y) for d in dugumler.values()]
        min_x, max_x = min(x_degerleri), max(x_degerleri)
        min_y, max_y = min(y_degerleri), max(y_degerleri)
        aralik_x = max(1.0, max_x - min_x)
        aralik_y = max(1.0, max_y - min_y)

        yatay_bosluk = 72
        ust_bosluk = 44
        alt_bosluk = 44

        ekran_konumlari = {}
        for dugum_id, nesne in dugumler.items():
            oran_x = (float(nesne.x) - min_x) / aralik_x
            oran_y = (float(nesne.y) - min_y) / aralik_y
            ekran_x = yatay_bosluk + oran_x * max(40, genislik - 2 * yatay_bosluk)
            ekran_y = ust_bosluk + oran_y * max(40, yukseklik - ust_bosluk - alt_bosluk)
            ekran_konumlari[dugum_id] = (ekran_x, ekran_y)

        # aktif rota kenar çiftlerini belirle
        rota_kenarlari = set()
        for i in range(len(self.secili_rota) - 1):
            rota_kenarlari.add((self.secili_rota[i], self.secili_rota[i + 1]))

        # 1. tüm koridor / asansör bağlantılarını çiz
        for kaynak, hedef, maliyet in kenarlar:
            if kaynak not in ekran_konumlari or hedef not in ekran_konumlari:
                continue
            x1, y1 = ekran_konumlari[kaynak]
            x2, y2 = ekran_konumlari[hedef]

            aktif_mi = (kaynak, hedef) in rota_kenarlari or (hedef, kaynak) in rota_kenarlari
            if not aktif_mi:
                tuval.create_line(x1, y1, x2, y2, fill="#cbd5e1", width=2)
                orta_x, orta_y = (x1 + x2) / 2, (y1 + y2) / 2
                tuval.create_rectangle(orta_x - 10, orta_y - 7, orta_x + 10, orta_y + 7, fill="#ffffff", outline="#cbd5e1")
                tuval.create_text(orta_x, orta_y, text=str(maliyet), fill="#64748b", font=("Segoe UI", 7))

        # 2. seçili algoritmanın rotasını yönlü mavi oklarla üstte çiz
        for i in range(len(self.secili_rota) - 1):
            kaynak = self.secili_rota[i]
            hedef = self.secili_rota[i + 1]
            if kaynak not in ekran_konumlari or hedef not in ekran_konumlari:
                continue
            x1, y1 = ekran_konumlari[kaynak]
            x2, y2 = ekran_konumlari[hedef]

            # ok ucunun düğüm dairesinin tam kenarında bitmesi için kısaltma
            aci = math.atan2(y2 - y1, x2 - x1)
            hedef_x = x2 - math.cos(aci) * 16
            hedef_y = y2 - math.sin(aci) * 16

            tuval.create_line(
                x1,
                y1,
                hedef_x,
                hedef_y,
                fill="#2563eb",
                width=4,
                arrow=tk.LAST,
                arrowshape=(11, 14, 5),
            )

        # 3. hastane birim düğümlerini çiz
        baslangic_id = self.secili_rota[0] if self.secili_rota else None
        hedef_id = self.secili_rota[-1] if self.secili_rota else None

        for dugum_id, nesne in dugumler.items():
            x, y = ekran_konumlari[dugum_id]
            if dugum_id == baslangic_id:
                dolgu, cerceve, yazi_renk = "#10b981", "#047857", "#ffffff"
            elif dugum_id == hedef_id:
                dolgu, cerceve, yazi_renk = "#ef4444", "#991b1b", "#ffffff"
            elif dugum_id in self.secili_rota:
                dolgu, cerceve, yazi_renk = "#2563eb", "#1e3a8a", "#ffffff"
            else:
                dolgu = "#ffffff" if getattr(nesne, "kat", 0) == 0 else "#e0e7ff"
                cerceve, yazi_renk = "#475569", "#0f172a"

            yaricap = 14
            tuval.create_oval(
                x - yaricap,
                y - yaricap,
                x + yaricap,
                y + yaricap,
                fill=dolgu,
                outline=cerceve,
                width=2,
            )
            kat_no = getattr(nesne, "kat", 0)
            tuval.create_text(x, y, text=f"K{kat_no}", fill=yazi_renk, font=("Segoe UI", 8, "bold"))

            gorunen_ad = getattr(nesne, "ad", dugum_id)
            tuval.create_text(
                x,
                y + 23,
                text=gorunen_ad,
                fill="#0f172a",
                font=("Segoe UI", 8, "bold"),
            )

    def toplu_karsilastirma_ac(self):
        """hazır test vakalarının tamamını uçtan uca çalıştırıp özet pencerede kıyaslar."""
        pencere = tk.Toplevel(self.pencere)
        pencere.title("Uçtan Uca Senaryo Kıyaslama Raporu")
        pencere.geometry("940x320")
        pencere.configure(bg=self.RENK_ARKAPLAN)

        ust = tk.Frame(pencere, bg="#0f172a", padx=14, pady=10)
        ust.pack(fill=tk.X)
        tk.Label(
            ust,
            text="TÜM HAZIR KLİNİK SENARYOLARIN UÇTAN UCA ENTEGRASYON VE PERFORMANS ÖZETİ",
            bg="#0f172a",
            fg="#f8fafc",
            font=("Segoe UI", 10, "bold"),
        ).pack(anchor="w")

        govde = tk.Frame(pencere, bg=self.RENK_ARKAPLAN, padx=12, pady=12)
        govde.pack(fill=tk.BOTH, expand=True)

        sutunlar = ("vaka", "puan", "risk", "tani", "birim", "budama", "maliyet")
        tablo = ttk.Treeview(govde, columns=sutunlar, show="headings", height=6, style="Modern.Treeview")

        baslik_ayarlari = [
            ("vaka", "Hasta Kodu ve Adı", 165),
            ("puan", "Aciliyet Skoru", 100),
            ("risk", "Triyaj Grubu", 95),
            ("tani", "Uzman Sistem Ön Tanısı", 215),
            ("birim", "Atanan Hedef Birim", 145),
            ("budama", "Alfa-Beta Tasarrufu", 120),
            ("maliyet", "Optimal Yol g(n)", 105),
        ]
        for kod, ad, gen in baslik_ayarlari:
            tablo.heading(kod, text=ad)
            tablo.column(kod, width=gen, anchor="center" if kod in ("puan", "risk", "budama", "maliyet") else "w")

        for vaka in self.test_vakalari:
            temiz_vaka = Hasta(
                hasta_id=vaka.hasta_id,
                ad_soyad=vaka.ad_soyad,
                yas=vaka.yas,
                ates=vaka.ates,
                nabiz=vaka.nabiz,
                buyuk_tansiyon=vaka.buyuk_tansiyon,
                kucuk_tansiyon=vaka.kucuk_tansiyon,
                agri_seviyesi=vaka.agri_seviyesi,
                gogus_agrisi=vaka.gogus_agrisi,
                tahlil_sonuclari=vaka.tahlil_sonuclari,
                bulundugu_konum=self._konum_adini_eslestir(str(vaka.bulundugu_konum)),
            )
            paket = self._koordinator_veya_yedek_calistir(temiz_vaka)
            aramalar = [s for s in (paket.get("arama_sonuclari") or []) if s is not None]
            en_iyi_maliyet = min((s.toplam_maliyet for s in aramalar), default="-")
            tani = ", ".join(paket["cikarim"].on_tanilar) if paket["cikarim"].on_tanilar else "-"

            tablo.insert(
                "",
                tk.END,
                values=(
                    f"{vaka.hasta_id} - {vaka.ad_soyad}",
                    f"{round(float(paket['bulanik'].aciliyet_puani), 1)} / 100",
                    paket["bulanik"].risk_seviyesi,
                    tani,
                    paket["kaynak"].atanan_birim,
                    f"%{paket['kaynak'].budama_orani}",
                    en_iyi_maliyet,
                ),
            )

        tablo.pack(fill=tk.BOTH, expand=True)

    def _metin_yaz(self, arac, metin):
        arac.config(state=tk.NORMAL)
        arac.delete("1.0", tk.END)
        arac.insert(tk.END, metin)
        arac.config(state=tk.DISABLED)

    def _ornek_analiz_paketi_uret(self, hasta):
        """diğer modüller henüz boşken arayüzü test etmek için gerçekçi klinik çıktı üretir."""
        ates_puan = max(0.0, min(32.0, (hasta.ates - 36.6) * 11.0))
        nabiz_puan = max(0.0, min(30.0, abs(hasta.nabiz - 74) * 0.48))
        agri_puan = max(0.0, min(38.0, hasta.agri_seviyesi * 3.8))
        puan = round(min(100.0, ates_puan + nabiz_puan + agri_puan), 1)

        troponin_ham = hasta.tahlil_sonuclari.get("troponin", 0)
        troponin_yuksek = isinstance(troponin_ham, (int, float)) and troponin_ham >= 0.4
        wbc_ham = hasta.tahlil_sonuclari.get("wbc", 7500)
        lokositoz = isinstance(wbc_ham, (int, float)) and wbc_ham >= 11000

        if hasta.gogus_agrisi and troponin_yuksek:
            puan = max(puan, 88.5)
            risk = "Kritik"
        elif puan >= 72:
            risk = "Kritik"
        elif puan >= 42:
            risk = "Orta"
        else:
            risk = "Düşük"

        uyelikler = {
            "Sıcaklık": {
                "normotermi": round(max(0.0, 1.0 - max(0.0, hasta.ates - 36.8) / 1.4), 2),
                "hipertermi": round(min(1.0, max(0.0, hasta.ates - 37.5) / 1.8), 2),
            },
            "Nabız": {
                "sinüs": round(max(0.0, 1.0 - abs(hasta.nabiz - 76) / 38.0), 2),
                "taşikardi": round(min(1.0, max(0.0, hasta.nabiz - 96) / 38.0), 2),
            },
            "VAS Ağrı": {
                "hafif": round(max(0.0, 1.0 - hasta.agri_seviyesi / 4.5), 2),
                "şiddetli": round(min(1.0, max(0.0, hasta.agri_seviyesi - 4.0) / 5.0), 2),
            },
        }
        bulanik = BulanikSonuc(aciliyet_puani=puan, risk_seviyesi=risk, uyelik_degerleri=uyelikler)

        on_tanilar = []
        izler = []

        if hasta.gogus_agrisi and troponin_yuksek:
            on_tanilar.append("Akut ST-Elevasyonlu Miyokard Enfarktüsü (STEMI)")
            hedef_birim = "KARDIYOLOJI_YBU"
            izler.append(f"Kural K-01: Akut Angina = Mevcut VE Troponin-I ({troponin_ham} ng/mL) >= 0.40 -> Miyokardiyal İskemi doğrulandı.")
            izler.append(f"Kural K-04: Miyokardiyal İskemi VE Kalp Hızı ({hasta.nabiz}/dk) > 100 -> Hedef ünite KARDIYOLOJI_YBU belirlendi.")
        elif hasta.agri_seviyesi >= 8 and hasta.buyuk_tansiyon >= 160:
            on_tanilar.append("Akut Travmatik Cerrahi / Hipertansif Kriz")
            hedef_birim = "AMELIYATHANE_1"
            izler.append(f"Kural K-07: VAS Ağrı ({hasta.agri_seviyesi}) >= 8 VE Sistolik KB ({hasta.buyuk_tansiyon} mmHg) >= 160 -> Acil Cerrahi Değerlendirme.")
            izler.append("Kural K-09: Yüksek travma/kriz skoru -> Hedef ünite AMELIYATHANE_1 belirlendi.")
        elif hasta.ates >= 38.0 or lokositoz:
            on_tanilar.append("Sistemik Bakteriyel Enfeksiyon / Sepsis İzlemi")
            hedef_birim = "DAHILIYE_SERVIS"
            izler.append(f"Kural K-11: Vücut Sıcaklığı ({hasta.ates} °C) >= 38.0 VEYA WBC ({wbc_ham}) >= 11000 -> Enfeksiyon odağı saptandı.")
            izler.append("Kural K-13: Hemodinamik takip gereksinimi -> Hedef ünite DAHILIYE_SERVIS belirlendi.")
        else:
            on_tanilar.append("Düşük Riskli Akut Başvuru (Ayaktan İzlem)")
            hedef_birim = "ACIL_GOZLEM"
            izler.append("Kural K-18: Vital parametreler ve kardiyak biyobelirteçler referans aralıkta -> ACIL_GOZLEM yönlendirmesi.")

        cikarim = CikarimSonucu(on_tanilar=on_tanilar, hedef_birim=hedef_birim, aciklama_izleri=izler)

        # hastane kapasite kısıtlarına duyarlı kaynak tahsisi
        if hedef_birim == "KARDIYOLOJI_YBU" and self.hastane_durumu.bos_ybu_yatagi <= 0:
            tahsis_onay = False
            atanan_birim = "TRIYAJ_KIRMIZI"
        elif hedef_birim == "AMELIYATHANE_1" and (
            self.hastane_durumu.bos_ameliyathane <= 0 or self.hastane_durumu.musait_cerrahi_ekip <= 0
        ):
            tahsis_onay = False
            atanan_birim = "TRIYAJ_KIRMIZI"
        else:
            tahsis_onay = True
            atanan_birim = hedef_birim

        fayda = round(puan * 1.35 - self.hastane_durumu.planli_ameliyat_sayisi * 5.2, 2)
        minimax_dugum = 156
        alfabeta_dugum = max(34, 62 - self.hastane_durumu.bos_ybu_yatagi * 6)
        kaynak = KaynakKarari(
            tahsis_edildi_mi=tahsis_onay,
            atanan_birim=atanan_birim,
            fayda_puani=fayda,
            minimax_dugum_sayisi=minimax_dugum,
            alfabeta_dugum_sayisi=alfabeta_dugum,
        )

        arama_sonuclari = self._ornek_rotalari_hesapla(hasta.bulundugu_konum, atanan_birim)

        return {
            "hasta": hasta,
            "cikarim": cikarim,
            "bulanik": bulanik,
            "kaynak": kaynak,
            "arama_sonuclari": arama_sonuclari,
        }

    def _ornek_rotalari_hesapla(self, baslangic, hedef):
        """örnek yerleşke grafı üzerinde gerçek yol maliyetleriyle 5 algoritma karşılaştırması üretir."""
        komsu_haritasi = {d_id: [] for d_id in ORNEK_YERLESKE_DUGUMLERI}
        for u, v, m in ORNEK_YERLESKE_KENARLARI:
            komsu_haritasi[u].append((v, m))
            komsu_haritasi[v].append((u, m))

        if baslangic not in komsu_haritasi:
            baslangic = "ACIL_GIRIS"
        if hedef not in komsu_haritasi:
            hedef = "KARDIYOLOJI_YBU"

        # ucs / a* için en düşük maliyetli gerçek yolu bul
        ziyaret = {}
        kuyruk = [(0, baslangic, [baslangic])]
        optimal_yol, optimal_maliyet = [baslangic], 0

        while kuyruk:
            kuyruk.sort(key=lambda x: x[0])
            maliyet, simdiki, yol = kuyruk.pop(0)
            if simdiki == hedef:
                optimal_yol, optimal_maliyet = yol, maliyet
                break
            if simdiki in ziyaret and ziyaret[simdiki] <= maliyet:
                continue
            ziyaret[simdiki] = maliyet
            for komsu, kenar_m in komsu_haritasi[simdiki]:
                kuyruk.append((maliyet + kenar_m, komsu, yol + [komsu]))

        # bfs için en az kenar sayılı yolu bul
        bfs_kuyruk = [(baslangic, [baslangic], 0)]
        bfs_gorulen = {baslangic}
        bfs_yol, bfs_maliyet = optimal_yol, optimal_maliyet
        while bfs_kuyruk:
            simdiki, yol, top_m = bfs_kuyruk.pop(0)
            if simdiki == hedef:
                bfs_yol, bfs_maliyet = yol, top_m
                break
            for komsu, kenar_m in komsu_haritasi[simdiki]:
                if komsu not in bfs_gorulen:
                    bfs_gorulen.add(komsu)
                    bfs_kuyruk.append((komsu, yol + [komsu], top_m + kenar_m))

        # dfs için derinlik öncelikli alternatif yolu bul
        dfs_yigin = [(baslangic, [baslangic], 0)]
        dfs_gorulen = set()
        dfs_yol, dfs_maliyet = optimal_yol, optimal_maliyet
        while dfs_yigin:
            simdiki, yol, top_m = dfs_yigin.pop()
            if simdiki == hedef:
                dfs_yol, dfs_maliyet = yol, top_m
                break
            if simdiki in dfs_gorulen:
                continue
            dfs_gorulen.add(simdiki)
            for komsu, kenar_m in komsu_haritasi[simdiki]:
                if komsu not in dfs_gorulen:
                    dfs_yigin.append((komsu, yol + [komsu], top_m + kenar_m))

        return [
            AramaSonucu("BFS (Genişlik Öncelikli)", bfs_yol, float(bfs_maliyet), 9, 0.148),
            AramaSonucu("DFS (Derinlik Öncelikli)", dfs_yol, float(dfs_maliyet), 8, 0.104),
            AramaSonucu("UCS (Eşit Maliyetli)", optimal_yol, float(optimal_maliyet), 10, 0.172),
            AramaSonucu("Greedy Best-First", bfs_yol, float(bfs_maliyet), 5, 0.083),
            AramaSonucu("A* (Manhattan Sezgisel)", optimal_yol, float(optimal_maliyet), 4, 0.091),
        ]

    def _ornek_vakalari_olustur(self):
        return [
            Hasta(
                hasta_id="AT-101",
                ad_soyad="Kemalettin Soylu",
                yas=64,
                ates=37.5,
                nabiz=132,
                buyuk_tansiyon=165,
                kucuk_tansiyon=100,
                agri_seviyesi=9,
                gogus_agrisi=True,
                tahlil_sonuclari={"troponin": 0.84, "wbc": 11800, "ckmb": 26},
                bulundugu_konum="ACIL_GIRIS",
            ),
            Hasta(
                hasta_id="AT-102",
                ad_soyad="Nermin Karahan",
                yas=48,
                ates=39.2,
                nabiz=114,
                buyuk_tansiyon=128,
                kucuk_tansiyon=82,
                agri_seviyesi=6,
                gogus_agrisi=False,
                tahlil_sonuclari={"troponin": 0.03, "wbc": 16400, "ckmb": 10},
                bulundugu_konum="ACIL_GIRIS",
            ),
            Hasta(
                hasta_id="AT-103",
                ad_soyad="Emirhan Çetinkaya",
                yas=26,
                ates=36.7,
                nabiz=76,
                buyuk_tansiyon=118,
                kucuk_tansiyon=75,
                agri_seviyesi=2,
                gogus_agrisi=False,
                tahlil_sonuclari={"troponin": 0.01, "wbc": 7200, "ckmb": 8},
                bulundugu_konum="ACIL_GIRIS",
            ),
        ]


def arayuzu_baslat(koordinator=None, test_vakalari=None):
    pencere = tk.Tk()
    HastaneArayuzu(pencere, koordinator=koordinator, test_vakalari=test_vakalari)
    pencere.mainloop()


if __name__ == "__main__":
    arayuzu_baslat()
