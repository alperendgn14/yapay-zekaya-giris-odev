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
        self.secili_rota = []

        self._pencere_ayarla()
        self._ust_baslik_olustur()
        self._ana_govde_olustur()

        if self.test_vakalari:
            self.vaka_secici.current(0)
            self.secili_vakayi_yukle()
            self.analizi_calistir()

    def _pencere_ayarla(self):
        self.pencere.title("ISE 315 - Akıllı Hastane ve Otonom Acil Müdahale Sistemi")
        self.pencere.geometry("1380x840")
        self.pencere.minsize(1180, 740)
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
        stil.configure("Kalin.TLabel", background="#ffffff", foreground="#1b365d", font=("Segoe UI", 9, "bold"))
        stil.configure("Baslik.TLabel", background="#1b365d", foreground="#ffffff", font=("Segoe UI", 13, "bold"))
        stil.configure("AltBaslik.TLabel", background="#1b365d", foreground="#dbe4f0", font=("Segoe UI", 9))
        stil.configure("AnaButon.TButton", font=("Segoe UI", 10, "bold"), padding=6)
        stil.configure("Treeview.Heading", font=("Segoe UI", 9, "bold"))
        stil.configure("Treeview", rowheight=25, font=("Segoe UI", 9))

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
        self.sol_panel = ttk.Frame(govde, width=360)
        self.sol_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        self.sol_panel.pack_propagate(False)

        # sağ taraf: modül sonuçları, karşılaştırma tablosu ve hastane grafı
        self.sag_panel = ttk.Frame(govde)
        self.sag_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self._sol_form_olustur()
        self._sag_panelleri_olustur()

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

    def _sag_panelleri_olustur(self):
        # üst satır: modül 5 (fuzzy), modül 3 (minimax/alfabeta), modül 4 (kural tabanlı)
        ust_kartlar = ttk.Frame(self.sag_panel)
        ust_kartlar.pack(side=tk.TOP, fill=tk.X, pady=(0, 8))
        ust_kartlar.columnconfigure(0, weight=1)
        ust_kartlar.columnconfigure(1, weight=1)
        ust_kartlar.columnconfigure(2, weight=2)

        # kart 1: modül 5 - bulanık triyaj
        bulanik_kutu = ttk.LabelFrame(ust_kartlar, text="Modül 5: Bulanık Mantık (Fuzzy Triyaj)")
        bulanik_kutu.grid(row=0, column=0, sticky="nsew", padx=(0, 6))

        self.aciliyet_puan_etiketi = tk.Label(
            bulanik_kutu,
            text="Aciliyet Puanı: - / 100",
            bg="#ffffff",
            fg="#1b365d",
            font=("Segoe UI", 12, "bold"),
        )
        self.aciliyet_puan_etiketi.pack(anchor="w")

        self.risk_etiketi = tk.Label(
            bulanik_kutu,
            text="Risk Seviyesi: Bekleniyor",
            bg="#e5e7eb",
            fg="#1f2937",
            font=("Segoe UI", 9, "bold"),
            padx=8,
            pady=3,
        )
        self.risk_etiketi.pack(anchor="w", pady=(4, 6))

        self.aciliyet_cubugu = ttk.Progressbar(bulanik_kutu, orient=tk.HORIZONTAL, length=180, mode="determinate", maximum=100)
        self.aciliyet_cubugu.pack(fill=tk.X, pady=(0, 6))

        ttk.Label(bulanik_kutu, text="Üyelik Dereceleri:", style="Kalin.TLabel").pack(anchor="w")
        self.uyelik_metni = tk.Text(
            bulanik_kutu,
            height=4,
            width=26,
            font=("Consolas", 8),
            bg="#f8fafc",
            relief=tk.FLAT,
            wrap=tk.WORD,
            state=tk.DISABLED,
        )
        self.uyelik_metni.pack(fill=tk.BOTH, expand=True, pady=(2, 0))

        # kart 2: modül 3 - minimax ve alfa-beta kaynak tahsisi
        kaynak_sonuc_kutu = ttk.LabelFrame(ust_kartlar, text="Modül 3: Rekabetçi Kaynak Kararı")
        kaynak_sonuc_kutu.grid(row=0, column=1, sticky="nsew", padx=(0, 6))

        self.tahsis_durum_etiketi = tk.Label(
            kaynak_sonuc_kutu,
            text="Tahsis Durumu: -",
            bg="#ffffff",
            fg="#1b365d",
            font=("Segoe UI", 10, "bold"),
        )
        self.tahsis_durum_etiketi.pack(anchor="w", pady=(0, 4))

        self.atanan_birim_etiketi = ttk.Label(kaynak_sonuc_kutu, text="Atanan Hedef Birim: -")
        self.atanan_birim_etiketi.pack(anchor="w", pady=1)

        self.fayda_etiketi = ttk.Label(kaynak_sonuc_kutu, text="Statik Değerlendirme Skoru: -")
        self.fayda_etiketi.pack(anchor="w", pady=1)

        self.minimax_dugum_etiketi = ttk.Label(kaynak_sonuc_kutu, text="Minimax İncelenen Düğüm: -")
        self.minimax_dugum_etiketi.pack(anchor="w", pady=1)

        self.alfabeta_dugum_etiketi = ttk.Label(kaynak_sonuc_kutu, text="Alfa-Beta İncelenen Düğüm: -")
        self.alfabeta_dugum_etiketi.pack(anchor="w", pady=1)

        self.budama_etiketi = tk.Label(
            kaynak_sonuc_kutu,
            text="Budama Tasarrufu: -",
            bg="#eef6ff",
            fg="#1d4ed8",
            font=("Segoe UI", 9, "bold"),
            padx=6,
            pady=4,
        )
        self.budama_etiketi.pack(anchor="w", pady=(6, 0), fill=tk.X)

        # kart 3: modül 4 - kural tabanlı karar destek ve açıklama mekanizması
        cikarim_kutu = ttk.LabelFrame(ust_kartlar, text="Modül 4: Kural Tabanlı Ön Tanı ve Açıklama İzleri")
        cikarim_kutu.grid(row=0, column=2, sticky="nsew")

        self.on_tani_etiketi = ttk.Label(cikarim_kutu, text="Ön Tanılar: -", style="Kalin.TLabel", wraplength=420)
        self.on_tani_etiketi.pack(anchor="w")

        self.onerilen_birim_etiketi = ttk.Label(cikarim_kutu, text="Önerilen Klinik Birim: -")
        self.onerilen_birim_etiketi.pack(anchor="w", pady=(2, 4))

        ttk.Label(cikarim_kutu, text="Açıklama Mekanizması (Tetiklenen Kurallar):").pack(anchor="w")

        aciklama_cerceve = tk.Frame(cikarim_kutu, bg="#ffffff")
        aciklama_cerceve.pack(fill=tk.BOTH, expand=True, pady=(2, 0))

        self.aciklama_kutusu = tk.Text(
            aciklama_cerceve,
            height=5,
            font=("Segoe UI", 9),
            bg="#f8fafc",
            relief=tk.FLAT,
            wrap=tk.WORD,
            state=tk.DISABLED,
        )
        aciklama_kaydirma = ttk.Scrollbar(aciklama_cerceve, orient=tk.VERTICAL, command=self.aciklama_kutusu.yview)
        self.aciklama_kutusu.configure(yscrollcommand=aciklama_kaydirma.set)
        self.aciklama_kutusu.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        aciklama_kaydirma.pack(side=tk.RIGHT, fill=tk.Y)

        # orta bölüm: modül 2 - 5 arama algoritmasının karşılaştırma tablosu
        tablo_kutu = ttk.LabelFrame(
            self.sag_panel,
            text="Modül 2: Durum Uzayı Arama Algoritmaları Karşılaştırma Tablosu (Rota çizimi için satır seçin)",
        )
        tablo_kutu.pack(side=tk.TOP, fill=tk.X, pady=(0, 8))

        sutunlar = ("algoritma", "maliyet", "genisletilen", "sure", "adim", "rota")
        self.arama_tablosu = ttk.Treeview(tablo_kutu, columns=sutunlar, show="headings", height=5)

        self.arama_tablosu.heading("algoritma", text="Algoritma")
        self.arama_tablosu.heading("maliyet", text="Toplam Maliyet g(n)")
        self.arama_tablosu.heading("genisletilen", text="Genişletilen Düğüm")
        self.arama_tablosu.heading("sure", text="Süre (ms)")
        self.arama_tablosu.heading("adim", text="Düğüm Sayısı")
        self.arama_tablosu.heading("rota", text="Bulunan En Uygun Rota")

        self.arama_tablosu.column("algoritma", width=130, anchor="w")
        self.arama_tablosu.column("maliyet", width=130, anchor="center")
        self.arama_tablosu.column("genisletilen", width=130, anchor="center")
        self.arama_tablosu.column("sure", width=100, anchor="center")
        self.arama_tablosu.column("adim", width=100, anchor="center")
        self.arama_tablosu.column("rota", width=360, anchor="w")

        self.arama_tablosu.pack(fill=tk.X)
        self.arama_tablosu.bind("<<TreeviewSelect>>", self._tablodan_rota_secildi)

        # alt bölüm: harita alanı yer tutucusu (bir sonraki adımda canvas çizimi eklenecek)
        self.harita_kutu = ttk.LabelFrame(self.sag_panel, text="Hastane Yerleşke Grafı G=(V,E) ve Aktif Navigasyon Rotası")
        self.harita_kutu.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        self.harita_etiketi = ttk.Label(self.harita_kutu, text="Rota bilgisi hazır.")
        self.harita_etiketi.pack(anchor="w")

    def _mevcut_konum_listesi(self):
        if self.koordinator is not None and getattr(self.koordinator, "graf", None) is not None:
            graf = self.koordinator.graf
            dugumler = getattr(graf, "dugumler", None)
            if isinstance(dugumler, dict) and dugumler:
                return list(dugumler.keys())
            if isinstance(dugumler, list) and dugumler:
                return [getattr(d, "dugum_id", str(d)) for d in dugumler]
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
        self.analizi_calistir()

    def formu_temizle(self):
        for degisken in self.girdi_degiskenleri.values():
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

        paket = self._koordinator_veya_yedek_calistir(hasta)
        self.son_analiz_paketi = paket
        self._panelleri_guncelle(paket)

    def _koordinator_veya_yedek_calistir(self, hasta):
        if self.koordinator is not None:
            try:
                sonuc = self.koordinator.vaka_analiz_et(hasta)
                if isinstance(sonuc, dict) and sonuc.get("bulanik") is not None:
                    self.calisma_modu_etiketi.config(
                        text="Sistem Modu: Canlı Entegre Modüller",
                        bg="#15803d",
                    )
                    return sonuc
            except Exception as hata:
                self.calisma_modu_etiketi.config(
                    text=f"Test Modu (Eksik Modül: {type(hata).__name__})",
                    bg="#b45309",
                )
        else:
            self.calisma_modu_etiketi.config(
                text="Sistem Modu: Bağımsız Örnek Simülasyon",
                bg="#2b4c7e",
            )

        return self._ornek_analiz_paketi_uret(hasta)

    def _panelleri_guncelle(self, paket):
        bulanik = paket["bulanik"]
        kaynak = paket["kaynak"]
        cikarim = paket["cikarim"]
        arama_listesi = paket["arama_sonuclari"]

        # 1. bulanık mantık kartı güncellemesi
        puan = round(float(bulanik.aciliyet_puani), 2)
        risk = str(bulanik.risk_seviyesi)
        self.aciliyet_puan_etiketi.config(text=f"Aciliyet Puanı: {puan} / 100")
        self.aciliyet_cubugu["value"] = max(0.0, min(100.0, puan))

        risk_kucuk = risk.lower()
        if "kritik" in risk_kucuk or "yüksek" in risk_kucuk or "yuksek" in risk_kucuk:
            arka, yazi = "#fee2e2", "#991b1b"
        elif "orta" in risk_kucuk:
            arka, yazi = "#fef3c7", "#92400e"
        else:
            arka, yazi = "#dcfce7", "#166534"
        self.risk_etiketi.config(text=f"Risk Seviyesi: {risk.upper()}", bg=arka, fg=yazi)

        self._metin_kutusunu_yaz(self.uyelik_metni, self._uyelik_sozlugunu_bicimlendir(bulanik.uyelik_degerleri))

        # 2. kaynak tahsis kartı güncellemesi
        durum_yazi = "Tahsis Edildi (Onay)" if kaynak.tahsis_edildi_mi else "Kısıtlı Kaynak - Alternatif Yönlendirme"
        durum_renk = "#166534" if kaynak.tahsis_edildi_mi else "#b45309"
        self.tahsis_durum_etiketi.config(text=durum_yazi, fg=durum_renk)
        self.atanan_birim_etiketi.config(text=f"Atanan Hedef Birim: {kaynak.atanan_birim}")
        self.fayda_etiketi.config(text=f"Statik Değerlendirme Skoru: {kaynak.fayda_puani}")
        self.minimax_dugum_etiketi.config(text=f"Minimax İncelenen Düğüm: {kaynak.minimax_dugum_sayisi}")
        self.alfabeta_dugum_etiketi.config(text=f"Alfa-Beta İncelenen Düğüm: {kaynak.alfabeta_dugum_sayisi}")

        budanan = max(0, kaynak.minimax_dugum_sayisi - kaynak.alfabeta_dugum_sayisi)
        self.budama_etiketi.config(
            text=f"Budanan Düğüm: {budanan} | Arama Tasarrufu: %{kaynak.budama_orani}"
        )

        # 3. kural tabanlı çıkarım ve açıklama izleri güncellemesi
        tanilar = ", ".join(cikarim.on_tanilar) if cikarim.on_tanilar else "Belirgin Risk Saptanmadı"
        self.on_tani_etiketi.config(text=f"Ön Tanılar: {tanilar}")
        self.onerilen_birim_etiketi.config(text=f"Önerilen Klinik Birim: {cikarim.hedef_birim}")

        iz_satirlari = []
        for sira_no, iz in enumerate(cikarim.aciklama_izleri or [], start=1):
            iz_satirlari.append(f"{sira_no}. {iz}")
        if not iz_satirlari:
            iz_satirlari.append("Tetiklenen kural açıklaması bulunamadı.")
        self._metin_kutusunu_yaz(self.aciklama_kutusu, "\n".join(iz_satirlari))

        # 4. arama algoritmaları karşılaştırma tablosu güncellemesi
        for satir in self.arama_tablosu.get_children():
            self.arama_tablosu.delete(satir)

        varsayilan_secim_id = None
        for indeks, sonuc in enumerate(arama_listesi or []):
            if sonuc is None:
                continue
            rota_listesi = sonuc.rota if sonuc.rota else []
            rota_metni = " -> ".join(rota_listesi) if rota_listesi else "Rota bulunamadı"
            maliyet_degeri = round(float(sonuc.toplam_maliyet), 2) if sonuc.toplam_maliyet is not None else "-"
            sure_degeri = round(float(sonuc.islem_suresi_ms), 4) if sonuc.islem_suresi_ms is not None else "-"

            eklenen_id = self.arama_tablosu.insert(
                "",
                tk.END,
                iid=str(indeks),
                values=(
                    sonuc.algoritma_adi,
                    maliyet_degeri,
                    sonuc.genisletilen_dugum_sayisi,
                    sure_degeri,
                    len(rota_listesi),
                    rota_metni,
                ),
            )
            if "a*" in str(sonuc.algoritma_adi).lower() or varsayilan_secim_id is None:
                varsayilan_secim_id = eklenen_id

        if varsayilan_secim_id is not None:
            self.arama_tablosu.selection_set(varsayilan_secim_id)
            self._tablodan_rota_secildi()

    def _tablodan_rota_secildi(self, _olay=None):
        secim = self.arama_tablosu.selection()
        if not secim or self.son_analiz_paketi is None:
            return
        indeks = int(secim[0])
        sonuclar = self.son_analiz_paketi.get("arama_sonuclari", [])
        if 0 <= indeks < len(sonuclar) and sonuclar[indeks] is not None:
            secilen = sonuclar[indeks]
            self.secili_rota = secilen.rota or []
            rota_yazi = " -> ".join(self.secili_rota) if self.secili_rota else "Yok"
            self.harita_etiketi.config(
                text=f"Seçili Algoritma: {secilen.algoritma_adi} | Maliyet: {secilen.toplam_maliyet} | Rota: {rota_yazi}"
            )

    def _uyelik_sozlugunu_bicimlendir(self, uyelikler):
        if not isinstance(uyelikler, dict) or not uyelikler:
            return "Üyelik verisi yok."
        satirlar = []
        for anahtar, deger in uyelikler.items():
            if isinstance(deger, dict):
                alt_parcalar = [f"{k}: {round(float(v), 2)}" for k, v in deger.items() if isinstance(v, (int, float))]
                if alt_parcalar:
                    satirlar.append(f"{anahtar}: " + ", ".join(alt_parcalar))
            elif isinstance(deger, (int, float)):
                satirlar.append(f"{anahtar}: {round(float(deger), 2)}")
            else:
                satirlar.append(f"{anahtar}: {deger}")
        return "\n".join(satirlar)

    def _metin_kutusunu_yaz(self, metin_araci, icerik):
        metin_araci.config(state=tk.NORMAL)
        metin_araci.delete("1.0", tk.END)
        metin_araci.insert(tk.END, icerik)
        metin_araci.config(state=tk.DISABLED)

    def _ornek_analiz_paketi_uret(self, hasta):
        """diğer modüller henüz tamamlanmadığında arayüzü test etmek için gerçekçi örnek çıktı üretir."""
        ates_katkisi = max(0.0, min(35.0, (hasta.ates - 36.5) * 10.5))
        nabiz_katkisi = max(0.0, min(30.0, abs(hasta.nabiz - 75) * 0.45))
        agri_katkisi = max(0.0, min(35.0, hasta.agri_seviyesi * 3.5))
        puan = round(min(100.0, ates_katkisi + nabiz_katkisi + agri_katkisi), 1)

        if puan >= 75 or hasta.gogus_agrisi:
            puan = max(puan, 82.5) if hasta.gogus_agrisi else puan
            risk = "Kritik"
        elif puan >= 45:
            risk = "Orta"
        else:
            risk = "Düşük"

        uyelikler = {
            "ates": {
                "normal": round(max(0.0, 1.0 - max(0.0, hasta.ates - 36.8) / 1.5), 2),
                "yuksek": round(min(1.0, max(0.0, hasta.ates - 37.5) / 1.8), 2),
            },
            "nabiz": {
                "normal": round(max(0.0, 1.0 - abs(hasta.nabiz - 78) / 40.0), 2),
                "tasikardi": round(min(1.0, max(0.0, hasta.nabiz - 95) / 40.0), 2),
            },
            "agri": {
                "hafif": round(max(0.0, 1.0 - hasta.agri_seviyesi / 5.0), 2),
                "siddetli": round(min(1.0, max(0.0, hasta.agri_seviyesi - 4) / 5.0), 2),
            },
        }
        bulanik = BulanikSonuc(aciliyet_puani=puan, risk_seviyesi=risk, uyelik_degerleri=uyelikler)

        on_tanilar = []
        izler = []
        troponin_degeri = hasta.tahlil_sonuclari.get("troponin", 0)
        troponin_yuksek = isinstance(troponin_degeri, (int, float)) and troponin_degeri >= 0.4

        if hasta.gogus_agrisi and troponin_yuksek:
            on_tanilar.append("Akut Koroner Sendrom Şüphesi")
            hedef_birim = "KARDIYOLOJI_YBU"
            izler.append("Kural R1: Göğüs ağrısı = Evet VE Troponin >= 0.4 -> Akut Koroner Sendrom riski.")
            izler.append("Kural R4: Akut Koroner Sendrom + Yaş >= 50 -> Hedef birim KARDIYOLOJI_YBU seçildi.")
        elif hasta.ates >= 38.3:
            on_tanilar.append("Akut Enfeksiyon / Sepsis İzlemi")
            hedef_birim = "DAHILIYE_SERVIS"
            izler.append(f"Kural R7: Ateş ({hasta.ates} °C) >= 38.3 -> Enfeksiyon ön tanısı eklendi.")
            izler.append("Kural R9: Orta-yüksek ateş ve taşikardi -> DAHILIYE_SERVIS yönlendirmesi.")
        elif hasta.buyuk_tansiyon >= 160 or hasta.agri_seviyesi >= 8:
            on_tanilar.append("Hipertansif Acil / Travma Gözlem")
            hedef_birim = "ACIL_MUDAHALE"
            izler.append("Kural R11: Tansiyon >= 160 mmHg veya Ağrı >= 8 -> ACIL_MUDAHALE birimi.")
        else:
            on_tanilar.append("Genel Poliklinik Muayenesi")
            hedef_birim = "POLIKLINIK_1"
            izler.append("Kural R15: Vital bulgular stabil aralıkta -> POLIKLINIK_1 yönlendirmesi.")

        cikarim = CikarimSonucu(on_tanilar=on_tanilar, hedef_birim=hedef_birim, aciklama_izleri=izler)

        ybu_uygun = self.hastane_durumu.bos_ybu_yatagi > 0 or risk != "Kritik"
        atanan = hedef_birim if ybu_uygun else "ACIL_MUDAHALE"
        fayda = round(puan * 1.2 - self.hastane_durumu.planli_ameliyat_sayisi * 4.5, 2)
        kaynak = KaynakKarari(
            tahsis_edildi_mi=ybu_uygun,
            atanan_birim=atanan,
            fayda_puani=fayda,
            minimax_dugum_sayisi=121,
            alfabeta_dugum_sayisi=46,
        )

        baslangic = hasta.bulundugu_konum
        orta_dugum = "ASANSOR_KAT1" if atanan in ("KARDIYOLOJI_YBU", "DAHILIYE_SERVIS") else "KORIDOR_ZEMIN"
        optimal_rota = [baslangic, "TRIYAJ_ALANI", orta_dugum, atanan] if baslangic != atanan else [baslangic]
        uzun_rota = [baslangic, "TRIYAJ_ALANI", "KORIDOR_ZEMIN", "RADYOLOJI", orta_dugum, atanan] if baslangic != atanan else [baslangic]

        arama_sonuclari = [
            AramaSonucu("BFS", optimal_rota, 18.0, 9, 0.142),
            AramaSonucu("DFS", uzun_rota, 27.0, 7, 0.098),
            AramaSonucu("UCS", optimal_rota, 16.0, 8, 0.165),
            AramaSonucu("Greedy Best-First", optimal_rota, 18.0, 5, 0.084),
            AramaSonucu("A* (Manhattan)", optimal_rota, 16.0, 4, 0.091),
        ]

        return {
            "hasta": hasta,
            "cikarim": cikarim,
            "bulanik": bulanik,
            "kaynak": kaynak,
            "arama_sonuclari": arama_sonuclari,
        }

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
