"""
╔══════════════════════════════════════════════════════════╗
║          مركز الهدى للموبايل - نظام الإدارة             ║
║              الإصدار 1.0.0  |  2025                     ║
╚══════════════════════════════════════════════════════════╝
المتطلبات:
    pip install customtkinter
"""

# ─── استيراد المكتبات ─────────────────────────────────────
try:
    import customtkinter as ctk
except ImportError:
    import tkinter as _tk
    import tkinter.messagebox as _mb
    _r = _tk.Tk()
    _r.withdraw()
    _mb.showerror(
        "مكتبة مفقودة",
        "يرجى تثبيت المكتبة المطلوبة أولاً:\n\n  pip install customtkinter"
    )
    _r.destroy()
    raise SystemExit(1)

from datetime import datetime
import threading
import tkinter.messagebox as messagebox

# ════════════════════════════════════════════════════════════
#                         الثوابت
# ════════════════════════════════════════════════════════════

APP_NAME    = "مركز الهدى للموبايل"
APP_VERSION = "1.0.0"
APP_YEAR    = "13/7/2026"
FONT        = "Segoe UI"
LOGIN_NAME  = "احمد عباس"
LOGIN_PIN   = "20008"

# ─── قائمة صفحات النظام ──────────────────────────────────
ALL_PAGES = ["home", "maintenance", "screens", "inventory",
             "customers", "invoices", "reports", "settings", "about"]

# ─── بيانات المشرفين (الاسم + الرمز + الصفحات المسموح بها) ─
SUPERVISORS = {
    "sup1": {"name": "زهراء",   "pin": "100",  "pages": set(ALL_PAGES)},
    "sup2": {"name": "حمود",    "pin": "200",  "pages": set(ALL_PAGES)},
    "sup3": {"name": "هشام",    "pin": "300",  "pages": set(ALL_PAGES)},
    "sup4": {"name": "زهراءء",  "pin": "400",  "pages": set(ALL_PAGES)},
}

DAYS_AR   = ["الاثنين", "الثلاثاء", "الأربعاء", "الخميس",
             "الجمعة",  "السبت",    "الأحد"]
MONTHS_AR = ["يناير", "فبراير", "مارس",    "أبريل",   "مايو",    "يونيو",
             "يوليو", "أغسطس",  "سبتمبر",  "أكتوبر",  "نوفمبر",  "ديسمبر"]

# ─── لوحة الألوان الحديثة الموحدة ───────────────────────
DARK = dict(
    sidebar       = "#214D3B",
    nav_idle      = "#2C614D",
    side_hov      = "#38745C",
    side_sel      = "#4E8A70",
    topbar        = "#214D3B",
    bg            = "#F6F1E8",
    card          = "#FFFFFF",
    border        = "#E5E7EB",
    t1            = "#1F2937",
    t2            = "#6B7280",
    accent        = "#214D3B",
    accent2       = "#6BA58B",
    green         = "#22C55E",
    orange        = "#F59E0B",
    red           = "#EF4444",
    purple        = "#3E715B",
    cyan          = "#7FAE9B",
    icon          = "#FFFFFF",
    pink          = "#3E715B",
    pink2         = "#E6F0EA",
    yellow        = "#F59E0B",
    yellow2       = "#B45309",
    bubble1       = "#DDE9E2",
    bubble2       = "#EDE3D3",
    bubble3       = "#EEF4F0",
    panel         = "#FFFFFF",
    panel_border  = "#E5E7EB",
    deco_text     = "#1F2937",
    deco_subtext  = "#6B7280",
    shadow        = "#F1ECE3",
    sidebar_text  = "#F9FAFB",
    sidebar_muted = "#D9E8E0",
    soft_panel    = "#F4F8F5",
    row_alt       = "#FBF9F5",
    row_selected  = "#E2F0E8",
    muted         = "#9CA3AF",
    muted_hover   = "#6B7280",
)

LIGHT = DARK.copy()
LIGHT.update(dict(
    sidebar="#285642",
    nav_idle="#336952",
    side_hov="#427961",
    side_sel="#5C9379",
    topbar="#285642",
))

# ─── بنود قائمة التنقل ────────────────────────────────────
NAV = [
    ("home",        "🏠",  "الصفحة الرئيسية"),
    ("maintenance", "📱",  "صيانة الهواتف"),
    ("screens",     "🖥️", "إدارة الشاشات"),
    ("inventory",   "📦",  "المخزن"),
    ("customers",   "👥",  "العملاء"),
    ("invoices",    "🧾",  "الفواتير"),
    ("reports",     "📊",  "التقارير"),
]
NAV_BOTTOM = [
    ("settings",    "⚙️", "الإعدادات"),
    ("about",       "❓",  "حول البرنامج"),
]
PAGE_TITLES = {
    "home":        "الصفحة الرئيسية",
    "maintenance": "صيانة الهواتف",
    "screens":     "إدارة الشاشات",
    "inventory":   "المخزن",
    "customers":   "العملاء",
    "invoices":    "الفواتير",
    "reports":     "التقارير",
    "settings":    "الإعدادات",
    "about":       "حول البرنامج",
    "supervisors": "إدارة المشرفين",
}

SCREEN_BRANDS = [
    ("iphone",   "🍎", "شاشات iPhone",   "جميع موديلات iPhone من 6 حتى أحدث إصدار", "accent"),
    ("samsung",  "📺", "شاشات Samsung",  "سلاسل Galaxy S وA وM وNote وZ", "cyan"),
    ("infinix",  "📲", "شاشات Infinix",  "أجهزة Hot وNote وSmart وZero", "orange"),
    ("honor",    "✨", "شاشات Honor",    "موديلات X وMagic وHonor الرقمية", "purple"),
    ("huawei",   "🔷", "شاشات Huawei",   "سلاسل Y وNova وP وMate", "accent2"),
    ("itel",     "🌟", "شاشات Itel",     "أجهزة Itel الاقتصادية والأكثر تداولاً", "green"),
    ("xiaomi",   "📱", "شاشات Xiaomi",   "Redmi وPoco وXiaomi الرئيسية", "red"),
    ("oppo",     "🟢", "شاشات Oppo",     "سلاسل A وReno وF", "green"),
    ("realme",   "🟡", "شاشات Realme",   "سلاسل C وNarzo وGT", "yellow"),
    ("vivo",     "🔵", "شاشات Vivo",     "سلاسل Y وV وX", "accent"),
    ("tecno",    "⚡", "شاشات Tecno",    "سلاسل Spark وCamon وPova وPop", "purple"),
]

SCREEN_MODELS = {
    "iphone": [
        ("iPhone 6", 18, 24, 7), ("iPhone 6 Plus", 20, 28, 4),
        ("iPhone 6s", 22, 30, 8), ("iPhone 7", 25, 34, 6),
        ("iPhone 7 Plus", 28, 38, 5), ("iPhone 8", 29, 39, 6),
        ("iPhone 8 Plus", 33, 44, 4), ("iPhone X", 40, 55, 3),
        ("iPhone XR", 38, 52, 6), ("iPhone XS Max", 46, 62, 2),
        ("iPhone 11", 48, 66, 7), ("iPhone 11 Pro Max", 58, 78, 3),
        ("iPhone 12", 62, 84, 8), ("iPhone 12 Pro Max", 73, 96, 4),
        ("iPhone 13", 78, 102, 6), ("iPhone 13 Pro Max", 88, 116, 3),
        ("iPhone 14", 92, 122, 5), ("iPhone 14 Pro Max", 105, 138, 2),
        ("iPhone 15", 114, 148, 4), ("iPhone 15 Pro Max", 128, 165, 2),
        ("iPhone 16", 136, 176, 3), ("iPhone 16 Pro Max", 148, 192, 1),
    ],
    "samsung": [
        ("Galaxy S8", 17, 24, 5), ("Galaxy S9", 19, 27, 4),
        ("Galaxy S10", 24, 34, 6), ("Galaxy S20 FE", 30, 43, 5),
        ("Galaxy S21 Ultra", 48, 64, 3), ("Galaxy S22", 52, 70, 4),
        ("Galaxy S23", 60, 79, 5), ("Galaxy S24 Ultra", 85, 110, 2),
        ("Galaxy A12", 16, 24, 9), ("Galaxy A14", 20, 28, 7),
        ("Galaxy A24", 24, 34, 6), ("Galaxy A34", 28, 39, 4),
        ("Galaxy A54", 36, 48, 5), ("Galaxy M12", 15, 22, 6),
        ("Galaxy M14", 18, 26, 4), ("Galaxy M34", 24, 35, 3),
        ("Galaxy Note 10", 31, 45, 3), ("Galaxy Note 20 Ultra", 55, 74, 2),
        ("Galaxy Z Flip 5", 92, 125, 1), ("Galaxy Z Fold 5", 130, 172, 1),
    ],
    "infinix": [
        ("Hot 10", 14, 20, 8), ("Hot 11", 16, 23, 7), ("Hot 12", 18, 26, 6),
        ("Hot 20", 20, 29, 5), ("Hot 30", 24, 34, 5), ("Hot 40", 28, 39, 3),
        ("Note 10", 19, 28, 6), ("Note 12", 22, 31, 5), ("Note 30", 26, 38, 4),
        ("Smart 6", 12, 18, 9), ("Smart 7", 14, 21, 8), ("Zero 20", 29, 42, 2),
    ],
    "honor": [
        ("Honor X5", 15, 22, 7), ("Honor X6", 16, 23, 6), ("Honor X7", 19, 27, 5),
        ("Honor X8", 22, 31, 4), ("Honor X9", 28, 39, 4), ("Honor 70", 34, 48, 3),
        ("Honor 90", 44, 60, 2), ("Magic 5 Lite", 38, 52, 2), ("Magic 6 Pro", 82, 108, 1),
    ],
    "huawei": [
        ("Huawei Y6", 13, 19, 8), ("Huawei Y7", 15, 22, 6), ("Huawei Y9", 18, 26, 5),
        ("Huawei P30", 28, 39, 4), ("Huawei P40", 38, 53, 3), ("Nova 7", 30, 42, 4),
        ("Nova 9", 36, 49, 3), ("Nova 11", 49, 66, 2), ("Mate 20", 34, 47, 2),
        ("Mate 40", 56, 75, 1),
    ],
    "itel": [
        ("Itel A23", 10, 15, 8), ("Itel A48", 12, 18, 7), ("Itel A58", 14, 20, 6),
        ("Itel S16", 13, 19, 5), ("Itel S17", 14, 21, 4), ("Itel P37", 12, 18, 5),
        ("Itel P40", 16, 23, 4), ("Itel A60", 17, 24, 3), ("Itel A70", 19, 27, 2),
    ],
    "xiaomi": [
        ("Redmi 9A", 12, 18, 9), ("Redmi 10", 15, 22, 8), ("Redmi Note 10", 18, 26, 6),
        ("Redmi Note 11", 21, 30, 6), ("Redmi Note 12", 24, 34, 5), ("Redmi Note 13", 29, 40, 4),
        ("Poco X3", 22, 31, 5), ("Poco X5", 28, 39, 4), ("Poco M5", 20, 28, 4),
        ("Xiaomi 11T", 35, 49, 3), ("Xiaomi 12", 48, 65, 2), ("Xiaomi 13T", 58, 78, 2),
    ],
    "oppo": [
        ("Oppo A15", 13, 19, 8), ("Oppo A16", 15, 22, 7), ("Oppo A17", 17, 24, 6),
        ("Oppo A54", 19, 28, 6), ("Oppo A57", 22, 31, 5), ("Oppo A78", 30, 41, 4),
        ("Oppo Reno 5", 28, 39, 3), ("Oppo Reno 6", 34, 47, 3), ("Oppo Reno 8", 45, 60, 2),
        ("Oppo F19", 25, 36, 3),
    ],
    "realme": [
        ("Realme C11", 12, 18, 8), ("Realme C21", 14, 20, 7), ("Realme C25", 17, 24, 6),
        ("Realme C35", 21, 30, 5), ("Realme 9i", 24, 34, 5), ("Realme 10", 27, 38, 4),
        ("Realme 11 Pro", 40, 55, 2), ("GT Master", 38, 52, 2), ("Narzo 50", 22, 31, 4),
    ],
    "vivo": [
        ("Vivo Y12", 13, 19, 7), ("Vivo Y15", 15, 22, 6), ("Vivo Y20", 18, 25, 6),
        ("Vivo Y22", 21, 29, 5), ("Vivo Y27", 24, 34, 4), ("Vivo V21", 30, 42, 3),
        ("Vivo V25", 42, 57, 2), ("Vivo V29", 52, 69, 2), ("Vivo X80", 64, 84, 1),
    ],
    "tecno": [
        ("Spark 6", 13, 19, 8), ("Spark 7", 15, 21, 7), ("Spark 10", 19, 27, 6),
        ("Camon 17", 21, 30, 5), ("Camon 18", 25, 35, 4), ("Camon 20", 32, 44, 3),
        ("Pova 2", 20, 28, 4), ("Pova 5", 27, 38, 3), ("Pop 5", 12, 17, 6),
    ],
}


# ════════════════════════════════════════════════════════════
#                      التطبيق الرئيسي
# ════════════════════════════════════════════════════════════

class HudaApp(ctk.CTk):

    def __init__(self):
        super().__init__()
        self.C            = LIGHT.copy()
        self.theme_mode   = "light"
        self.logged_in    = False
        self.current_user = ""
        self.is_admin     = False
        self.sup_key      = None
        self.page         = "home"
        self.nav_history  = []
        self.nav_btns     = {}
        self.orders_search_text = ""
        self.orders_sort_desc = True
        self.selected_order_id = "#0001"
        self.screen_windows = {}
        self.screen_window_state = {}
        self._screen_id_seq = {}
        self._clk_stop    = threading.Event()
        self._login_clock_job = None

        ctk.set_appearance_mode("light")
        self._init_screen_inventory()
        self._setup_window()
        self._build_login()

    # ──────────────────────────────────────────
    #               إعداد النافذة
    # ──────────────────────────────────────────
    def _setup_window(self):
        self.title(APP_NAME)
        self.geometry("1366x768")
        self.minsize(1100, 660)
        self.configure(fg_color=self.C["bg"])
        self.update_idletasks()
        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()
        x  = (sw - 1366) // 2
        y  = (sh - 768)  // 2
        self.geometry(f"1366x768+{x}+{y}")

    # ──────────────────────────────────────────
    #               بناء الواجهة
    # ──────────────────────────────────────────
    def _build_ui(self):
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self._build_sidebar()
        self._build_main()

    # ══════════════════════════════════════════
    #            واجهة تسجيل الدخول
    # ══════════════════════════════════════════
    def _build_login(self):
        self._cancel_login_clock()
        self._clk_stop.set()

        for w in self.winfo_children():
            w.destroy()

        self.configure(fg_color=self.C["bg"])
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        root = ctk.CTkFrame(self, fg_color=self.C["bg"])
        root.grid(row=0, column=0, sticky="nsew", padx=28, pady=24)
        root.grid_columnconfigure(0, weight=1)
        root.grid_rowconfigure(1, weight=1)

        # فقاعات زخرفية تعطي طابع حديث بدون التأثير على الأداء
        for size, relx, rely, color in [
            (170, 0.03, 0.10, self.C["bubble1"]),
            (92, 0.22, 0.88, self.C["bubble2"]),
            (128, 0.77, 0.16, self.C["bubble3"]),
            (76, 0.94, 0.82, self.C["bubble1"]),
            (58, 0.64, 0.92, self.C["bubble2"]),
        ]:
            bubble = ctk.CTkFrame(
                root,
                width=size,
                height=size,
                corner_radius=size // 2,
                fg_color=color,
            )
            bubble.place(relx=relx, rely=rely, anchor="center")
            bubble.lower()

        top = ctk.CTkFrame(root, fg_color="transparent", height=52)
        top.grid(row=0, column=0, sticky="ew")
        top.grid_columnconfigure(1, weight=1)

        self.login_clock_lbl = ctk.CTkLabel(
            top,
            text="",
            font=ctk.CTkFont(family=FONT, size=12, weight="bold"),
            text_color=self.C["accent2"],
        )
        self.login_clock_lbl.grid(row=0, column=0, sticky="w")

        shell = ctk.CTkFrame(
            root,
            fg_color=self.C["card"],
            corner_radius=24,
            border_width=1,
            border_color=self.C["border"],
        )
        shell.grid(row=1, column=0, sticky="nsew", pady=(10, 0))
        shell.grid_columnconfigure(0, weight=1)
        shell.grid_columnconfigure(1, weight=1)
        shell.grid_rowconfigure(0, weight=1)

        hero = ctk.CTkFrame(shell, fg_color=self.C["accent"], corner_radius=20,
                    border_width=1, border_color=self.C["border"])
        hero.grid(row=0, column=0, sticky="nsew", padx=(16, 8), pady=16)
        hero.grid_columnconfigure(0, weight=1)

        top_badge = ctk.CTkFrame(hero, fg_color=self.C["accent"], corner_radius=15)
        top_badge.grid(row=0, column=0, pady=(36, 20), padx=36, sticky="ew")
        ctk.CTkLabel(
            top_badge,
            text="نظام إدارة احترافي",
            font=ctk.CTkFont(family=FONT, size=12, weight="bold"),
            text_color="#ffffff",
        ).pack(pady=7)

        logo = ctk.CTkFrame(
            hero,
            width=126,
            height=126,
            corner_radius=63,
            fg_color=self.C["soft_panel"],
            border_width=2,
            border_color=self.C["accent"],
        )
        logo.grid(row=1, column=0, pady=(0, 18))
        logo.grid_propagate(False)
        ctk.CTkLabel(logo, text="📲", font=ctk.CTkFont(size=60),
                     text_color=self.C["accent"]).place(
            relx=0.5, rely=0.5, anchor="center"
        )

        ctk.CTkLabel(
            hero,
            text=APP_NAME,
            font=ctk.CTkFont(family=FONT, size=31, weight="bold"),
            text_color=self.C["sidebar_text"],
            justify="center",
            wraplength=420,
        ).grid(row=2, column=0, padx=26)

        ctk.CTkLabel(
            hero,
            text="صيانة • شاشات • مخزون • فواتير",
            font=ctk.CTkFont(family=FONT, size=13),
            text_color=self.C["sidebar_muted"],
            justify="center",
        ).grid(row=3, column=0, pady=(8, 26), padx=20)

        chips = ctk.CTkFrame(hero, fg_color="transparent")
        chips.grid(row=4, column=0, pady=(0, 44))
        for idx, (txt, color) in enumerate([
            ("أمان", self.C["green"]),
            ("سرعة", self.C["orange"]),
            ("مرونة", self.C["cyan"]),
        ]):
            chip = ctk.CTkFrame(chips, fg_color=color, corner_radius=12)
            chip.grid(row=0, column=idx, padx=4)
            ctk.CTkLabel(
                chip,
                text=txt,
                font=ctk.CTkFont(family=FONT, size=11, weight="bold"),
                text_color="#ffffff",
            ).pack(padx=10, pady=4)

        form_wrap = ctk.CTkFrame(shell, fg_color="transparent")
        form_wrap.grid(row=0, column=1, sticky="nsew", padx=(8, 16), pady=16)
        form_wrap.grid_columnconfigure(0, weight=1)

        form = ctk.CTkFrame(
            form_wrap,
            fg_color=self.C["card"],
            corner_radius=18,
            border_width=1,
            border_color=self.C["border"],
        )
        form.grid(row=0, column=0, sticky="nsew", pady=30, padx=14)
        form.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            form,
            text="تسجيل الدخول",
            font=ctk.CTkFont(family=FONT, size=32, weight="bold"),
            text_color=self.C["t1"],
            justify="right",
        ).grid(row=0, column=0, sticky="e", pady=(36, 8), padx=30)

        ctk.CTkLabel(
            form,
            text="مرحباً بك، أدخل بيانات الحساب للمتابعة",
            font=ctk.CTkFont(family=FONT, size=13),
            text_color=self.C["t2"],
            justify="right",
        ).grid(row=1, column=0, sticky="e", padx=30, pady=(0, 24))

        ctk.CTkLabel(
            form,
            text="👤  الاسم",
            font=ctk.CTkFont(family=FONT, size=12, weight="bold"),
            text_color=self.C["accent2"],
        ).grid(row=2, column=0, sticky="e", padx=30, pady=(0, 6))

        self.login_name_entry = ctk.CTkEntry(
            form,
            height=48,
            corner_radius=12,
            border_width=1,
            border_color=self.C["accent"],
            fg_color="#FFFFFF",
            text_color=self.C["t1"],
            justify="right",
            font=ctk.CTkFont(family=FONT, size=14),
            placeholder_text="اكتب الاسم",
            placeholder_text_color=self.C["t2"],
        )
        self.login_name_entry.grid(row=3, column=0, sticky="ew", padx=30)

        ctk.CTkLabel(
            form,
            text="🔐  الرمز",
            font=ctk.CTkFont(family=FONT, size=12, weight="bold"),
            text_color=self.C["accent2"],
        ).grid(row=4, column=0, sticky="e", padx=30, pady=(16, 6))

        self.login_pin_entry = ctk.CTkEntry(
            form,
            height=48,
            corner_radius=12,
            border_width=1,
            border_color=self.C["accent"],
            fg_color="#FFFFFF",
            text_color=self.C["t1"],
            justify="right",
            font=ctk.CTkFont(family=FONT, size=14),
            placeholder_text="اكتب الرمز",
            placeholder_text_color=self.C["t2"],
            show="*",
        )
        self.login_pin_entry.grid(row=5, column=0, sticky="ew", padx=30)

        self.login_error_lbl = ctk.CTkLabel(
            form,
            text="",
            font=ctk.CTkFont(family=FONT, size=12, weight="bold"),
            text_color=self.C["red"],
        )
        self.login_error_lbl.grid(row=6, column=0, sticky="e", padx=30, pady=(10, 0))

        ctk.CTkButton(
            form,
            text="دخول إلى النظام",
            font=ctk.CTkFont(family=FONT, size=15, weight="bold"),
            fg_color=self.C["accent"],
            hover_color=self._darken(self.C["accent"]),
            text_color="#ffffff",
            corner_radius=12,
            height=50,
            command=self._attempt_login,
        ).grid(row=7, column=0, sticky="ew", padx=30, pady=(18, 10))

        ctk.CTkLabel(
            form,
            text="بيانات الدخول: الاسم احمد عباس  |  الرمز 20008",
            font=ctk.CTkFont(family=FONT, size=11),
            text_color=self.C["t2"],
            justify="center",
        ).grid(row=8, column=0, pady=(2, 34))

        self.bind("<Return>", lambda _e: self._attempt_login())
        self.login_name_entry.focus_set()
        self._refresh_login_clock()

    def _refresh_login_clock(self):
        n = datetime.now()
        hr = n.hour
        ampm = "م" if hr >= 12 else "ص"
        time_part = f"🕐 {hr % 12 or 12:02d}:{n.minute:02d}:{n.second:02d} {ampm}"
        date_part = f"📅 {DAYS_AR[n.weekday()]}، {n.day} {MONTHS_AR[n.month - 1]} {n.year}"
        if hasattr(self, "login_clock_lbl") and self.login_clock_lbl.winfo_exists():
            self.login_clock_lbl.configure(text=f"{time_part}    {date_part}")
            self._login_clock_job = self.after(1000, self._refresh_login_clock)

    def _cancel_login_clock(self):
        if self._login_clock_job is not None:
            try:
                self.after_cancel(self._login_clock_job)
            except Exception:
                pass
            self._login_clock_job = None

    def _attempt_login(self):
        name = self.login_name_entry.get().strip()
        pin  = self.login_pin_entry.get().strip()

        # التحقق من الأدمن
        if name == LOGIN_NAME and pin == LOGIN_PIN:
            self.logged_in    = True
            self.current_user = LOGIN_NAME
            self.is_admin     = True
            self.sup_key      = None
            self._cancel_login_clock()
            self.unbind("<Return>")
            self._build_dashboard()
            return

        # التحقق من المشرفين
        for key, sup in SUPERVISORS.items():
            if name == sup["name"] and pin == sup["pin"]:
                self.logged_in    = True
                self.current_user = sup["name"]
                self.is_admin     = False
                self.sup_key      = key
                self._cancel_login_clock()
                self.unbind("<Return>")
                self._build_dashboard()
                return

        self.login_error_lbl.configure(text="البيانات غير صحيحة. حاول مرة أخرى.")
        self.login_pin_entry.delete(0, "end")
        self.login_pin_entry.focus_set()

    def _build_dashboard(self):
        for w in self.winfo_children():
            w.destroy()

        self.configure(fg_color=self.C["bg"])
        self.nav_history = []
        self.nav_btns = {}
        self._clk_stop = threading.Event()
        self._build_ui()
        self._start_clock()

        # تحديد أول صفحة متاحة عند تسجيل دخول المشرف
        start = "home"
        if not self.is_admin:
            allowed = SUPERVISORS[self.sup_key]["pages"]
            for k, _, _ in NAV:
                if k in allowed:
                    start = k
                    break
        self._navigate(start)

    # ══════════════════════════════════════════
    #             الشريط الجانبي
    # ══════════════════════════════════════════
    def _build_sidebar(self):
        sb = ctk.CTkFrame(self, width=258, fg_color=self.C["sidebar"],
                          corner_radius=0, border_width=1,
                          border_color=self.C["border"])
        sb.grid(row=0, column=0, sticky="nsew")
        sb.grid_propagate(False)
        sb.grid_columnconfigure(0, weight=1)
        sb.grid_rowconfigure(3, weight=1)
        self.sidebar = sb

        # ── قسم الشعار ──────────────────────
        hdr = ctk.CTkFrame(sb, fg_color="transparent")
        hdr.grid(row=0, column=0, sticky="ew")

        logo_color = self.C["accent"] if self.is_admin else self.C["purple"]
        logo_icon = "👑" if self.is_admin else "🧩"
        circ = ctk.CTkFrame(hdr, width=86, height=86, corner_radius=43,
                            fg_color=logo_color)
        circ.pack(pady=(20, 6))
        circ.pack_propagate(False)
        ctk.CTkLabel(
            circ, text=logo_icon,
            font=ctk.CTkFont(size=36)
        ).place(relx=0.5, rely=0.5, anchor="center")

        ctk.CTkLabel(
            hdr, text=APP_NAME,
            font=ctk.CTkFont(family=FONT, size=15, weight="bold"),
            text_color=self.C["sidebar_text"],
            justify="center", wraplength=210
        ).pack()

        # اسم المستخدم الحالي ودوره
        role_icon = "🛡️" if self.is_admin else "🌸"
        role_name = "مدير النظام" if self.is_admin else "مشرف"
        ctk.CTkLabel(
            hdr,
            text=f"{role_icon} {role_name}: {self.current_user}",
            font=ctk.CTkFont(family=FONT, size=11, weight="bold"),
            text_color=self.C["sidebar_muted"],
            justify="center",
        ).pack(pady=(4, 14))

        # ── فاصل ────────────────────────────
        ctk.CTkFrame(sb, height=1, fg_color=self.C["side_sel"]).grid(
            row=1, column=0, sticky="ew", padx=20, pady=6)

        # ── قائمة التنقل الرئيسية ────────────
        nav_f = ctk.CTkFrame(sb, fg_color="transparent")
        nav_f.grid(row=2, column=0, sticky="ew", padx=10, pady=4)

        allowed = None if self.is_admin else SUPERVISORS[self.sup_key]["pages"]
        for key, icon, label in NAV:
            if allowed is None or key in allowed:
                self.nav_btns[key] = self._nav_btn(nav_f, key, icon, label)

        # ── فراغ قابل للتمدد ────────────────
        ctk.CTkFrame(sb, fg_color="transparent").grid(row=3, sticky="nsew")

        # ── فاصل ────────────────────────────
        ctk.CTkFrame(sb, height=1, fg_color=self.C["side_sel"]).grid(
            row=4, column=0, sticky="ew", padx=20, pady=6)

        # ── قائمة التنقل السفلية ─────────────
        bot_f = ctk.CTkFrame(sb, fg_color="transparent")
        bot_f.grid(row=5, column=0, sticky="ew", padx=10)
        for key, icon, label in NAV_BOTTOM:
            if allowed is None or key in allowed:
                self.nav_btns[key] = self._nav_btn(bot_f, key, icon, label)

        # إدارة المشرفين (للأدمن فقط)
        if self.is_admin:
            self.nav_btns["supervisors"] = self._nav_btn(
                bot_f, "supervisors", "👥", "إدارة المشرفين")

        # ── فاصل ────────────────────────────
        ctk.CTkFrame(sb, height=1, fg_color=self.C["side_sel"]).grid(
            row=6, column=0, sticky="ew", padx=20, pady=6)

        # ── زر تسجيل الخروج ─────────────────
        lo_f = ctk.CTkFrame(sb, fg_color="transparent")
        lo_f.grid(row=7, column=0, sticky="ew", padx=10, pady=(0, 10))
        ctk.CTkButton(
            lo_f,
            text="  🚪  تسجيل الخروج",
            font=ctk.CTkFont(family=FONT, size=13),
            fg_color=self.C["red"],
            hover_color=self._darken(self.C["red"]),
            text_color="#ffffff",
            anchor="w",
            corner_radius=8,
            height=42,
            command=self._logout,
        ).pack(fill="x", pady=2)
        ctk.CTkLabel(
            lo_f,
            text="يمكنك تسجيل الخروج بأمان في أي وقت.",
            font=ctk.CTkFont(family=FONT, size=10),
            text_color=self.C["sidebar_muted"],
            justify="center",
        ).pack(pady=(2, 0))

    def _nav_btn(self, parent, key, icon, label):
        btn = ctk.CTkButton(
            parent,
            text=f"  {icon}  {label}",
            font=ctk.CTkFont(family=FONT, size=13),
            fg_color=self.C["nav_idle"],
            hover_color=self.C["side_hov"],
            text_color=self.C["sidebar_text"],
            anchor="w",
            border_width=1,
            border_color=self.C["side_sel"],
            corner_radius=12,
            height=44,
            command=lambda k=key: self._navigate(k),
        )
        btn.pack(fill="x", pady=2)
        return btn

    # ══════════════════════════════════════════
    #             المنطقة الرئيسية
    # ══════════════════════════════════════════
    def _build_main(self):
        main = ctk.CTkFrame(self, fg_color=self.C["bg"], corner_radius=0)
        main.grid(row=0, column=1, sticky="nsew")
        main.grid_columnconfigure(0, weight=1)
        main.grid_rowconfigure(1, weight=1)
        self.main_frame = main

        self._build_topbar(main)

        sc = ctk.CTkScrollableFrame(
            main,
            fg_color=self.C["bg"],
            corner_radius=0,
            scrollbar_button_color=self.C["accent"],
            scrollbar_button_hover_color=self.C["accent2"],
        )
        sc.grid(row=1, column=0, sticky="nsew")
        sc.grid_columnconfigure(0, weight=1)
        self.content = sc

    def _build_topbar(self, parent):
        tb = ctk.CTkFrame(parent, height=72,
                  fg_color=self.C["topbar"], corner_radius=0,
                  border_width=1, border_color=self.C["border"])
        tb.grid(row=0, column=0, sticky="ew")
        tb.grid_propagate(False)
        tb.grid_columnconfigure(0, weight=1)
        tb.grid_columnconfigure(1, weight=1)

        # الساعة والتاريخ
        self.clock_lbl = ctk.CTkLabel(
            tb, text="",
            font=ctk.CTkFont(family=FONT, size=12),
            text_color=self.C["sidebar_muted"],
        )
        self.clock_lbl.grid(row=0, column=0, sticky="w", padx=18)

        # عنوان الصفحة الحالية
        self.title_lbl = ctk.CTkLabel(
            tb, text="",
            font=ctk.CTkFont(family=FONT, size=20, weight="bold"),
            text_color=self.C["sidebar_text"],
            justify="right",
        )
        self.title_lbl.grid(row=0, column=1, sticky="e", padx=24)

        actions = ctk.CTkFrame(tb, fg_color="transparent")
        actions.grid(row=0, column=2, sticky="e", padx=12)

        self.back_btn = ctk.CTkButton(
            actions,
            text="↩ رجوع",
            width=90,
            height=38,
            fg_color=self.C["muted"],
            hover_color=self.C["muted_hover"],
            text_color="#FFFFFF",
            corner_radius=10,
            font=ctk.CTkFont(family=FONT, size=12, weight="bold"),
            command=self._go_back,
        )
        self.back_btn.pack(side="right", padx=(6, 0))

        self.theme_btn = ctk.CTkButton(
            actions,
            text="☀ نهاري" if self.theme_mode == "dark" else "🌙 ليلي",
            width=92,
            height=38,
            fg_color=self.C["accent2"],
            hover_color=self._darken(self.C["accent"]),
            text_color="#ffffff",
            corner_radius=10,
            font=ctk.CTkFont(family=FONT, size=12, weight="bold"),
            command=self._toggle_theme,
        )
        self.theme_btn.pack(side="right", padx=(6, 0))

        ctk.CTkButton(
            actions,
            text="تسجيل خروج",
            width=98,
            height=38,
            fg_color=self.C["red"],
            hover_color=self._darken(self.C["red"]),
            text_color="#ffffff",
            corner_radius=10,
            font=ctk.CTkFont(family=FONT, size=12, weight="bold"),
            command=self._logout,
        ).pack(side="right")

    def _toggle_theme(self):
        """التبديل بين الوضع الليلي والنهاري مع الحفاظ على الصفحة الحالية."""
        self.theme_mode = "light" if self.theme_mode == "dark" else "dark"
        self.C = (LIGHT if self.theme_mode == "light" else DARK).copy()
        ctk.set_appearance_mode("light")

        if not self.logged_in:
            self._build_login()
            return

        current_page = self.page
        history = list(self.nav_history)
        self._clk_stop.set()

        for w in self.winfo_children():
            w.destroy()

        self.configure(fg_color=self.C["bg"])
        self.nav_btns = {}
        self._clk_stop = threading.Event()
        self._build_ui()
        self._start_clock()
        self.nav_history = history
        self._navigate(current_page, add_to_history=False)

    # ══════════════════════════════════════════
    #               الساعة الرقمية
    # ══════════════════════════════════════════
    def _start_clock(self):
        self._clk_stop.clear()

        def tick():
            while not self._clk_stop.is_set():
                n    = datetime.now()
                hr   = n.hour
                ampm = "م" if hr >= 12 else "ص"
                ts   = f"🕐 {hr % 12 or 12:02d}:{n.minute:02d}:{n.second:02d} {ampm}"
                ds   = (f"📅 {DAYS_AR[n.weekday()]}، "
                        f"{n.day} {MONTHS_AR[n.month - 1]} {n.year}")
                try:
                    self.clock_lbl.configure(text=f"{ts}    {ds}")
                except Exception:
                    pass
                self._clk_stop.wait(1)

        threading.Thread(target=tick, daemon=True).start()

    # ══════════════════════════════════════════
    #           التنقل بين الصفحات
    # ══════════════════════════════════════════
    def _navigate(self, key: str, add_to_history: bool = True):
        if key not in PAGE_TITLES:
            return

        # حفظ آخر صفحة لاستخدام زر الرجوع
        if add_to_history and self.page != key and self.page in PAGE_TITLES:
            self.nav_history.append(self.page)

        # إلغاء تمييز الزر السابق
        if self.page in self.nav_btns:
            self.nav_btns[self.page].configure(fg_color=self.C["nav_idle"])

        self.page = key

        # تمييز الزر الجديد
        if key in self.nav_btns:
            self.nav_btns[key].configure(fg_color=self.C["side_sel"])

        self.title_lbl.configure(text=PAGE_TITLES.get(key, ""))

        # مسح المحتوى القديم
        for w in self.content.winfo_children():
            w.destroy()

        self._decorate_page()

        # تحميل الصفحة المطلوبة
        {
            "home": self._page_home,
            "maintenance": lambda: self._page_placeholder(
                "📱", "صيانة الهواتف",
                "استلام الأجهزة  •  تشخيص الأعطال  •  متابعة الصيانة  •  تسليم الأجهزة"),
            "screens": self._page_screens,
            "inventory": lambda: self._page_placeholder(
                "📦", "المخزن",
                "قطع الغيار  •  الإكسسوارات  •  تنبيهات نفاد المخزون  •  تقارير الجرد"),
            "customers": lambda: self._page_placeholder(
                "👥", "العملاء",
                "إضافة العملاء  •  سجل المعاملات  •  بيانات التواصل  •  المتابعة"),
            "invoices": lambda: self._page_placeholder(
                "🧾", "الفواتير",
                "فواتير الصيانة  •  فواتير المبيعات  •  الطباعة  •  سجل المدفوعات"),
            "reports": lambda: self._page_placeholder(
                "📊", "التقارير",
                "تقارير يومية وشهرية  •  إحصائيات المبيعات  •  أداء الصيانة  •  الأرباح"),
            "settings": lambda: self._page_placeholder(
                "⚙️", "الإعدادات",
                "بيانات المركز  •  إعدادات الطباعة  •  النسخ الاحتياطي  •  التخصيص"),
            "about":       self._page_about,
            "supervisors": self._page_supervisors,
        }.get(key, lambda: None)()

        self._update_back_button()

    def _go_back(self):
        """الرجوع خطوة واحدة إلى آخر واجهة تم فتحها."""
        while self.nav_history:
            prev = self.nav_history.pop()
            if prev in self.nav_btns and prev != self.page:
                self._navigate(prev, add_to_history=False)
                return
        self._update_back_button()

    def _update_back_button(self):
        if hasattr(self, "back_btn") and self.back_btn.winfo_exists():
            can_back = any(p in self.nav_btns and p != self.page for p in self.nav_history)
            self.back_btn.configure(state="normal" if can_back else "disabled")

    def _decorate_page(self):
        """شريط ديكوري حديث بفقاعات وهواتف يظهر أعلى كل الواجهات."""
        deco = ctk.CTkFrame(
            self.content,
            fg_color=self.C["card"],
            corner_radius=18,
            border_width=1,
            border_color=self.C["border"],
            height=90,
        )
        deco.grid(row=0, column=0, sticky="ew", padx=20, pady=(14, 8))
        deco.grid_propagate(False)

        # فقاعات زخرفية لإعطاء مظهر حديث في كل واجهة
        for size, relx, rely, color in [
            (52, 0.05, 0.50, self.C["bubble1"]),
            (34, 0.16, 0.28, self.C["bubble2"]),
            (40, 0.24, 0.72, self.C["bubble3"]),
            (48, 0.88, 0.36, self.C["bubble2"]),
            (30, 0.95, 0.70, self.C["bubble1"]),
        ]:
            bubble = ctk.CTkFrame(
                deco,
                width=size,
                height=size,
                corner_radius=size // 2,
                fg_color=color,
            )
            bubble.place(relx=relx, rely=rely, anchor="center")
            bubble.lower()

        chip = ctk.CTkFrame(
            deco,
            fg_color=self.C["soft_panel"],
            corner_radius=12,
            border_width=1,
            border_color=self.C["accent"],
        )
        chip.pack(side="right", padx=14)
        ctk.CTkLabel(
            chip,
            text="واجهة احترافية حديثة",
            font=ctk.CTkFont(family=FONT, size=11, weight="bold"),
            text_color=self.C["accent"],
        ).pack(padx=10, pady=4)

        ctk.CTkLabel(
            deco,
            text="واجهة حديثة ومنظمة لتجربة استخدام أفضل",
            font=ctk.CTkFont(size=21, weight="bold"),
            text_color=self.C["deco_text"],
        ).pack(side="left", padx=16, pady=(24, 2))

        ctk.CTkLabel(
            deco,
            text="ألوان موحدة • بطاقات نظيفة • عناصر واضحة • تجربة استخدام تجارية",
            font=ctk.CTkFont(family=FONT, size=11, weight="bold"),
            text_color=self.C["deco_subtext"],
        ).pack(side="left", padx=18, pady=(48, 0))

    # ══════════════════════════════════════════
    #             الصفحة الرئيسية
    # ══════════════════════════════════════════
    def _page_home(self):
        p = self.content
        p.grid_columnconfigure(0, weight=1)

        # ── لافتة الترحيب ──────────────────
        banner = ctk.CTkFrame(p, fg_color=self.C["soft_panel"],
                      corner_radius=20, height=120,
                      border_width=1, border_color=self.C["border"])
        banner.grid(row=1, column=0, sticky="ew", padx=20, pady=(8, 8))
        banner.grid_propagate(False)
        banner.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(
            banner, text="📲",
            font=ctk.CTkFont(size=54),
            text_color=self.C["accent"]
        ).grid(row=0, column=0, rowspan=2, padx=28)

        ctk.CTkLabel(
            banner,
            text="مرحباً بكم في مركز الهدى للموبايل",
            font=ctk.CTkFont(family=FONT, size=21, weight="bold"),
            text_color=self.C["t1"],
            justify="right",
        ).grid(row=0, column=1, sticky="e", padx=(0, 28), pady=(28, 2))

        ctk.CTkLabel(
            banner,
            text="صيانة الهواتف  •  بيع الشاشات  •  إدارة المخزون  •  الفواتير والتقارير",
            font=ctk.CTkFont(family=FONT, size=12),
            text_color=self.C["t2"],
            justify="right",
        ).grid(row=1, column=1, sticky="e", padx=(0, 28), pady=(0, 28))

        # ── إحصائيات سريعة ──────────────────
        self._sec_title(p, 2, "📊  نظرة عامة سريعة")

        sf = ctk.CTkFrame(p, fg_color="transparent")
        sf.grid(row=3, column=0, sticky="ew", padx=20, pady=(0, 4))
        sf.grid_columnconfigure((0, 1, 2, 3), weight=1)

        for col, (ic, lb, val, clr) in enumerate([
            ("📱", "أجهزة قيد الصيانة",  "12",           self.C["accent"]),
            ("✅", "صيانة مكتملة اليوم", "5",            self.C["green"]),
            ("👥", "إجمالي العملاء",      "148",          self.C["purple"]),
            ("💰", "إيرادات اليوم",       "250,000 ل.س",  self.C["orange"]),
        ]):
            self._stat_card(sf, col, ic, lb, val, clr)

        # ── إجراءات سريعة ───────────────────
        self._sec_title(p, 4, "⚡  الإجراءات السريعة")

        af = ctk.CTkFrame(p, fg_color="transparent")
        af.grid(row=5, column=0, sticky="ew", padx=20, pady=(0, 4))
        af.grid_columnconfigure((0, 1, 2, 3), weight=1)

        for col, (ic, lb, pg, clr) in enumerate([
            ("📱", "طلب صيانة جديد",  "maintenance", self.C["accent"]),
            ("🖥️", "إضافة شاشة",      "screens",     self.C["cyan"]),
            ("👥", "إضافة عميل",      "customers",   self.C["purple"]),
            ("🧾", "فاتورة جديدة",    "invoices",    self.C["green"]),
        ]):
            self._action_btn(af, col, ic, lb, pg, clr)

        # ── جدول آخر طلبات الصيانة ──────────
        self._sec_title(p, 6, "🔧  آخر طلبات الصيانة")
        self._orders_table(p, 7)

    def _sec_title(self, parent, row, text):
        ctk.CTkLabel(
            parent, text=text,
            font=ctk.CTkFont(family=FONT, size=16, weight="bold"),
            text_color=self.C["t1"],
            justify="right",
        ).grid(row=row, column=0, sticky="e", padx=26, pady=(16, 6))

    def _stat_card(self, parent, col, icon, label, value, color):
        card = ctk.CTkFrame(
            parent,
            fg_color=self.C["panel"],
            corner_radius=18,
            border_width=1,
            border_color=self.C["panel_border"],
        )
        card.grid(row=0, column=col, sticky="ew", padx=8, pady=6)
        ctk.CTkFrame(card, height=10, fg_color=self.C["shadow"],
                     corner_radius=12).pack(fill="x", padx=8, pady=(8, 0))

        # شريط لوني علوي
        ctk.CTkFrame(card, height=4, fg_color=color,
                     corner_radius=3).pack(fill="x", side="top")

        ctk.CTkLabel(card, text=icon,
                     font=ctk.CTkFont(size=36)).pack(pady=(16, 4))

        ctk.CTkLabel(card, text=value,
                     font=ctk.CTkFont(family=FONT, size=22, weight="bold"),
                     text_color=color).pack()

        ctk.CTkLabel(card, text=label,
                     font=ctk.CTkFont(family=FONT, size=12),
                     text_color=self.C["t2"],
                     wraplength=140,
                     justify="center").pack(pady=(3, 18))

    def _action_btn(self, parent, col, icon, label, page, color):
        ctk.CTkButton(
            parent,
            text=f"{icon}\n{label}",
            font=ctk.CTkFont(family=FONT, size=13, weight="bold"),
            fg_color=color,
            hover_color=self._darken(color),
            text_color="#ffffff",
            border_width=1,
            border_color=self._darken(color),
            corner_radius=18,
            height=96,
            command=lambda p=page: self._navigate(p),
        ).grid(row=0, column=col, sticky="ew", padx=8, pady=6)

    def _page_screens(self):
        p = self.content
        p.grid_columnconfigure(0, weight=1)

        banner = ctk.CTkFrame(
            p,
            fg_color=self.C["soft_panel"],
            corner_radius=18,
            border_width=1,
            border_color=self.C["border"],
            height=118,
        )
        banner.grid(row=1, column=0, sticky="ew", padx=20, pady=(8, 10))
        banner.grid_propagate(False)
        banner.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(
            banner,
            text="🖥️",
            font=ctk.CTkFont(size=54),
            text_color=self.C["accent"],
        ).grid(row=0, column=0, rowspan=2, padx=28)

        ctk.CTkLabel(
            banner,
            text="إدارة الشاشات",
            font=ctk.CTkFont(family=FONT, size=22, weight="bold"),
            text_color=self.C["t1"],
            justify="right",
        ).grid(row=0, column=1, sticky="e", padx=(0, 28), pady=(22, 4))

        ctk.CTkLabel(
            banner,
            text="تنظيم أصناف الشاشات بطريقة واضحة واحترافية مع دعم العرض في الوضعين الليلي والنهاري",
            font=ctk.CTkFont(family=FONT, size=12, weight="bold"),
            text_color=self.C["t2"],
            justify="right",
            wraplength=760,
        ).grid(row=1, column=1, sticky="e", padx=(0, 28), pady=(0, 22))

        self._sec_title(p, 2, "📦  أصناف الشاشات")

        grid = ctk.CTkFrame(p, fg_color="transparent")
        grid.grid(row=3, column=0, sticky="ew", padx=20, pady=(0, 10))
        for ci in range(4):
            grid.grid_columnconfigure(ci, weight=1)

        for idx, (brand_key, icon, title, desc, color_key) in enumerate(SCREEN_BRANDS):
            row_i = idx // 4
            col_i = idx % 4
            color = self.C[color_key]
            card = ctk.CTkFrame(
                grid,
                fg_color=self.C["panel"],
                corner_radius=18,
                border_width=1,
                border_color=self.C["panel_border"],
            )
            card.grid(row=row_i, column=col_i, sticky="nsew", padx=8, pady=8)

            ctk.CTkFrame(card, height=5, fg_color=color, corner_radius=4).pack(
                fill="x", padx=0, pady=(0, 10)
            )
            ctk.CTkLabel(
                card,
                text=icon,
                font=ctk.CTkFont(size=36),
                text_color=color,
            ).pack(pady=(6, 4))
            ctk.CTkLabel(
                card,
                text=title,
                font=ctk.CTkFont(family=FONT, size=16, weight="bold"),
                text_color=self.C["t1"],
            ).pack(padx=14)
            ctk.CTkLabel(
                card,
                text=desc,
                font=ctk.CTkFont(family=FONT, size=12),
                text_color=self.C["t2"],
                justify="center",
                wraplength=260,
            ).pack(padx=14, pady=(6, 12))
            ctk.CTkButton(
                card,
                text="فتح نافذة الشركة",
                font=ctk.CTkFont(family=FONT, size=12, weight="bold"),
                fg_color=color,
                hover_color=self._darken(color),
                text_color="#ffffff",
                corner_radius=12,
                height=36,
                command=lambda bk=brand_key: self._open_screen_brand_window(bk),
            ).pack(fill="x", padx=18, pady=(0, 16))

            self._bind_click_recursive(card, lambda _e, bk=brand_key: self._open_screen_brand_window(bk))

        note = ctk.CTkFrame(
            p,
            fg_color=self.C["card"],
            corner_radius=16,
            border_width=1,
            border_color=self.C["border"],
        )
        note.grid(row=4, column=0, sticky="ew", padx=20, pady=(0, 28))
        ctk.CTkLabel(
            note,
            text="💡 جميع الشركات أصبحت تفاعلية. انقر على أي بطاقة لفتح نافذة مستقلة للشركة والبدء بإدارة الموديلات والبحث والتفاصيل.",
            font=ctk.CTkFont(family=FONT, size=13, weight="bold"),
            text_color=self.C["t1"],
            justify="center",
            wraplength=980,
        ).pack(padx=18, pady=16)

    def _init_screen_inventory(self):
        self.screen_inventory = {}
        self.screen_window_state = {}
        self._screen_id_seq = {}

        for brand_key, _icon, _title, _desc, _color_key in SCREEN_BRANDS:
            models = []
            for idx, (model, purchase, sale, quantity) in enumerate(SCREEN_MODELS.get(brand_key, []), start=1):
                model_id = f"{brand_key}-{idx}"
                models.append({
                    "id": model_id,
                    "model": model,
                    "purchase_price": float(purchase),
                    "sale_price": float(sale),
                    "quantity": int(quantity),
                })
            self.screen_inventory[brand_key] = models
            self.screen_window_state[brand_key] = {
                "search": "",
                "selected_id": models[0]["id"] if models else None,
            }
            self._screen_id_seq[brand_key] = len(models) + 1

    def _bind_click_recursive(self, widget, callback):
        widget.bind("<Button-1>", callback)
        for child in widget.winfo_children():
            self._bind_click_recursive(child, callback)

    def _open_screen_brand_window(self, brand_key: str):
        brand_meta = next((item for item in SCREEN_BRANDS if item[0] == brand_key), None)
        if brand_meta is None:
            return

        existing = self.screen_windows.get(brand_key)
        if existing is not None and existing.winfo_exists():
            existing.deiconify()
            existing.lift()
            existing.focus_force()
            self._render_screen_brand_window(brand_key)
            return

        win = ctk.CTkToplevel(self)
        win.title(brand_meta[2])
        win.geometry("1180x760")
        win.minsize(1020, 680)
        win.configure(fg_color=self.C["bg"])
        win.protocol("WM_DELETE_WINDOW", lambda bk=brand_key: self._close_screen_brand_window(bk))
        self.screen_windows[brand_key] = win
        self._render_screen_brand_window(brand_key)

    def _close_screen_brand_window(self, brand_key: str):
        win = self.screen_windows.get(brand_key)
        if win is not None and win.winfo_exists():
            win.destroy()
        self.screen_windows.pop(brand_key, None)

    def _render_screen_brand_window(self, brand_key: str):
        win = self.screen_windows.get(brand_key)
        if win is None or not win.winfo_exists():
            return

        for child in win.winfo_children():
            child.destroy()

        brand_meta = next(item for item in SCREEN_BRANDS if item[0] == brand_key)
        _key, icon, title, desc, color_key = brand_meta
        color = self.C[color_key]
        state = self.screen_window_state[brand_key]

        root = ctk.CTkFrame(win, fg_color=self.C["bg"])
        root.pack(fill="both", expand=True, padx=18, pady=18)

        header = ctk.CTkFrame(
            root,
            fg_color="#F8FBFF",
            corner_radius=20,
            border_width=1,
            border_color=self.C["border"],
            height=120,
        )
        header.pack(fill="x", pady=(0, 14))
        header.pack_propagate(False)

        ctk.CTkLabel(
            header,
            text=icon,
            font=ctk.CTkFont(size=50),
            text_color=color,
        ).place(relx=0.04, rely=0.5, anchor="w")

        ctk.CTkLabel(
            header,
            text=title,
            font=ctk.CTkFont(family=FONT, size=24, weight="bold"),
            text_color=self.C["t1"],
            justify="right",
        ).place(relx=0.93, rely=0.34, anchor="e")

        ctk.CTkLabel(
            header,
            text=desc,
            font=ctk.CTkFont(family=FONT, size=12, weight="bold"),
            text_color=self.C["t2"],
            justify="right",
        ).place(relx=0.93, rely=0.67, anchor="e")

        toolbar = ctk.CTkFrame(
            root,
            fg_color=self.C["card"],
            corner_radius=18,
            border_width=1,
            border_color=self.C["border"],
        )
        toolbar.pack(fill="x", pady=(0, 14))
        toolbar.grid_columnconfigure(0, weight=1)

        search_entry = ctk.CTkEntry(
            toolbar,
            height=42,
            corner_radius=12,
            border_width=1,
            border_color=self.C["accent"],
            fg_color="#FFFFFF",
            text_color=self.C["t1"],
            placeholder_text=f"ابحث بسرعة داخل موديلات {title}",
            placeholder_text_color=self.C["t2"],
            font=ctk.CTkFont(family=FONT, size=13),
            justify="right",
        )
        search_entry.grid(row=0, column=0, sticky="ew", padx=(16, 8), pady=16)
        if state["search"]:
            search_entry.insert(0, state["search"])
        search_entry.bind("<KeyRelease>", lambda _e, bk=brand_key, ent=search_entry: self._set_screen_brand_search(bk, ent))

        buttons = [
            ("➕ إضافة موديل", self.C["purple"], lambda bk=brand_key: self._open_screen_model_form(bk, "add")),
            ("✏ تعديل", self.C["accent"], lambda bk=brand_key: self._edit_selected_screen_model(bk)),
            ("🗑 حذف", self.C["red"], lambda bk=brand_key: self._delete_selected_screen_model(bk)),
            ("🔍 تفاصيل", self.C["accent2"], lambda bk=brand_key: self._show_selected_screen_model_details(bk)),
        ]
        for idx, (txt, btn_color, cmd) in enumerate(buttons, start=1):
            ctk.CTkButton(
                toolbar,
                text=txt,
                width=112,
                height=40,
                fg_color=btn_color,
                hover_color=self._darken(btn_color),
                text_color="#FFFFFF",
                corner_radius=12,
                font=ctk.CTkFont(family=FONT, size=12, weight="bold"),
                command=cmd,
            ).grid(row=0, column=idx, padx=(0, 8), pady=16)

        content = ctk.CTkFrame(root, fg_color="transparent")
        content.pack(fill="both", expand=True)
        content.grid_columnconfigure(0, weight=3)
        content.grid_columnconfigure(1, weight=1)
        content.grid_rowconfigure(0, weight=1)

        table_card = ctk.CTkFrame(
            content,
            fg_color=self.C["card"],
            corner_radius=18,
            border_width=1,
            border_color=self.C["border"],
        )
        table_card.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        table_card.grid_columnconfigure((0, 1, 2, 3, 4), weight=1)
        table_card.grid_rowconfigure(1, weight=1)

        headers = ["الجهاز", "سعر الشراء", "سعر البيع", "الكمية", "المخزون"]
        for col, head in enumerate(headers):
            head_frame = ctk.CTkFrame(table_card, fg_color=self.C["accent"], corner_radius=10)
            head_frame.grid(row=0, column=col, sticky="ew", padx=6, pady=(14, 10))
            ctk.CTkLabel(
                head_frame,
                text=head,
                font=ctk.CTkFont(family=FONT, size=12, weight="bold"),
                text_color="#FFFFFF",
            ).pack(padx=10, pady=10)

        body = ctk.CTkScrollableFrame(
            table_card,
            fg_color="transparent",
            scrollbar_button_color=self.C["accent"],
            scrollbar_button_hover_color=self.C["accent2"],
        )
        body.grid(row=1, column=0, columnspan=5, sticky="nsew", padx=8, pady=(0, 10))
        body.grid_columnconfigure(0, weight=1)

        side = ctk.CTkFrame(
            content,
            fg_color=self.C["card"],
            corner_radius=18,
            border_width=1,
            border_color=self.C["border"],
        )
        side.grid(row=0, column=1, sticky="nsew")
        side.grid_columnconfigure(0, weight=1)

        state["window"] = win
        state["search_entry"] = search_entry
        state["table_body"] = body
        state["side_panel"] = side
        self._refresh_screen_brand_window(brand_key)

    def _refresh_screen_brand_window(self, brand_key: str):
        state = self.screen_window_state[brand_key]
        body = state.get("table_body")
        side = state.get("side_panel")
        if body is None or side is None:
            return

        for child in body.winfo_children():
            child.destroy()
        for child in side.winfo_children():
            child.destroy()

        models = self._get_filtered_screen_models(brand_key)
        all_models = self.screen_inventory[brand_key]
        if models and state["selected_id"] not in [item["id"] for item in models]:
            state["selected_id"] = models[0]["id"]
        if not models:
            state["selected_id"] = None

        summary = ctk.CTkFrame(side, fg_color=self.C["soft_panel"], corner_radius=16,
                               border_width=1, border_color=self.C["border"])
        summary.grid(row=0, column=0, sticky="ew", padx=14, pady=(14, 10))
        ctk.CTkLabel(
            summary,
            text="ملخص الشركة",
            font=ctk.CTkFont(family=FONT, size=15, weight="bold"),
            text_color=self.C["t1"],
        ).pack(pady=(14, 6))
        ctk.CTkLabel(
            summary,
            text=f"إجمالي الموديلات: {len(all_models)}",
            font=ctk.CTkFont(family=FONT, size=12, weight="bold"),
            text_color=self.C["accent"],
        ).pack(pady=3)
        ctk.CTkLabel(
            summary,
            text=f"نتائج البحث الحالية: {len(models)}",
            font=ctk.CTkFont(family=FONT, size=12, weight="bold"),
            text_color=self.C["accent2"],
        ).pack(pady=3)
        ctk.CTkLabel(
            summary,
            text=f"إجمالي الكميات: {sum(item['quantity'] for item in all_models)}",
            font=ctk.CTkFont(family=FONT, size=12, weight="bold"),
            text_color=self.C["green"],
        ).pack(pady=(3, 14))

        details = ctk.CTkFrame(side, fg_color=self.C["card"], corner_radius=16,
                               border_width=1, border_color=self.C["border"])
        details.grid(row=1, column=0, sticky="nsew", padx=14, pady=(0, 14))
        side.grid_rowconfigure(1, weight=1)

        selected = self._find_screen_model(brand_key, state["selected_id"]) if state["selected_id"] else None
        if selected is None:
            ctk.CTkLabel(
                details,
                text="لا يوجد موديل محدد حالياً",
                font=ctk.CTkFont(family=FONT, size=13, weight="bold"),
                text_color=self.C["t2"],
            ).pack(expand=True, pady=22)
        else:
            stock_label, stock_color = self._screen_stock_meta(selected["quantity"])
            ctk.CTkLabel(
                details,
                text="تفاصيل الموديل المحدد",
                font=ctk.CTkFont(family=FONT, size=15, weight="bold"),
                text_color=self.C["t1"],
            ).pack(pady=(16, 12))

            for label, value in [
                ("الموديل", selected["model"]),
                ("سعر الشراء", self._format_money(selected["purchase_price"])),
                ("سعر البيع", self._format_money(selected["sale_price"])),
                ("الكمية", str(selected["quantity"])),
                ("حالة المخزون", stock_label),
            ]:
                block = ctk.CTkFrame(details, fg_color=self.C["row_alt"], corner_radius=12,
                                     border_width=1, border_color=self.C["border"])
                block.pack(fill="x", padx=14, pady=5)
                ctk.CTkLabel(
                    block,
                    text=label,
                    font=ctk.CTkFont(family=FONT, size=11, weight="bold"),
                    text_color=self.C["t2"],
                ).pack(anchor="e", padx=12, pady=(10, 2))
                ctk.CTkLabel(
                    block,
                    text=value,
                    font=ctk.CTkFont(family=FONT, size=13, weight="bold"),
                    text_color=stock_color if label == "حالة المخزون" else self.C["t1"],
                ).pack(anchor="e", padx=12, pady=(0, 10))

        if not models:
            ctk.CTkLabel(
                body,
                text="لا توجد موديلات مطابقة للبحث الحالي",
                font=ctk.CTkFont(family=FONT, size=13, weight="bold"),
                text_color=self.C["t2"],
            ).grid(row=0, column=0, pady=24)
            return

        for idx, item in enumerate(models):
            row_color = "#FFFFFF" if idx % 2 == 0 else self.C["row_alt"]
            if item["id"] == state["selected_id"]:
                row_color = self.C["row_selected"]

            row = ctk.CTkFrame(body, fg_color=row_color, corner_radius=12,
                               border_width=1, border_color=self.C["border"])
            row.grid(row=idx, column=0, sticky="ew", padx=4, pady=4)
            for col in range(5):
                row.grid_columnconfigure(col, weight=1)

            stock_label, stock_color = self._screen_stock_meta(item["quantity"])
            values = [
                item["model"],
                self._format_money(item["purchase_price"]),
                self._format_money(item["sale_price"]),
                str(item["quantity"]),
                stock_label,
            ]
            for col, value in enumerate(values):
                cell = ctk.CTkLabel(
                    row,
                    text=value,
                    font=ctk.CTkFont(family=FONT, size=12, weight="bold" if col in (0, 4) else "normal"),
                    text_color=stock_color if col == 4 else self.C["t1"],
                )
                cell.grid(row=0, column=col, padx=12, pady=12)
                cell.bind("<Button-1>", lambda _e, bk=brand_key, mid=item["id"]: self._select_screen_model(bk, mid))
                cell.bind("<Double-Button-1>", lambda _e, bk=brand_key, mid=item["id"]: self._show_screen_model_details(bk, mid))
            row.bind("<Button-1>", lambda _e, bk=brand_key, mid=item["id"]: self._select_screen_model(bk, mid))
            row.bind("<Double-Button-1>", lambda _e, bk=brand_key, mid=item["id"]: self._show_screen_model_details(bk, mid))

    def _get_filtered_screen_models(self, brand_key: str):
        query = self.screen_window_state[brand_key]["search"].lower().strip()
        models = self.screen_inventory[brand_key]
        if not query:
            return list(models)
        return [item for item in models if query in item["model"].lower()]

    def _set_screen_brand_search(self, brand_key: str, entry):
        self.screen_window_state[brand_key]["search"] = entry.get().strip()
        self._refresh_screen_brand_window(brand_key)

    def _screen_stock_meta(self, quantity: int):
        if quantity <= 0:
            return "نافد", self.C["red"]
        if quantity <= 3:
            return "منخفض", self.C["orange"]
        return "متوفر", self.C["green"]

    def _format_money(self, value: float) -> str:
        return f"{value:,.0f} $"

    def _find_screen_model(self, brand_key: str, model_id: str):
        for item in self.screen_inventory[brand_key]:
            if item["id"] == model_id:
                return item
        return None

    def _select_screen_model(self, brand_key: str, model_id: str):
        self.screen_window_state[brand_key]["selected_id"] = model_id
        self._refresh_screen_brand_window(brand_key)

    def _get_selected_screen_model(self, brand_key: str):
        model_id = self.screen_window_state[brand_key].get("selected_id")
        item = self._find_screen_model(brand_key, model_id) if model_id else None
        if item is None:
            messagebox.showinfo("تنبيه", "يرجى تحديد موديل أولاً.")
        return item

    def _show_selected_screen_model_details(self, brand_key: str):
        item = self._get_selected_screen_model(brand_key)
        if item is not None:
            self._show_screen_model_details(brand_key, item["id"])

    def _show_screen_model_details(self, brand_key: str, model_id: str):
        item = self._find_screen_model(brand_key, model_id)
        if item is None:
            return

        stock_label, stock_color = self._screen_stock_meta(item["quantity"])
        win = ctk.CTkToplevel(self)
        win.title(f"تفاصيل {item['model']}")
        win.geometry("430x420")
        win.minsize(400, 380)
        win.configure(fg_color=self.C["bg"])

        card = ctk.CTkFrame(win, fg_color=self.C["card"], corner_radius=18,
                            border_width=1, border_color=self.C["border"])
        card.pack(fill="both", expand=True, padx=18, pady=18)

        ctk.CTkLabel(card, text="📱", font=ctk.CTkFont(size=42),
                     text_color=self.C["accent"]).pack(pady=(20, 8))
        ctk.CTkLabel(card, text=item["model"],
                     font=ctk.CTkFont(family=FONT, size=18, weight="bold"),
                     text_color=self.C["t1"]).pack(pady=(0, 18))

        for label, value, color in [
            ("سعر الشراء", self._format_money(item["purchase_price"]), self.C["accent"]),
            ("سعر البيع", self._format_money(item["sale_price"]), self.C["green"]),
            ("الكمية المتوفرة", str(item["quantity"]), self.C["t1"]),
            ("حالة المخزون", stock_label, stock_color),
        ]:
            box = ctk.CTkFrame(card, fg_color=self.C["row_alt"], corner_radius=12,
                               border_width=1, border_color=self.C["border"])
            box.pack(fill="x", padx=18, pady=6)
            ctk.CTkLabel(box, text=label,
                         font=ctk.CTkFont(family=FONT, size=11, weight="bold"),
                         text_color=self.C["t2"]).pack(anchor="e", padx=12, pady=(10, 2))
            ctk.CTkLabel(box, text=value,
                         font=ctk.CTkFont(family=FONT, size=14, weight="bold"),
                         text_color=color).pack(anchor="e", padx=12, pady=(0, 10))

        ctk.CTkButton(card, text="إغلاق", fg_color=self.C["muted"],
                  hover_color=self.C["muted_hover"], text_color="#FFFFFF",
                      corner_radius=12, height=38,
                      font=ctk.CTkFont(family=FONT, size=12, weight="bold"),
                      command=win.destroy).pack(pady=18)

    def _edit_selected_screen_model(self, brand_key: str):
        item = self._get_selected_screen_model(brand_key)
        if item is not None:
            self._open_screen_model_form(brand_key, "edit", item["id"])

    def _delete_selected_screen_model(self, brand_key: str):
        item = self._get_selected_screen_model(brand_key)
        if item is None:
            return
        if not messagebox.askyesno("تأكيد الحذف", f"هل تريد حذف الموديل {item['model']}؟"):
            return

        self.screen_inventory[brand_key] = [row for row in self.screen_inventory[brand_key] if row["id"] != item["id"]]
        remaining = self.screen_inventory[brand_key]
        self.screen_window_state[brand_key]["selected_id"] = remaining[0]["id"] if remaining else None
        self._refresh_screen_brand_window(brand_key)

    def _open_screen_model_form(self, brand_key: str, mode: str, model_id: str = None):
        item = self._find_screen_model(brand_key, model_id) if model_id else None
        title = "إضافة موديل جديد" if mode == "add" else "تعديل بيانات الموديل"

        win = ctk.CTkToplevel(self)
        win.title(title)
        win.geometry("480x500")
        win.minsize(440, 460)
        win.configure(fg_color=self.C["bg"])

        card = ctk.CTkFrame(win, fg_color=self.C["card"], corner_radius=18,
                            border_width=1, border_color=self.C["border"])
        card.pack(fill="both", expand=True, padx=18, pady=18)
        card.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(card, text=title,
                     font=ctk.CTkFont(family=FONT, size=18, weight="bold"),
                     text_color=self.C["t1"]).grid(row=0, column=0, sticky="e", padx=18, pady=(18, 14))

        fields = [
            ("الموديل", "model", item["model"] if item else "", "اكتب اسم الجهاز أو الموديل"),
            ("سعر الشراء", "purchase", f"{item['purchase_price']:.0f}" if item else "", "اكتب سعر الشراء"),
            ("سعر البيع", "sale", f"{item['sale_price']:.0f}" if item else "", "اكتب سعر البيع"),
            ("الكمية", "quantity", str(item["quantity"]) if item else "", "اكتب الكمية المتوفرة"),
        ]

        entries = {}
        for idx, (label, key, value, placeholder) in enumerate(fields, start=1):
            ctk.CTkLabel(card, text=label,
                         font=ctk.CTkFont(family=FONT, size=12, weight="bold"),
                         text_color=self.C["accent"]).grid(row=idx * 2 - 1, column=0, sticky="e", padx=18, pady=(0, 6))
            entry = ctk.CTkEntry(
                card,
                height=42,
                corner_radius=12,
                border_width=1,
                border_color=self.C["accent"],
                fg_color=self.C["card"],
                text_color=self.C["t1"],
                placeholder_text=placeholder,
                placeholder_text_color=self.C["t2"],
                font=ctk.CTkFont(family=FONT, size=13),
                justify="right",
            )
            entry.grid(row=idx * 2, column=0, sticky="ew", padx=18, pady=(0, 12))
            if value:
                entry.insert(0, value)
            entries[key] = entry

        buttons = ctk.CTkFrame(card, fg_color="transparent")
        buttons.grid(row=10, column=0, pady=(18, 16))

        def save_model():
            model_name = entries["model"].get().strip()
            purchase_text = entries["purchase"].get().strip()
            sale_text = entries["sale"].get().strip()
            quantity_text = entries["quantity"].get().strip()

            if not model_name:
                messagebox.showerror("بيانات ناقصة", "يرجى إدخال اسم الموديل.")
                return
            try:
                purchase_val = float(purchase_text)
                sale_val = float(sale_text)
                quantity_val = int(quantity_text)
            except ValueError:
                messagebox.showerror("قيمة غير صحيحة", "تأكد من إدخال أسعار رقمية وكمية صحيحة.")
                return

            if mode == "add":
                new_id = f"{brand_key}-{self._screen_id_seq[brand_key]}"
                self._screen_id_seq[brand_key] += 1
                self.screen_inventory[brand_key].append({
                    "id": new_id,
                    "model": model_name,
                    "purchase_price": purchase_val,
                    "sale_price": sale_val,
                    "quantity": quantity_val,
                })
                self.screen_window_state[brand_key]["selected_id"] = new_id
            else:
                item_ref = self._find_screen_model(brand_key, model_id)
                if item_ref is None:
                    messagebox.showerror("خطأ", "تعذر العثور على الموديل المطلوب.")
                    return
                item_ref["model"] = model_name
                item_ref["purchase_price"] = purchase_val
                item_ref["sale_price"] = sale_val
                item_ref["quantity"] = quantity_val
                self.screen_window_state[brand_key]["selected_id"] = item_ref["id"]

            win.destroy()
            self._refresh_screen_brand_window(brand_key)

        ctk.CTkButton(
            buttons,
            text="حفظ",
            width=120,
            height=40,
            fg_color=self.C["green"],
            hover_color=self._darken(self.C["green"]),
            text_color="#FFFFFF",
            corner_radius=12,
            font=ctk.CTkFont(family=FONT, size=12, weight="bold"),
            command=save_model,
        ).pack(side="right", padx=6)

        ctk.CTkButton(
            buttons,
            text="إلغاء",
            width=120,
            height=40,
            fg_color=self.C["muted"],
            hover_color=self.C["muted_hover"],
            text_color="#FFFFFF",
            corner_radius=12,
            font=ctk.CTkFont(family=FONT, size=12, weight="bold"),
            command=win.destroy,
        ).pack(side="right", padx=6)

    def _orders_table(self, parent, row):
        frame = ctk.CTkFrame(
            parent,
            fg_color=self.C["panel"],
            corner_radius=18,
            border_width=1,
            border_color=self.C["panel_border"],
        )
        frame.grid(row=row, column=0, sticky="ew", padx=20, pady=(0, 28))
        frame.grid_columnconfigure((0, 1, 2, 3, 4, 5), weight=1)

        toolbar = ctk.CTkFrame(frame, fg_color="transparent")
        toolbar.grid(row=0, column=0, columnspan=6, sticky="ew", padx=16, pady=(16, 10))
        toolbar.grid_columnconfigure(1, weight=1)

        sort_text = "الأحدث أولاً" if self.orders_sort_desc else "الأقدم أولاً"
        ctk.CTkButton(
            toolbar,
            text=f"فرز: {sort_text}",
            width=120,
            height=36,
            fg_color=self.C["accent"],
            hover_color=self._darken(self.C["accent"]),
            text_color="#FFFFFF",
            corner_radius=12,
            font=ctk.CTkFont(family=FONT, size=12, weight="bold"),
            command=self._toggle_orders_sort,
        ).grid(row=0, column=0, sticky="w")

        self.orders_search_entry = ctk.CTkEntry(
            toolbar,
            height=38,
            corner_radius=12,
            border_width=1,
            border_color=self.C["accent"],
            fg_color="#FFFFFF",
            text_color=self.C["t1"],
            placeholder_text="ابحث في الطلبات أو العملاء أو الأجهزة",
            placeholder_text_color=self.C["t2"],
            font=ctk.CTkFont(family=FONT, size=13),
            justify="right",
        )
        self.orders_search_entry.grid(row=0, column=1, sticky="ew", padx=(10, 0))
        if self.orders_search_text:
            self.orders_search_entry.insert(0, self.orders_search_text)
        self.orders_search_entry.bind("<KeyRelease>", self._set_orders_search)

        headers = ["الحالة", "التاريخ", "التكلفة", "الجهاز", "العميل", "رقم الطلب"]
        for j, h in enumerate(headers):
            head = ctk.CTkFrame(frame, fg_color=self.C["accent"], corner_radius=10)
            head.grid(row=1, column=j, sticky="ew", padx=6, pady=(0, 10))
            ctk.CTkLabel(
                head, text=h,
                font=ctk.CTkFont(family=FONT, size=13, weight="bold"),
                text_color="#FFFFFF",
            ).pack(padx=8, pady=10)

        sample_data = [
            ("✅ مكتملة",      "2025-01-13", "25,000 ل.س",  "Samsung S21",    "أحمد محمد",  "#0001"),
            ("🔧 قيد الصيانة", "2025-01-13", "15,000 ل.س",  "iPhone 12",      "محمد علي",   "#0002"),
            ("⏳ انتظار قطعة", "2025-01-12", "---",          "Xiaomi Note 11", "فاطمة حسن",  "#0003"),
            ("✅ مكتملة",      "2025-01-12", "45,000 ل.س",  "iPhone 13 Pro",  "خالد عمر",   "#0004"),
            ("📞 للمتابعة",    "2025-01-11", "10,000 ل.س",  "Huawei P30",     "سارة أحمد",  "#0005"),
        ]

        if self.orders_search_text:
            query = self.orders_search_text.lower()
            sample_data = [
                row_data for row_data in sample_data
                if query in " ".join(row_data).lower()
            ]

        sample_data = sorted(sample_data, key=lambda item: item[1], reverse=self.orders_sort_desc)

        if sample_data and self.selected_order_id not in [row[-1] for row in sample_data]:
            self.selected_order_id = sample_data[0][-1]

        for i, row_data in enumerate(sample_data):
            stat = row_data[0]
            status_color = (
                self.C["green"]  if "مكتملة"  in stat else
                self.C["accent"] if "قيد"      in stat else
                self.C["orange"] if "انتظار"   in stat else
                self.C["red"]    if "للمتابعة" in stat else
                self.C["t2"]
            )

            row_color = self.C["row_alt"] if i % 2 == 0 else self.C["card"]
            if row_data[-1] == self.selected_order_id:
                row_color = self.C["row_selected"]

            row_frame = ctk.CTkFrame(
                frame,
                fg_color=row_color,
                corner_radius=12,
                border_width=1,
                border_color=self.C["border"],
            )
            row_frame.grid(row=i + 2, column=0, columnspan=6, sticky="ew", padx=8, pady=4)
            for col in range(6):
                row_frame.grid_columnconfigure(col, weight=1)

            for j, val in enumerate(row_data):
                cell = ctk.CTkLabel(
                    row_frame,
                    text=val,
                    font=ctk.CTkFont(family=FONT, size=11, weight="bold" if j == 0 else "normal"),
                    text_color=status_color if j == 0 else self.C["t1"],
                )
                cell.grid(row=0, column=j, padx=16, pady=12)
                cell.bind("<Button-1>", lambda _e, oid=row_data[-1]: self._select_order(oid))

            row_frame.bind("<Button-1>", lambda _e, oid=row_data[-1]: self._select_order(oid))

        if not sample_data:
            ctk.CTkLabel(
                frame,
                text="لا توجد نتائج مطابقة للبحث الحالي",
                font=ctk.CTkFont(family=FONT, size=13, weight="bold"),
                text_color=self.C["t2"],
            ).grid(row=3, column=0, columnspan=6, pady=22)

    def _set_orders_search(self, _event=None):
        if hasattr(self, "orders_search_entry"):
            self.orders_search_text = self.orders_search_entry.get().strip()
            if self.page == "home":
                self._navigate("home", add_to_history=False)

    def _toggle_orders_sort(self):
        self.orders_sort_desc = not self.orders_sort_desc
        if self.page == "home":
            self._navigate("home", add_to_history=False)

    def _select_order(self, order_id: str):
        self.selected_order_id = order_id
        if self.page == "home":
            self._navigate("home", add_to_history=False)

    # ══════════════════════════════════════════
    #           صفحة "قيد التطوير"
    # ══════════════════════════════════════════
    def _page_placeholder(self, icon: str, title: str, sub: str):
        p = self.content
        p.grid_columnconfigure(0, weight=1)

        wrap = ctk.CTkFrame(p, fg_color="transparent")
        wrap.grid(row=1, column=0, padx=40, pady=50)
        wrap.grid_columnconfigure(0, weight=1)

        shell = ctk.CTkFrame(
            wrap,
            fg_color=self.C["card"],
            corner_radius=20,
            border_width=1,
            border_color=self.C["border"],
        )
        shell.grid(row=0, column=0, sticky="ew", padx=40)
        shell.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(shell, text=icon,
                     font=ctk.CTkFont(size=90), text_color=self.C["accent"]).grid(row=0, pady=(34, 20))

        ctk.CTkLabel(shell, text=title,
                     font=ctk.CTkFont(family=FONT, size=26, weight="bold"),
                     text_color=self.C["t1"]).grid(row=1, pady=(0, 10))

        ctk.CTkLabel(shell, text=sub,
                     font=ctk.CTkFont(family=FONT, size=13),
                     text_color=self.C["t2"],
                     justify="center").grid(row=2, pady=(0, 20), padx=20)

        ctk.CTkLabel(
            shell,
            text="🌸  📱  🌼  📱  🌸",
            font=ctk.CTkFont(size=26),
            text_color=self.C["accent2"],
        ).grid(row=3, pady=(0, 20))

        badge = ctk.CTkFrame(shell, fg_color="#EFF6FF", corner_radius=22,
                             border_width=1, border_color=self.C["accent"])
        badge.grid(row=4)
        ctk.CTkLabel(
            badge,
            text="  🚧  هذا القسم قيد التطوير — سيكون متاحاً قريباً  ",
            font=ctk.CTkFont(family=FONT, size=13, weight="bold"),
            text_color=self.C["accent"],
        ).pack(padx=26, pady=14)

        ctk.CTkLabel(shell, text="",
                     font=ctk.CTkFont(size=1)).grid(row=5, pady=(0, 28))

    # ══════════════════════════════════════════
    #            صفحة حول البرنامج
    # ══════════════════════════════════════════
    def _page_about(self):
        p = self.content
        p.grid_columnconfigure(0, weight=1)

        credit = ctk.CTkFrame(
            p,
            fg_color=self.C["soft_panel"],
            corner_radius=18,
            border_width=1,
            border_color=self.C["accent"],
        )
        credit.grid(row=1, column=0, sticky="ew", padx=56, pady=(12, 10))
        credit.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            credit,
            text="صمم البرنامج من قبل طلبة هندسة تقنيات الحاسوب - المرحلة الاولى",
            font=ctk.CTkFont(family=FONT, size=16, weight="bold"),
            text_color=self.C["accent"],
            justify="center",
        ).grid(row=0, column=0, pady=(16, 6), padx=20)

        ctk.CTkLabel(
            credit,
            text="تحت اشراف",
            font=ctk.CTkFont(family=FONT, size=16, weight="bold"),
            text_color=self.C["t1"],
            justify="center",
        ).grid(row=1, column=0, pady=(0, 2), padx=20)

        ctk.CTkLabel(
            credit,
            text="Assistant Lecturer : Abbas Yousif Hawas",
            font=ctk.CTkFont(family=FONT, size=14, weight="bold"),
            text_color=self.C["t2"],
            justify="center",
        ).grid(row=2, column=0, pady=(0, 16), padx=20)

        card = ctk.CTkFrame(
            p,
            fg_color=self.C["card"],
            corner_radius=22,
            border_width=1,
            border_color=self.C["border"],
        )
        card.grid(row=2, column=0, sticky="ew", padx=100, pady=(8, 30))
        card.grid_columnconfigure(0, weight=1)

        hero = ctk.CTkFrame(card, fg_color=self.C["soft_panel"], corner_radius=16,
                    border_width=1, border_color=self.C["border"])
        hero.grid(row=0, column=0, sticky="ew", padx=28, pady=(24, 14))
        hero.grid_columnconfigure(1, weight=1)

        icon = ctk.CTkFrame(hero, width=92, height=92, corner_radius=46,
                    fg_color=self.C["soft_panel"])
        icon.grid(row=0, column=0, padx=18, pady=16)
        icon.grid_propagate(False)
        ctk.CTkLabel(icon, text="📱",
                     font=ctk.CTkFont(size=40),
                     text_color=self.C["accent"]).place(relx=0.5, rely=0.5, anchor="center")

        ctk.CTkLabel(
            hero,
            text=APP_NAME,
            font=ctk.CTkFont(family=FONT, size=16, weight="bold"),
            text_color=self.C["t1"],
            justify="right",
        ).grid(row=0, column=1, sticky="e", padx=(6, 22), pady=(18, 4))

        ctk.CTkLabel(
            hero,
            text=f"نسخة النظام: {APP_VERSION}  |  سنة التطوير: {APP_YEAR}",
            font=ctk.CTkFont(family=FONT, size=14, weight="bold"),
            text_color=self.C["t2"],
            justify="right",
        ).grid(row=1, column=1, sticky="e", padx=(6, 22), pady=(0, 18))

        ctk.CTkFrame(card, height=1, fg_color=self.C["border"]).grid(
            row=1, column=0, sticky="ew", padx=36, pady=(4, 8))

        about_rows = [
            ("الرؤية", "تقديم إدارة دقيقة وسريعة لمراكز صيانة وبيع الهواتف المحمولة."),
            ("الوظائف", "الصيانة  •  إدارة الشاشات  •  المخزن  •  العملاء  •  الفواتير  •  التقارير"),
            ("التقنيات", "Python 3 + CustomTkinter مع تصميم عربي واضح وسهل الاستخدام."),
            ("المستخدمون", "الواجهة مهيأة لكل الحسابات: الأدمن والمشرفين حسب الصلاحيات."),
        ]
        for i, (lbl, val) in enumerate(about_rows):
            row_i = 2 + i
            item = ctk.CTkFrame(card, fg_color="#FFFFFF", corner_radius=12,
                                border_width=1, border_color=self.C["border"])
            item.grid(row=row_i, column=0, sticky="ew", padx=36, pady=6)
            item.grid_columnconfigure(0, weight=1)

            ctk.CTkLabel(
                item,
                text=lbl,
                font=ctk.CTkFont(family=FONT, size=16, weight="bold"),
                text_color=self.C["accent"],
                justify="right",
            ).grid(row=0, column=0, sticky="e", padx=14, pady=(10, 2))

            ctk.CTkLabel(
                item,
                text=val,
                font=ctk.CTkFont(family=FONT, size=14, weight="bold"),
                text_color=self.C["t1"],
                justify="right",
                wraplength=830,
            ).grid(row=1, column=0, sticky="e", padx=14, pady=(0, 10))

        ctk.CTkLabel(
            card,
            text="🌸  شكراً لاستخدامكم نظام مركز الهدى للموبايل  🌸",
            font=ctk.CTkFont(family=FONT, size=14, weight="bold"),
            text_color=self.C["accent2"],
            justify="center",
        ).grid(row=6, column=0, pady=(14, 4))

        ctk.CTkLabel(
            card,
            text=f"© {APP_YEAR}  {APP_NAME}  —  جميع الحقوق محفوظة",
            font=ctk.CTkFont(family=FONT, size=14, weight="bold"),
            text_color=self.C["t2"],
        ).grid(row=7, column=0, pady=(0, 24))

    # ══════════════════════════════════════════
    #         صفحة إدارة المشرفين (أدمن فقط)
    # ══════════════════════════════════════════
    def _page_supervisors(self):
        p = self.content
        p.grid_columnconfigure(0, weight=1)

        banner = ctk.CTkFrame(p, fg_color=self.C["soft_panel"],
                      corner_radius=16, height=80,
                      border_width=1, border_color=self.C["border"])
        banner.grid(row=1, column=0, sticky="ew", padx=20, pady=(10, 10))
        banner.grid_propagate(False)
        banner.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(
            banner,
            text="👥  إدارة المشرفين — تحديد صلاحيات الوصول",
            font=ctk.CTkFont(family=FONT, size=17, weight="bold"),
            text_color=self.C["t1"],
            justify="center",
        ).place(relx=0.5, rely=0.5, anchor="center")

        page_meta = [
            ("home",        "🏠",  "الرئيسية"),
            ("maintenance", "📱",  "الصيانة"),
            ("screens",     "🖥️", "الشاشات"),
            ("inventory",   "📦",  "المخزن"),
            ("customers",   "👥",  "العملاء"),
            ("invoices",    "🧾",  "الفواتير"),
            ("reports",     "📊",  "التقارير"),
            ("settings",    "⚙️", "الإعدادات"),
            ("about",       "❓",  "حول البرنامج"),
        ]

        for idx, (sup_key, sup_data) in enumerate(SUPERVISORS.items()):
            card = ctk.CTkFrame(
                p, fg_color=self.C["card"], corner_radius=16,
                border_width=1, border_color=self.C["border"])
            card.grid(row=idx + 2, column=0, sticky="ew", padx=20, pady=6)
            card.grid_columnconfigure(1, weight=1)

            # بطاقة معلومات المشرف
            info = ctk.CTkFrame(card, fg_color=self.C["soft_panel"],
                                corner_radius=12, width=155,
                                border_width=1, border_color=self.C["border"])
            info.grid(row=0, column=0, sticky="ns", padx=(14, 10), pady=14)
            info.grid_propagate(False)
            ctk.CTkLabel(info, text="👤",
                         font=ctk.CTkFont(size=30),
                         text_color=self.C["accent"]).pack(pady=(16, 4))
            ctk.CTkLabel(info, text=sup_data["name"],
                         font=ctk.CTkFont(family=FONT, size=14, weight="bold"),
                         text_color=self.C["t1"]).pack()
            ctk.CTkLabel(info, text=f"مشرف #{idx + 1}",
                         font=ctk.CTkFont(family=FONT, size=11),
                         text_color=self.C["t2"]).pack(pady=(2, 16))

            # منطقة مفاتيح صلاحيات الصفحات
            pf = ctk.CTkFrame(card, fg_color="transparent")
            pf.grid(row=0, column=1, sticky="nsew", padx=(0, 14), pady=14)
            for ci in range(3):
                pf.grid_columnconfigure(ci, weight=1)

            for pi, (pg_key, pg_icon, pg_label) in enumerate(page_meta):
                row_i = pi // 3
                col_i = pi % 3
                cell = ctk.CTkFrame(pf, fg_color="#FFFFFF", corner_radius=10,
                                    border_width=1, border_color=self.C["border"])
                cell.grid(row=row_i, column=col_i, padx=3, pady=3, sticky="ew")
                sw = ctk.CTkSwitch(
                    cell,
                    text=f"{pg_icon} {pg_label}",
                    font=ctk.CTkFont(family=FONT, size=11),
                    text_color=self.C["t1"],
                    progress_color=self.C["green"],
                    button_color=self.C["accent"],
                    button_hover_color=self.C["accent2"],
                )
                sw.configure(
                    command=lambda sk=sup_key, pk=pg_key, s=sw:
                        self._toggle_sup_page(sk, pk, s)
                )
                if pg_key in sup_data["pages"]:
                    sw.select()
                else:
                    sw.deselect()
                sw.pack(padx=8, pady=8)

    def _toggle_sup_page(self, sup_key: str, page_key: str, switch) -> None:
        """تفعيل أو إلغاء صلاحية صفحة معينة لمشرف معين."""
        if switch.get():
            SUPERVISORS[sup_key]["pages"].add(page_key)
        else:
            SUPERVISORS[sup_key]["pages"].discard(page_key)

    def _logout(self):
        """تسجيل الخروج والعودة إلى واجهة تسجيل الدخول."""
        self.logged_in    = False
        self.current_user = ""
        self.is_admin     = False
        self.sup_key      = None
        self._clk_stop.set()
        self._build_login()

    # ── أداة: تغميق اللون للـ hover ──────────
    @staticmethod
    def _darken(hex_color: str) -> str:
        h = hex_color.lstrip("#")
        r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
        return f"#{max(0, r - 32):02x}{max(0, g - 32):02x}{max(0, b - 32):02x}"


# ════════════════════════════════════════════════════════════
#                         التشغيل
# ════════════════════════════════════════════════════════════

if __name__ == "__main__":
    app = HudaApp()
    app.mainloop()
