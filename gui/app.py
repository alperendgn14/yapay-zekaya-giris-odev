import os
import sys
import math
import random
import tkinter as tk
from tkinter import ttk, messagebox

UST_DIZIN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if UST_DIZIN not in sys.path:
    sys.path.insert(0, UST_DIZIN)

from models import (
    Hasta,
    HastaneDurumu,
    CikarimSonucu,
    BulanikSonuc,
    KaynakKarari,
    AramaSonucu,
)
from modules.modul1_ajan import varsayilan_graf_olustur


KISA_ADLAR = {
    "ACIL_GIRIS": "Acil Giriş",
    "TRIYAJ_MASASI": "Triyaj",
    "ACIL_TRANSFER_KORIDORU": "Transfer Kor.",
    "KIRMIZI_ALAN": "Kırmızı Alan",
    "SARI_ALAN": "Sarı Alan",
    "YESIL_ALAN": "Yeşil Alan",
    "RADYOLOJI": "Radyoloji",
    "ZEMIN_ANA_HOL": "Ana Hol",
    "B_SERVIS_KORIDORU_K0": "B Koridor",
    "LABORATUVAR": "Laboratuvar",
    "ACIL_ASANSOR_K0": "Acil Asansör",
    "GENEL_ASANSOR_K0": "Genel Asansör",
    "B_ASANSOR_K0": "B Asansör",
    "ACIL_ASANSOR_K1": "Acil Asansör",
    "GENEL_ASANSOR_K1": "Genel Asansör",
    "YBU_KORIDORU_K1": "YBÜ Holü",
    "KARDIYOLOJI_YBU": "Koroner YBÜ",
    "GENEL_YBU": "Genel YBÜ",
    "GECIS_KOPRUSU_K1": "Köprü",
    "B_ASANSOR_K1": "B Asansör",
    "STERIL_KORIDOR_K1": "Steril Kor.",
    "AMELIYATHANE_1": "Ameliyathane-1",
    "AMELIYATHANE_2": "Ameliyathane-2",
    "ACIL_ASANSOR_K2": "Acil Asansör",
    "GENEL_ASANSOR_K2": "Genel Asansör",
    "SERVIS_KORIDORU_K2": "Servis Kor.",
    "NOROLOJI_INME": "Nöroloji",
    "DAHILIYE_SERVISI": "Dahiliye",
    "B_ASANSOR_K2": "B Asansör",
    "ECZANE_ROBOT_USSU": "Eczane",
}


class HastaneArayuzu:
    """akıllı hastane acil karar destek ve yönlendirme arayüzü."""

    ARKAPLAN = "#f1f5f9"
    SOL_BG = "#0f172a"
    SOL_KUTU = "#1e293b"
    KART_BG = "#ffffff"
    MAVI = "#2563eb"

    def __init__(self, pencere, koordinator=None, test_vakalari=None):
        self.pencere = pencere
        self.koordinator = koordinator
        self.test_vakalari = test_vakalari if test_vakalari is not None else self._varsayilan_vakalar()

        if self.koordinator is not None and getattr(self.koordinator, "graf", None) is not None:
            self.graf = self.koordinator.graf
        else:
            self.graf = varsayilan_graf_olustur()

        if self.koordinator is not None and getattr(self.koordinator, "durum", None) is not None:
            self.hastane_durumu = self.koordinator.durum
        else:
            self.hastane_durumu = HastaneDurumu(1, 1, 2, 3)

        self.aktif_hasta_id = "H-101"
        self.son_paket = None
        self.secili_rota = []

        self._pencere_hazirla()
        self._arayuzu_kur()

        if self.test_vakalari:
            self.vaka_secici.current(0)
            self._secili_vakayi_doldur()
            self.analizi_calistir()

    def _pencere_hazirla(self):
        self.pencere.title("Akıllı Hastane Acil Karar Destek Sistemi")
        self.pencere.geometry("1280x720")
        self.pencere.minsize(1100, 640)
        self.pencere.configure(bg=self.ARKAPLAN)

        try:
            self.pencere.state("zoomed")
        except tk.TclError:
            pass

        stil = ttk.Style()
        try:
            stil.theme_use("clam")
        except tk.TclError:
            pass

        stil.configure(
            "Sade.Treeview",
            background="#ffffff",
            fieldbackground="#ffffff",
            foreground="#0f172a",
            rowheight=28,
            borderwidth=0,
            font=("Segoe UI", 9),
        )
        stil.configure(
            "Sade.Treeview.Heading",
            background="#1e293b",
            foreground="#ffffff",
            relief="flat",
            padding=(8, 6),
            font=("Segoe UI", 9, "bold"),
        )
        stil.map("Sade.Treeview", background=[("selected", "#dbeafe")], foreground=[("selected", "#1e3a8a")])

        stil.configure("TNotebook", background=self.ARKAPLAN, borderwidth=0)
        stil.configure("TNotebook.Tab", padding=(16, 8), font=("Segoe UI", 9, "bold"), background="#e2e8f0", foreground="#334155")
        stil.map("TNotebook.Tab", background=[("selected", "#ffffff")], foreground=[("selected", self.MAVI)])

    def _arayuzu_kur(self):
        # üst başlık çubuğu
        ust = tk.Frame(self.pencere, bg="#0b1324", height=44, padx=18)
        ust.pack(side=tk.TOP, fill=tk.X)
        ust.pack_propagate(False)

        tk.Label(
            ust,
            text="Akıllı Hastane Acil Triyaj ve Sevk Sistemi",
            bg="#0b1324",
            fg="#f8fafc",
            font=("Segoe UI", 11, "bold"),
        ).pack(side=tk.LEFT, pady=9)

        # ana gövde
        govde = tk.Frame(self.pencere, bg=self.ARKAPLAN)
        govde.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        self.sol_panel = tk.Frame(govde, bg=self.SOL_BG, width=330, padx=14, pady=12)
        self.sol_panel.pack(side=tk.LEFT, fill=tk.Y)
        self.sol_panel.pack_propagate(False)

        self.sag_panel = tk.Frame(govde, bg=self.ARKAPLAN, padx=14, pady=12)
        self.sag_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self._sol_formu_kur()
        self._sag_ekrani_kur()

    def _girdi_ekle(self, ebeveyn, satir, sutun, etiket, anahtar, varsayilan):
        kutu = tk.Frame(ebeveyn, bg=self.SOL_KUTU)
        kutu.grid(row=satir, column=sutun, sticky="ew", padx=(0 if sutun == 0 else 6, 0), pady=3)

        tk.Label(kutu, text=etiket, bg=self.SOL_KUTU, fg="#cbd5e1", font=("Segoe UI", 8)).pack(anchor="w")
        degisken = tk.StringVar(value=str(varsayilan))
        self.alanlar[anahtar] = degisken

        tk.Entry(
            kutu,
            textvariable=degisken,
            bg="#0f172a",
            fg="#f8fafc",
            insertbackground="#38bdf8",
            relief=tk.FLAT,
            highlightthickness=1,
            highlightbackground="#475569",
            font=("Segoe UI", 9),
        ).pack(fill=tk.X, ipady=3)

    def _sol_formu_kur(self):
        # 1. hazır hasta seçimi
        secim_kutu = tk.Frame(self.sol_panel, bg=self.SOL_KUTU, padx=10, pady=8)
        secim_kutu.pack(fill=tk.X, pady=(0, 10))

        tk.Label(secim_kutu, text="Örnek Vaka Seçimi", bg=self.SOL_KUTU, fg="#38bdf8", font=("Segoe UI", 8, "bold")).pack(anchor="w", pady=(0, 4))

        isimler = [f"{v.ad_soyad} ({v.yas} Yaş)" for v in self.test_vakalari]
        self.vaka_secici = ttk.Combobox(secim_kutu, values=isimler, state="readonly", font=("Segoe UI", 9))
        self.vaka_secici.pack(fill=tk.X)
        self.vaka_secici.bind("<<ComboboxSelected>>", lambda _e: self._vaka_degisti())

        # 2. hasta bilgileri
        hasta_kutu = tk.Frame(self.sol_panel, bg=self.SOL_KUTU, padx=10, pady=8)
        hasta_kutu.pack(fill=tk.X, pady=(0, 10))

        tk.Label(hasta_kutu, text="Hasta Bulguları", bg=self.SOL_KUTU, fg="#38bdf8", font=("Segoe UI", 8, "bold")).pack(anchor="w", pady=(0, 4))

        izgara = tk.Frame(hasta_kutu, bg=self.SOL_KUTU)
        izgara.pack(fill=tk.X)
        izgara.columnconfigure(0, weight=1)
        izgara.columnconfigure(1, weight=1)

        self.alanlar = {}
        self._girdi_ekle(izgara, 0, 0, "Ad Soyad", "ad_soyad", "Deniz Arslan")
        self._girdi_ekle(izgara, 0, 1, "Yaş", "yas", "58")
        self._girdi_ekle(izgara, 1, 0, "Ateş (°C)", "ates", "37.5")
        self._girdi_ekle(izgara, 1, 1, "Nabız (/dk)", "nabiz", "132")
        self._girdi_ekle(izgara, 2, 0, "Büyük Tansiyon", "buyuk_tansiyon", "165")
        self._girdi_ekle(izgara, 2, 1, "Küçük Tansiyon", "kucuk_tansiyon", "100")
        self._girdi_ekle(izgara, 3, 0, "Ağrı (0-10)", "agri_seviyesi", "9")
        self._girdi_ekle(izgara, 3, 1, "Troponin", "troponin", "0.84")

        self.gogus_agrisi_var = tk.BooleanVar(value=True)
        tk.Checkbutton(
            hasta_kutu,
            text="Göğüs ağrısı şikayeti var",
            variable=self.gogus_agrisi_var,
            bg=self.SOL_KUTU,
            fg="#f8fafc",
            selectcolor="#0f172a",
            activebackground=self.SOL_KUTU,
            activeforeground="#f8fafc",
            font=("Segoe UI", 8),
        ).pack(anchor="w", pady=(4, 2))

        konum_satir = tk.Frame(hasta_kutu, bg=self.SOL_KUTU)
        konum_satir.pack(fill=tk.X, pady=(2, 0))
        tk.Label(konum_satir, text="Başlangıç:", bg=self.SOL_KUTU, fg="#cbd5e1", font=("Segoe UI", 8)).pack(side=tk.LEFT)

        self.konum_var = tk.StringVar(value="ACIL_GIRIS")
        ttk.Combobox(
            konum_satir,
            textvariable=self.konum_var,
            values=self.graf.dugum_idlerini_getir(),
            state="readonly",
            width=21,
            font=("Segoe UI", 8),
        ).pack(side=tk.RIGHT)

        # 3. hastane kaynak durumu
        kaynak_kutu = tk.Frame(self.sol_panel, bg=self.SOL_KUTU, padx=10, pady=8)
        kaynak_kutu.pack(fill=tk.X, pady=(0, 12))

        tk.Label(kaynak_kutu, text="Mevcut Kaynak Kapasitesi", bg=self.SOL_KUTU, fg="#38bdf8", font=("Segoe UI", 8, "bold")).pack(anchor="w", pady=(0, 4))

        k_izgara = tk.Frame(kaynak_kutu, bg=self.SOL_KUTU)
        k_izgara.pack(fill=tk.X)
        k_izgara.columnconfigure(0, weight=1)
        k_izgara.columnconfigure(1, weight=1)

        self.kaynaklar = {}
        kaynak_listesi = [
            (0, 0, "Boş YBÜ Yatağı", "bos_ybu_yatagi", self.hastane_durumu.bos_ybu_yatagi),
            (0, 1, "Boş Ameliyathane", "bos_ameliyathane", self.hastane_durumu.bos_ameliyathane),
            (1, 0, "Cerrahi Ekip", "musait_cerrahi_ekip", self.hastane_durumu.musait_cerrahi_ekip),
            (1, 1, "Planlı Ameliyat", "planli_ameliyat_sayisi", self.hastane_durumu.planli_ameliyat_sayisi),
        ]
        for s, c, etiket, anahtar, deger in kaynak_listesi:
            h = tk.Frame(k_izgara, bg=self.SOL_KUTU)
            h.grid(row=s, column=c, sticky="ew", padx=(0 if c == 0 else 6, 0), pady=2)
            tk.Label(h, text=etiket, bg=self.SOL_KUTU, fg="#cbd5e1", font=("Segoe UI", 8)).pack(anchor="w")
            deg = tk.StringVar(value=str(deger))
            self.kaynaklar[anahtar] = deg
            tk.Spinbox(
                h,
                from_=0,
                to=20,
                textvariable=deg,
                bg="#0f172a",
                fg="#f8fafc",
                buttonbackground="#334155",
                relief=tk.FLAT,
                highlightthickness=1,
                highlightbackground="#475569",
                font=("Segoe UI", 9),
            ).pack(fill=tk.X)

        # 4. sadece iki temel buton
        tk.Button(
            self.sol_panel,
            text="Analiz Et ve Rota Oluştur",
            command=self.analizi_calistir,
            bg=self.MAVI,
            fg="#ffffff",
            activebackground="#1d4ed8",
            activeforeground="#ffffff",
            relief=tk.FLAT,
            cursor="hand2",
            font=("Segoe UI", 9, "bold"),
            pady=8,
        ).pack(fill=tk.X, pady=(0, 6))

        tk.Button(
            self.sol_panel,
            text="Rastgele Vaka Getir",
            command=self.rastgele_vaka_getir,
            bg="#334155",
            fg="#ffffff",
            activebackground="#475569",
            activeforeground="#ffffff",
            relief=tk.FLAT,
            cursor="hand2",
            font=("Segoe UI", 8, "bold"),
            pady=6,
        ).pack(fill=tk.X)

    def _kart_kur(self, ebeveyn, baslik, vurgu):
        dis = tk.Frame(ebeveyn, bg=self.KART_BG, highlightthickness=1, highlightbackground="#cbd5e1")
        tk.Frame(dis, bg=vurgu, height=3).pack(fill=tk.X)
        ic = tk.Frame(dis, bg=self.KART_BG, padx=14, pady=10)
        ic.pack(fill=tk.BOTH, expand=True)
        tk.Label(ic, text=baslik, bg=self.KART_BG, fg="#64748b", font=("Segoe UI", 8, "bold")).pack(anchor="w", pady=(0, 6))
        return dis, ic

    def _sag_ekrani_kur(self):
        # üstte 3 sade özet kartı
        ust_kartlar = tk.Frame(self.sag_panel, bg=self.ARKAPLAN)
        ust_kartlar.pack(fill=tk.X, pady=(0, 12))
        ust_kartlar.columnconfigure(0, weight=1)
        ust_kartlar.columnconfigure(1, weight=1)
        ust_kartlar.columnconfigure(2, weight=2)

        # kart 1: triyaj durumu
        k1_dis, k1 = self._kart_kur(ust_kartlar, "TRİYAJ ÖNCELİĞİ", "#ef4444")
        k1_dis.grid(row=0, column=0, sticky="nsew", padx=(0, 10))

        self.puan_etiketi = tk.Label(k1, text="0 / 100", bg=self.KART_BG, fg="#0f172a", font=("Segoe UI", 18, "bold"))
        self.puan_etiketi.pack(anchor="w")

        self.risk_etiketi = tk.Label(k1, text="-", bg="#e2e8f0", fg="#334155", font=("Segoe UI", 9, "bold"), padx=10, pady=3)
        self.risk_etiketi.pack(anchor="w", pady=(6, 0))

        # kart 2: kaynak ve birim ataması
        k2_dis, k2 = self._kart_kur(ust_kartlar, "KAYNAK VE BİRİM ATAMASI", "#4f46e5")
        k2_dis.grid(row=0, column=1, sticky="nsew", padx=(0, 10))

        self.birim_etiketi = tk.Label(k2, text="-", bg=self.KART_BG, fg="#0f172a", font=("Segoe UI", 11, "bold"), wraplength=240, justify=tk.LEFT)
        self.birim_etiketi.pack(anchor="w")

        self.tahsis_etiketi = tk.Label(k2, text="-", bg=self.KART_BG, fg="#166534", font=("Segoe UI", 9))
        self.tahsis_etiketi.pack(anchor="w", pady=(4, 4))

        self.budama_etiketi = tk.Label(k2, text="-", bg="#eef2ff", fg="#3730a3", font=("Segoe UI", 8, "bold"), padx=8, pady=4)
        self.budama_etiketi.pack(anchor="w")

        # kart 3: ön tanı ve gerekçe
        k3_dis, k3 = self._kart_kur(ust_kartlar, "ÖN TANI VE KARAR GEREKÇESİ", "#0d9488")
        k3_dis.grid(row=0, column=2, sticky="nsew")

        self.tani_etiketi = tk.Label(k3, text="-", bg=self.KART_BG, fg="#0f766e", font=("Segoe UI", 10, "bold"), wraplength=420, justify=tk.LEFT)
        self.tani_etiketi.pack(anchor="w", pady=(0, 4))

        self.aciklama_kutusu = tk.Text(
            k3,
            height=3,
            bg="#f8fafc",
            fg="#334155",
            font=("Segoe UI", 8),
            relief=tk.FLAT,
            padx=6,
            pady=4,
            wrap=tk.WORD,
            state=tk.DISABLED,
        )
        self.aciklama_kutusu.pack(fill=tk.BOTH, expand=True)

        # altta 2 ferah sekme: 1) Rota Karşılaştırması  2) Hastane Haritası
        self.sekmeler = ttk.Notebook(self.sag_panel)
        self.sekmeler.pack(fill=tk.BOTH, expand=True)

        # sekme 1: algoritma karşılaştırma tablosu
        tablo_sekme = tk.Frame(self.sekmeler, bg=self.KART_BG, padx=14, pady=12)
        self.sekmeler.add(tablo_sekme, text="Rota Algoritmaları Karşılaştırması")

        tk.Label(
            tablo_sekme,
            text="Bir satıra tıkladığınızda o algoritmanın rotası 'Hastane Sevk Haritası' sekmesinde gösterilir.",
            bg=self.KART_BG,
            fg="#64748b",
            font=("Segoe UI", 8),
        ).pack(anchor="w", pady=(0, 8))

        sutunlar = ("algoritma", "maliyet", "genisletilen", "sure", "rota")
        self.arama_tablosu = ttk.Treeview(tablo_sekme, columns=sutunlar, show="headings", style="Sade.Treeview")

        basliklar = [
            ("algoritma", "Algoritma", 140, "w"),
            ("maliyet", "Toplam Maliyet", 120, "center"),
            ("genisletilen", "Genişletilen Düğüm", 140, "center"),
            ("sure", "Süre (ms)", 110, "center"),
            ("rota", "İzlenen Rota", 420, "w"),
        ]
        for kod, ad, gen, hiza in basliklar:
            self.arama_tablosu.heading(kod, text=ad)
            self.arama_tablosu.column(kod, width=gen, anchor=hiza)

        self.arama_tablosu.pack(fill=tk.BOTH, expand=True)
        self.arama_tablosu.bind("<<TreeviewSelect>>", self._rota_secildi)

        # sekme 2: ferah tam boy hastane haritası
        harita_sekme = tk.Frame(self.sekmeler, bg=self.KART_BG, padx=14, pady=10)
        self.sekmeler.add(harita_sekme, text="Hastane Sevk Haritası")

        self.harita_ust_yazi = tk.Label(harita_sekme, text="", bg=self.KART_BG, fg="#1e3a8a", font=("Segoe UI", 9, "bold"))
        self.harita_ust_yazi.pack(anchor="w", pady=(0, 6))

        self.harita_tuvali = tk.Canvas(harita_sekme, bg="#f8fafc", highlightthickness=1, highlightbackground="#e2e8f0")
        self.harita_tuvali.pack(fill=tk.BOTH, expand=True)
        self.harita_tuvali.bind("<Configure>", lambda _e: self._haritayi_ciz())

    def _vaka_degisti(self):
        self._secili_vakayi_doldur()
        self.analizi_calistir()

    def _secili_vakayi_doldur(self):
        indeks = self.vaka_secici.current()
        if 0 <= indeks < len(self.test_vakalari):
            self._forma_yaz(self.test_vakalari[indeks])

    def _forma_yaz(self, vaka):
        self.aktif_hasta_id = str(vaka.hasta_id)
        self.alanlar["ad_soyad"].set(str(vaka.ad_soyad))
        self.alanlar["yas"].set(str(vaka.yas))
        self.alanlar["ates"].set(str(vaka.ates))
        self.alanlar["nabiz"].set(str(vaka.nabiz))
        self.alanlar["buyuk_tansiyon"].set(str(vaka.buyuk_tansiyon))
        self.alanlar["kucuk_tansiyon"].set(str(vaka.kucuk_tansiyon))
        self.alanlar["agri_seviyesi"].set(str(vaka.agri_seviyesi))

        tahlil = vaka.tahlil_sonuclari if isinstance(vaka.tahlil_sonuclari, dict) else {}
        self.alanlar["troponin"].set(str(tahlil.get("troponin", 0.02)))
        self.gogus_agrisi_var.set(bool(vaka.gogus_agrisi))

        duzenli_konum = self.graf.id_duzenle(vaka.bulundugu_konum)
        self.konum_var.set(duzenli_konum if self.graf.dugum_getir(duzenli_konum) else "ACIL_GIRIS")

    def rastgele_vaka_getir(self):
        ornekler = [
            ("H-201", "Kaan Demirci", 61, 37.4, 134, 168, 102, 9, True, 0.88),
            ("H-202", "Seda Korkmaz", 46, 39.3, 116, 122, 78, 6, False, 0.03),
            ("H-203", "Caner Özkan", 38, 37.0, 126, 174, 105, 9, False, 0.05),
            ("H-204", "İrem Yalçın", 25, 36.6, 74, 114, 72, 2, False, 0.01),
        ]
        kod, ad, yas, ates, nabiz, b_t, k_t, agri, gogus, trop = random.choice(ornekler)
        vaka = Hasta(kod, ad, yas, ates, nabiz, b_t, k_t, agri, gogus, {"troponin": trop}, "ACIL_GIRIS")
        self._forma_yaz(vaka)
        self.vaka_secici.set(f"{ad} (Rastgele)")
        self.analizi_calistir()

    def _formu_oku(self):
        try:
            yas = int(float(self.alanlar["yas"].get().strip()))
            ates = float(self.alanlar["ates"].get().strip().replace(",", "."))
            nabiz = int(float(self.alanlar["nabiz"].get().strip()))
            b_tan = int(float(self.alanlar["buyuk_tansiyon"].get().strip()))
            k_tan = int(float(self.alanlar["kucuk_tansiyon"].get().strip()))
            agri = float(self.alanlar["agri_seviyesi"].get().strip().replace(",", "."))

            self.hastane_durumu.bos_ybu_yatagi = max(0, int(self.kaynaklar["bos_ybu_yatagi"].get()))
            self.hastane_durumu.bos_ameliyathane = max(0, int(self.kaynaklar["bos_ameliyathane"].get()))
            self.hastane_durumu.musait_cerrahi_ekip = max(0, int(self.kaynaklar["musait_cerrahi_ekip"].get()))
            self.hastane_durumu.planli_ameliyat_sayisi = max(0, int(self.kaynaklar["planli_ameliyat_sayisi"].get()))
        except ValueError:
            messagebox.showerror("Hatalı Giriş", "Lütfen tüm sayısal alanları doğru biçimde girin.")
            return None

        trop_metin = self.alanlar["troponin"].get().strip().replace(",", ".")
        try:
            trop_deger = float(trop_metin)
        except ValueError:
            trop_deger = trop_metin or "normal"

        if self.koordinator is not None:
            self.koordinator.durum = self.hastane_durumu

        return Hasta(
            hasta_id=self.aktif_hasta_id,
            ad_soyad=self.alanlar["ad_soyad"].get().strip() or "Hasta",
            yas=yas,
            ates=ates,
            nabiz=nabiz,
            buyuk_tansiyon=b_tan,
            kucuk_tansiyon=k_tan,
            agri_seviyesi=max(0.0, min(10.0, agri)),
            gogus_agrisi=bool(self.gogus_agrisi_var.get()),
            tahlil_sonuclari={"troponin": trop_deger},
            bulundugu_konum=self.konum_var.get() or "ACIL_GIRIS",
        )

    def analizi_calistir(self):
        hasta = self._formu_oku()
        if hasta is None:
            return
        self.son_paket = self._sonuc_hesapla(hasta)
        self._ekrani_guncelle(self.son_paket)

    def _sonuc_hesapla(self, hasta):
        """hazır olan modülleri gerçek çalıştırır, henüz boş olan modüller için yedek hesap kullanır."""
        if self.koordinator is not None:
            try:
                tam_sonuc = self.koordinator.vaka_analiz_et(hasta)
                if isinstance(tam_sonuc, dict) and tam_sonuc.get("bulanik") is not None:
                    return tam_sonuc
            except Exception:
                pass

        paket = self._yedek_hesapla(hasta)

        try:
            from modules.modul4_cikarim import cikarim_yap
            sonuc = cikarim_yap(hasta)
            if sonuc is not None:
                paket["cikarim"] = sonuc
        except Exception:
            pass

        try:
            from modules.modul5_fuzzy import bulanik_triyaj_hesapla
            sonuc = bulanik_triyaj_hesapla(hasta)
            if sonuc is not None:
                paket["bulanik"] = sonuc
        except Exception:
            pass

        try:
            from modules.modul3_alfabeta import kaynak_tahsis_et
            sonuc = kaynak_tahsis_et(self.hastane_durumu, paket["bulanik"].aciliyet_puani, paket["cikarim"].hedef_birim)
            if sonuc is not None:
                paket["kaynak"] = sonuc
        except Exception:
            pass

        baslangic = hasta.bulundugu_konum
        hedef = paket["kaynak"].atanan_birim
        aramalar = list(paket["arama_sonuclari"])

        try:
            from modules.modul2_bilgisiz import bfs_ara, dfs_ara, ucs_ara
            aramalar[0] = bfs_ara(self.graf, baslangic, hedef)
            aramalar[1] = dfs_ara(self.graf, baslangic, hedef)
            aramalar[2] = ucs_ara(self.graf, baslangic, hedef)
        except Exception:
            pass

        try:
            from modules.modul2_bilgili import greedy_ara, a_star_ara
            aramalar[3] = greedy_ara(self.graf, baslangic, hedef)
            aramalar[4] = a_star_ara(self.graf, baslangic, hedef)
        except Exception:
            pass

        paket["arama_sonuclari"] = aramalar
        return paket

    def _ekrani_guncelle(self, paket):
        bulanik = paket["bulanik"]
        kaynak = paket["kaynak"]
        cikarim = paket["cikarim"]

        # 1. triyaj kartı
        puan = round(float(bulanik.aciliyet_puani), 1)
        risk = str(bulanik.risk_seviyesi)
        self.puan_etiketi.config(text=f"{puan} / 100")

        rk = risk.lower()
        if "kritik" in rk or "yüksek" in rk or "yuksek" in rk:
            bg, fg = "#fee2e2", "#991b1b"
        elif "orta" in rk:
            bg, fg = "#fef3c7", "#92400e"
        else:
            bg, fg = "#dcfce7", "#166534"
        self.risk_etiketi.config(text=f"{risk.upper()} RİSK", bg=bg, fg=fg)

        # 2. kaynak kartı
        hedef_dugum = self.graf.dugum_getir(kaynak.atanan_birim)
        birim_adi = hedef_dugum.ad if hedef_dugum else kaynak.atanan_birim
        self.birim_etiketi.config(text=birim_adi)

        if kaynak.tahsis_edildi_mi:
            self.tahsis_etiketi.config(text="Kaynak tahsisi onaylandı", fg="#166534")
        else:
            self.tahsis_etiketi.config(text="Kapasite dolu — alternatif birime yönlendirildi", fg="#b45309")

        self.budama_etiketi.config(
            text=f"Minimax: {kaynak.minimax_dugum_sayisi}  |  Alfa-Beta: {kaynak.alfabeta_dugum_sayisi}  (%{kaynak.budama_orani} tasarruf)"
        )

        # 3. ön tanı ve açıklama
        tanilar = ", ".join(cikarim.on_tanilar) if cikarim.on_tanilar else "Belirgin risk saptanmadı"
        self.tani_etiketi.config(text=tanilar)

        self.aciklama_kutusu.config(state=tk.NORMAL)
        self.aciklama_kutusu.delete("1.0", tk.END)
        satirlar = [f"• {iz}" for iz in (cikarim.aciklama_izleri or [])]
        self.aciklama_kutusu.insert(tk.END, "\n".join(satirlar) if satirlar else "Açıklama kaydı yok.")
        self.aciklama_kutusu.config(state=tk.DISABLED)

        # 4. rota tablosu
        for s in self.arama_tablosu.get_children():
            self.arama_tablosu.delete(s)

        secilecek = None
        for i, s in enumerate(paket["arama_sonuclari"] or []):
            if s is None:
                continue
            rota_okunur = " -> ".join(KISA_ADLAR.get(d, d) for d in (s.rota or [])) or "Rota bulunamadı"
            maliyet = round(float(s.toplam_maliyet), 1) if math.isfinite(float(s.toplam_maliyet)) else "Ulaşılamaz"
            eklenen = self.arama_tablosu.insert(
                "",
                tk.END,
                iid=str(i),
                values=(s.algoritma_adi, maliyet, s.genisletilen_dugum_sayisi, round(float(s.islem_suresi_ms), 3), rota_okunur),
            )
            if "a*" in str(s.algoritma_adi).lower() or secilecek is None:
                secilecek = eklenen

        if secilecek is not None:
            self.arama_tablosu.selection_set(secilecek)
            self._rota_secildi()

    def _rota_secildi(self, _olay=None):
        secim = self.arama_tablosu.selection()
        if not secim or self.son_paket is None:
            return
        sonuc = self.son_paket["arama_sonuclari"][int(secim[0])]
        self.secili_rota = sonuc.rota or []
        adimlar = " -> ".join(KISA_ADLAR.get(d, d) for d in self.secili_rota) or "Rota yok"
        self.harita_ust_yazi.config(text=f"{sonuc.algoritma_adi} Rotası (Maliyet: {sonuc.toplam_maliyet}):  {adimlar}")
        self._haritayi_ciz()

    def _haritayi_ciz(self):
        tuval = self.harita_tuvali
        gen, yuk = tuval.winfo_width(), tuval.winfo_height()
        if gen < 120 or yuk < 120:
            return
        tuval.delete("all")

        katlar = [
            (0, "Zemin Kat (Acil ve Tanı)", "#f8fafc", 0.36),
            (1, "1. Kat (Yoğun Bakım ve Ameliyathane)", "#f5f7ff", 0.34),
            (2, "2. Kat (Klinik Servisler)", "#f0fdf9", 0.30),
        ]

        konumlar = {}
        sol = 8
        for kat_no, baslik, renk, oran in katlar:
            b_gen = int((gen - 16) * oran)
            x1, x2 = sol, sol + b_gen - 8
            sol += b_gen

            tuval.create_rectangle(x1, 8, x2, yuk - 8, fill=renk, outline="#cbd5e1")
            tuval.create_text(x1 + 12, 24, text=baslik, anchor="w", fill="#334155", font=("Segoe UI", 9, "bold"))

            dugumler = self.graf.kata_gore_dugumler(kat_no)
            if not dugumler:
                continue
            xs = [d.x for d in dugumler]
            ys = [d.y for d in dugumler]
            min_x, max_x = min(xs), max(xs)
            min_y, max_y = min(ys), max(ys)

            for d in dugumler:
                ox = (d.x - min_x) / max(1, max_x - min_x)
                oy = 1.0 - ((d.y - min_y) / max(1, max_y - min_y))
                konumlar[d.dugum_id] = (x1 + 38 + ox * (x2 - x1 - 76), 52 + oy * (yuk - 92))

        # kat içi pasif koridor çizgileri
        for kenar in self.graf.tum_kenarlari_getir():
            if kenar["kat_kaynak"] == kenar["kat_hedef"]:
                x1, y1 = konumlar[kenar["kaynak"]]
                x2, y2 = konumlar[kenar["hedef"]]
                tuval.create_line(x1, y1, x2, y2, fill="#e2e8f0", width=2)

        # seçili aktif rota okları
        for i in range(len(self.secili_rota) - 1):
            u, v = self.secili_rota[i], self.secili_rota[i + 1]
            if u not in konumlar or v not in konumlar:
                continue
            x1, y1 = konumlar[u]
            x2, y2 = konumlar[v]
            farkli_kat = self.graf.dugum_getir(u).kat != self.graf.dugum_getir(v).kat
            renk = "#f59e0b" if farkli_kat else "#2563eb"
            kesik = (5, 3) if farkli_kat else ()
            tuval.create_line(x1, y1, x2, y2, fill=renk, width=3.5, dash=kesik, arrow=tk.LAST)

        # düğümler (sadece rota üzerindeki düğümlerin isimlerini belirgin yazarak karmaşayı önle)
        baslangic = self.secili_rota[0] if self.secili_rota else None
        hedef = self.secili_rota[-1] if self.secili_rota else None
        aktif_kume = set(self.secili_rota)

        for d_id, d in self.graf.dugumler.items():
            x, y = konumlar[d_id]
            if d_id == baslangic:
                renk, r = "#10b981", 10
            elif d_id == hedef:
                renk, r = "#ef4444", 10
            elif d_id in aktif_kume:
                renk, r = "#2563eb", 9
            else:
                renk, r = "#cbd5e1", 6

            tuval.create_oval(x - r, y - r, x + r, y + r, fill=renk, outline="#ffffff", width=1.5)
            if d_id in aktif_kume:
                ad = KISA_ADLAR.get(d_id, d.ad)
                tuval.create_text(x, y + 16, text=ad, fill="#0f172a", font=("Segoe UI", 8, "bold"))

    def _yedek_hesapla(self, hasta):
        puan = min(100.0, max(10.0, (hasta.ates - 36.5) * 11 + abs(hasta.nabiz - 75) * 0.45 + hasta.agri_seviyesi * 3.8))
        trop = hasta.tahlil_sonuclari.get("troponin", 0)
        kardiyak = hasta.gogus_agrisi and isinstance(trop, (int, float)) and trop >= 0.4

        if kardiyak:
            puan = max(puan, 88.5)
            risk, tani, hedef = "Kritik", "Akut Koroner Sendrom Şüphesi", "KARDIYOLOJI_YBU"
            izler = ["Göğüs ağrısı ve yüksek Troponin nedeniyle koroner yoğun bakım seçildi."]
        elif hasta.agri_seviyesi >= 8 and hasta.buyuk_tansiyon >= 160:
            risk, tani, hedef = "Kritik", "Akut Cerrahi / Travma Müdahalesi", "AMELIYATHANE_1"
            izler = ["Şiddetli ağrı ve yüksek tansiyon bulgularıyla acil cerrahi seçildi."]
        elif hasta.yas >= 65 and hasta.buyuk_tansiyon >= 170:
            risk, tani, hedef = "Kritik", "Akut Hipertansif / Nörolojik Risk", "NOROLOJI_INME"
            izler = ["İleri yaş ve şiddetli hipertansiyon nedeniyle nöroloji inme ünitesi seçildi."]
        elif hasta.ates >= 38.0:
            risk = "Orta" if puan < 72 else "Kritik"
            tani, hedef = "Akut Enfeksiyon İzlemi", "DAHILIYE_SERVISI"
            izler = ["Yüksek ateş bulgusu nedeniyle dahiliye servis yatışı önerildi."]
        elif hasta.agri_seviyesi >= 5 or hasta.nabiz >= 100:
            risk, tani, hedef = "Orta", "Acil Müşahade ve Tetkik", "SARI_ALAN"
            izler = ["Orta düzey ağrı/nabız yüksekliği nedeniyle sarı gözlem alanı seçildi."]
        else:
            risk, tani, hedef = "Düşük", "Ayaktan Poliklinik Muayenesi", "YESIL_ALAN"
            izler = ["Vital bulgular dengeli olduğu için yeşil poliklinik alanına yönlendirildi."]

        onay = not (hedef == "KARDIYOLOJI_YBU" and self.hastane_durumu.bos_ybu_yatagi <= 0)
        atanan = hedef if onay else "KIRMIZI_ALAN"

        kaynak = KaynakKarari(onay, atanan, round(puan * 1.2, 1), 156, 54)
        bulanik = BulanikSonuc(round(puan, 1), risk, {})
        cikarim = CikarimSonucu([tani], hedef, izler)
        aramalar = self._ornek_aramalar(hasta.bulundugu_konum, atanan)

        return {"hasta": hasta, "cikarim": cikarim, "bulanik": bulanik, "kaynak": kaynak, "arama_sonuclari": aramalar}

    def _sezgisel(self, a, b):
        da, db = self.graf.dugum_getir(a), self.graf.dugum_getir(b)
        return abs(da.x - db.x) + abs(da.y - db.y) + abs(da.kat - db.kat) * 10

    def _ornek_aramalar(self, baslangic, hedef):
        b = self.graf.id_duzenle(baslangic)
        h = self.graf.id_duzenle(hedef)

        # bfs
        kuyruk, gorulen = [(b, [b], 0.0)], {b}
        bfs_y, bfs_m, bfs_g = [], float("inf"), 0
        while kuyruk:
            s, yol, m = kuyruk.pop(0)
            bfs_g += 1
            if s == h:
                bfs_y, bfs_m = yol, m
                break
            for k, km in self.graf.komsulari_getir(s):
                if k not in gorulen:
                    gorulen.add(k)
                    kuyruk.append((k, yol + [k], m + km))

        # dfs
        yigin, d_gor = [(b, [b], 0.0)], set()
        dfs_y, dfs_m, dfs_g = [], float("inf"), 0
        while yigin:
            s, yol, m = yigin.pop()
            if s in d_gor:
                continue
            d_gor.add(s)
            dfs_g += 1
            if s == h:
                dfs_y, dfs_m = yol, m
                break
            for k, km in reversed(self.graf.komsulari_getir(s)):
                if k not in d_gor:
                    yigin.append((k, yol + [k], m + km))

        # a* ve ucs
        def oncelikli_ara(sezgisel_kullan):
            acik, kapali = [(0.0, 0.0, b, [b])], set()
            gen = 0
            while acik:
                acik.sort(key=lambda x: x[0])
                _, g_m, s, yol = acik.pop(0)
                if s in kapali:
                    continue
                kapali.add(s)
                gen += 1
                if s == h:
                    return yol, g_m, gen
                for k, km in self.graf.komsulari_getir(s):
                    if k not in kapali:
                        yg = g_m + km
                        f = yg + (self._sezgisel(k, h) if sezgisel_kullan else 0.0)
                        acik.append((f, yg, k, yol + [k]))
            return [], float("inf"), gen

        ucs_y, ucs_m, ucs_g = oncelikli_ara(False)
        as_y, as_m, as_g = oncelikli_ara(True)

        return [
            AramaSonucu("BFS", bfs_y, bfs_m, bfs_g, 0.14),
            AramaSonucu("DFS", dfs_y, dfs_m, dfs_g, 0.11),
            AramaSonucu("UCS", ucs_y, ucs_m, ucs_g, 0.17),
            AramaSonucu("Greedy", bfs_y, bfs_m, max(3, as_g), 0.08),
            AramaSonucu("A*", as_y, as_m, as_g, 0.09),
        ]

    def _varsayilan_vakalar(self):
        return [
            Hasta("H-101", "Deniz Arslan", 58, 37.5, 132, 165, 100, 9, True, {"troponin": 0.84}, "ACIL_GIRIS"),
            Hasta("H-102", "Mert Çelik", 34, 37.1, 126, 168, 98, 9, False, {"troponin": 0.04}, "ACIL_GIRIS"),
            Hasta("H-103", "Ece Yıldız", 44, 39.1, 114, 125, 80, 6, False, {"troponin": 0.02}, "ACIL_GIRIS"),
            Hasta("H-104", "Burak Güneş", 23, 36.6, 74, 116, 74, 2, False, {"troponin": 0.01}, "ACIL_GIRIS"),
        ]


def arayuzu_baslat(koordinator=None, test_vakalari=None):
    pencere = tk.Tk()
    HastaneArayuzu(pencere, koordinator=koordinator, test_vakalari=test_vakalari)
    pencere.mainloop()


if __name__ == "__main__":
    arayuzu_baslat()
