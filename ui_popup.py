import tkinter as tk
from tkinter import ttk, font as tkfont
from pathlib import Path
from datetime import timedelta
import platform


def _get_modern_font(root: tk.Tk) -> str:
    """Memilih font modern & bersih (menghindari font kaku/comic)."""
    available = set(tkfont.families(root))
    preferred = [
        "Bahnschrift",              # Geometris modern futuristik (Windows 10/11)
        "Segoe UI Variable Text",
        "Segoe UI Semibold",
        "Inter",
        "SF Pro Display",
        "Roboto",
        "Segoe UI",
    ]
    for name in preferred:
        if name in available:
            return name
    return "TkDefaultFont"


def _enable_high_dpi_awareness():
    """Mengaktifkan High-DPI scaling di Windows agar font tajam dan tidak pecah."""
    if platform.system() == "Windows":
        try:
            from ctypes import windll
            windll.shcore.SetProcessDpiAwareness(1)
        except Exception:
            pass


def _truncate_filename(filename: str, max_length: int = 50) -> str:
    """Memotong nama file jika terlalu panjang dengan menyisakan ekstensi."""
    if len(filename) <= max_length:
        return filename
    path_obj = Path(filename)
    ext = path_obj.suffix
    stem = path_obj.stem
    keep_len = max(10, max_length - len(ext) - 3)
    return f"{stem[:keep_len]}...{ext}"


def ask_user(root: tk.Tk, file_path: Path, durations: dict[str, timedelta], callback):
    """
    Menampilkan jendela pop-up modern dengan Custom Title Bar (tanpa header putih Windows)
    dan kontras warna tinggi agar tidak ada elemen yang nyaru.
    """
    # --- Palet Warna Modern Kontras Tinggi (Anti-Nyaru) ---
    BG_OUTER_BORDER = "#D6D3D1"
    BG_TITLEBAR = "#FDFCFB"
    BG_WINDOW = "#F7F5F2"
    BG_CARD = "#FFFFFF"
    BG_INPUT = "#FFFFFF"
    BORDER_SUBTLE = "#D6D3D1"
    TEXT_PRIMARY = "#1C1917"
    TEXT_SECONDARY = "#57534E"
    TEXT_DANGER = "#DC2626"
    ACCENT_BG = "#292524"
    ACCENT_HOVER = "#44403C"
    ACCENT_TEXT = "#FFFFFF"
    BTN_SEC_BG = "#FFFFFF"
    BTN_SEC_HOVER = "#F5F5F4"

    FONT_FAMILY = _get_modern_font(root)

    # Buat jendela pop-up tanpa title bar putih bawaan Windows
    popup = tk.Toplevel(root)
    popup.overrideredirect(True)
    popup.configure(bg=BG_OUTER_BORDER)
    popup.attributes("-topmost", True)
    popup.lift()
    popup.focus_force()

    # --- Styling TTK (Dropdown Anti-Nyaru) ---
    style = ttk.Style(popup)
    if "clam" in style.theme_names():
        style.theme_use("clam")

    style.configure(
        "Futuristic.TCombobox",
        fieldbackground=BG_INPUT,
        background="#334155",        # Tombol panah kontras dengan kotak input
        foreground=TEXT_PRIMARY,
        bordercolor=BORDER_SUBTLE,
        lightcolor=BORDER_SUBTLE,
        darkcolor=BORDER_SUBTLE,
        arrowcolor=ACCENT_BG,        # Panah berwarna cyan agar terlihat jelas
        padding=(10, 8),
    )
    style.map(
        "Futuristic.TCombobox",
        fieldbackground=[("readonly", BG_INPUT)],
        selectbackground=[("readonly", BG_INPUT)],
        selectforeground=[("readonly", TEXT_PRIMARY)],
    )

    # Styling warna daftar pilihan dropdown saat dibuka (supaya tidak putih silau/nyaru)
    popup.option_add("*TCombobox*Listbox.background", BG_CARD)
    popup.option_add("*TCombobox*Listbox.foreground", TEXT_PRIMARY)
    popup.option_add("*TCombobox*Listbox.selectBackground", ACCENT_BG)
    popup.option_add("*TCombobox*Listbox.selectForeground", ACCENT_TEXT)
    popup.option_add("*TCombobox*Listbox.font", (FONT_FAMILY, 9, "bold"))

    # --- Helper Penutup & Pengirim Callback ---
    is_resolved = False

    def submit_choice(pilihan: str, durasi: timedelta | None = None):
        nonlocal is_resolved
        if is_resolved:
            return
        is_resolved = True
        popup.destroy()
        callback({"pilihan": pilihan, "durasi": durasi})

    # --- Frame Bingkai Luar (1px Border Menyala) ---
    outer_frame = tk.Frame(popup, bg=BG_WINDOW)
    outer_frame.pack(fill="both", expand=True, padx=1, pady=1)

    # --- Custom Title Bar (Pengganti Bar Putih Windows) ---
    title_bar = tk.Frame(outer_frame, bg=BG_TITLEBAR, height=36)
    title_bar.pack(fill="x")
    title_bar.pack_propagate(False)

    lbl_app = tk.Label(
        title_bar,
        text="  ●  AUTO-DELETE DOWNLOADS",
        font=(FONT_FAMILY, 8, "bold"),
        fg=ACCENT_BG,
        bg=BG_TITLEBAR,
    )
    lbl_app.pack(side="left", padx=8)

    # Tombol Close '✕' di pojok kanan atas (Dianggap "Tanyakan Lagi Nanti")
    btn_close = tk.Button(
        title_bar,
        text="✕",
        font=("Segoe UI", 10, "bold"),
        fg=TEXT_SECONDARY,
        bg=BG_TITLEBAR,
        activebackground="#E11D48",
        activeforeground="#FFFFFF",
        relief="flat",
        bd=0,
        width=4,
        cursor="hand2",
        command=lambda: submit_choice("tanya_lagi", None),
    )
    btn_close.pack(side="right", fill="y")
    btn_close.bind("<Enter>", lambda e: btn_close.config(bg="#E11D48", fg="#FFFFFF"))
    btn_close.bind("<Leave>", lambda e: btn_close.config(bg=BG_TITLEBAR, fg=TEXT_SECONDARY))

    # Fitur Drag/Geser Jendela dari Custom Title Bar
    drag_data = {"x": 0, "y": 0}

    def start_move(event):
        drag_data["x"] = event.x
        drag_data["y"] = event.y

    def do_move(event):
        x = popup.winfo_x() + (event.x - drag_data["x"])
        y = popup.winfo_y() + (event.y - drag_data["y"])
        popup.geometry(f"+{x}+{y}")

    title_bar.bind("<Button-1>", start_move)
    title_bar.bind("<B1-Motion>", do_move)
    lbl_app.bind("<Button-1>", start_move)
    lbl_app.bind("<B1-Motion>", do_move)

    # --- Konten Utama ---
    main_frame = tk.Frame(outer_frame, bg=BG_WINDOW, padx=24, pady=20)
    main_frame.pack(fill="both", expand=True)

    tk.Label(
        main_frame,
        text="File Baru Selesai Diunduh",
        font=(FONT_FAMILY, 15, "bold"),
        fg=TEXT_PRIMARY,
        bg=BG_WINDOW,
        anchor="w",
    ).pack(fill="x")

    tk.Label(
        main_frame,
        text="Tentukan tindakan untuk file yang baru saja diunduh:",
        font=(FONT_FAMILY, 9),
        fg=TEXT_SECONDARY,
        bg=BG_WINDOW,
        anchor="w",
    ).pack(fill="x", pady=(2, 14))

    # --- Kartu Info File (Kontras Jelas dari Background) ---
    file_card = tk.Frame(
        main_frame,
        bg=BG_CARD,
        highlightbackground=BORDER_SUBTLE,
        highlightthickness=1,
        padx=14,
        pady=12,
    )
    file_card.pack(fill="x", pady=(0, 18))

    display_name = _truncate_filename(file_path.name, max_length=50)
    tk.Label(
        file_card,
        text=display_name,
        font=(FONT_FAMILY, 10, "bold"),
        fg=TEXT_PRIMARY,
        bg=BG_CARD,
        anchor="w",
    ).pack(fill="x")

    tk.Label(
        file_card,
        text=str(file_path.parent),
        font=(FONT_FAMILY, 8),
        fg=TEXT_SECONDARY,
        bg=BG_CARD,
        anchor="w",
    ).pack(fill="x", pady=(3, 0))

    # --- Bagian 1: Hapus Otomatis ---
    tk.Label(
        main_frame,
        text="Jadwalkan Hapus Otomatis",
        font=(FONT_FAMILY, 9, "bold"),
        fg=TEXT_PRIMARY,
        bg=BG_WINDOW,
        anchor="w",
    ).pack(fill="x", pady=(0, 6))

    CUSTOM_OPTION_LABEL = "Custom (Atur sendiri)..."
    duration_labels = list(durations.keys()) + [CUSTOM_OPTION_LABEL]
    default_label = "1 Minggu" if "1 Minggu" in durations else duration_labels[0]
    selected_duration = tk.StringVar(value=default_label)

    auto_row = tk.Frame(main_frame, bg=BG_WINDOW)
    auto_row.pack(fill="x")
    auto_row.columnconfigure(1, weight=1)

    combo_durasi = ttk.Combobox(
        auto_row,
        textvariable=selected_duration,
        values=duration_labels,
        state="readonly",
        style="Futuristic.TCombobox",
        font=(FONT_FAMILY, 9, "bold"),
        width=20,
    )
    combo_durasi.grid(row=0, column=0, sticky="ns", padx=(0, 10))

    # --- Panel Custom Durasi ---
    custom_panel = tk.Frame(
        main_frame,
        bg=BG_CARD,
        highlightbackground=BORDER_SUBTLE,
        highlightthickness=1,
        padx=12,
        pady=10,
    )

    custom_inner = tk.Frame(custom_panel, bg=BG_CARD)
    custom_inner.pack(fill="x")

    tk.Label(
        custom_inner,
        text="Hapus dalam:",
        font=(FONT_FAMILY, 9, "bold"),
        fg=TEXT_SECONDARY,
        bg=BG_CARD,
    ).pack(side="left", padx=(0, 8))

    custom_val_var = tk.StringVar(value="3")
    entry_custom = tk.Entry(
        custom_inner,
        textvariable=custom_val_var,
        font=(FONT_FAMILY, 9, "bold"),
        fg=TEXT_PRIMARY,
        bg=BG_WINDOW,
        insertbackground=ACCENT_BG,
        relief="flat",
        highlightbackground=ACCENT_BG,
        highlightthickness=1,
        width=7,
        justify="center",
    )
    entry_custom.pack(side="left", ipady=5, padx=(0, 8))

    UNIT_MAP = {
        "Detik": "seconds",
        "Menit": "minutes",
        "Jam": "hours",
        "Hari": "days",
    }
    custom_unit_var = tk.StringVar(value="Hari")
    combo_unit = ttk.Combobox(
        custom_inner,
        textvariable=custom_unit_var,
        values=list(UNIT_MAP.keys()),
        state="readonly",
        style="Futuristic.TCombobox",
        font=(FONT_FAMILY, 9, "bold"),
        width=10,
    )
    combo_unit.pack(side="left")

    lbl_error = tk.Label(
        custom_panel,
        text="",
        font=(FONT_FAMILY, 8, "bold"),
        fg=TEXT_DANGER,
        bg=BG_CARD,
        anchor="w",
    )

    def update_window_geometry():
        popup.update_idletasks()
        req_w = 540
        req_h = popup.winfo_reqheight()
        screen_w = popup.winfo_screenwidth()
        screen_h = popup.winfo_screenheight()
        pos_x = (screen_w // 2) - (req_w // 2)
        pos_y = (screen_h // 2) - (req_h // 2)
        popup.geometry(f"{req_w}x{req_h}+{pos_x}+{pos_y}")

    def on_duration_change(event=None):
        if selected_duration.get() == CUSTOM_OPTION_LABEL:
            custom_panel.pack(fill="x", pady=(10, 0), after=auto_row)
            entry_custom.focus_set()
            entry_custom.select_range(0, tk.END)
        else:
            lbl_error.pack_forget()
            custom_panel.pack_forget()
        update_window_geometry()

    combo_durasi.bind("<<ComboboxSelected>>", on_duration_change)

    def on_auto_delete():
        chosen_label = selected_duration.get()
        if chosen_label == CUSTOM_OPTION_LABEL:
            raw_val = custom_val_var.get().strip()
            if not raw_val.isdigit() or int(raw_val) <= 0:
                lbl_error.config(text="Masukkan angka bulat lebih dari 0.")
                lbl_error.pack(fill="x", pady=(6, 0))
                update_window_geometry()
                return
            amount = int(raw_val)
            unit_key = UNIT_MAP[custom_unit_var.get()]
            submit_choice("hapus", timedelta(**{unit_key: amount}))
        else:
            submit_choice("hapus", durations.get(chosen_label))

    btn_auto = tk.Button(
        auto_row,
        text="Hapus Otomatis Setelah Durasi",
        font=(FONT_FAMILY, 9, "bold"),
        fg=ACCENT_TEXT,
        bg=ACCENT_BG,
        activebackground=ACCENT_HOVER,
        activeforeground=ACCENT_TEXT,
        relief="flat",
        cursor="hand2",
        padx=14,
        pady=9,
        command=on_auto_delete,
    )
    btn_auto.grid(row=0, column=1, sticky="nsew")
    btn_auto.bind("<Enter>", lambda e: btn_auto.config(bg=ACCENT_HOVER))
    btn_auto.bind("<Leave>", lambda e: btn_auto.config(bg=ACCENT_BG))

    # --- Garis Pemisah ---
    tk.Frame(main_frame, bg=BORDER_SUBTLE, height=1).pack(fill="x", pady=18)

    # --- Bagian 2: Opsi Lainnya ---
    bottom_row = tk.Frame(main_frame, bg=BG_WINDOW)
    bottom_row.pack(fill="x")

    def create_secondary_button(parent, text, cmd):
        btn = tk.Button(
            parent,
            text=text,
            font=(FONT_FAMILY, 9, "bold"),
            fg=TEXT_PRIMARY,
            bg=BTN_SEC_BG,
            activebackground=BTN_SEC_HOVER,
            activeforeground=TEXT_PRIMARY,
            highlightbackground=BORDER_SUBTLE,
            highlightthickness=1,
            relief="flat",
            cursor="hand2",
            padx=12,
            pady=9,
            command=cmd,
        )
        btn.bind("<Enter>", lambda e: btn.config(bg=BTN_SEC_HOVER))
        btn.bind("<Leave>", lambda e: btn.config(bg=BTN_SEC_BG))
        return btn

    create_secondary_button(
        bottom_row,
        "Simpan Permanen",
        lambda: submit_choice("permanen", None),
    ).pack(side="left", fill="x", expand=True, padx=(0, 6))

    create_secondary_button(
        bottom_row,
        "Tanyakan Lagi Nanti",
        lambda: submit_choice("tanya_lagi", None),
    ).pack(side="left", fill="x", expand=True, padx=(6, 0))

    update_window_geometry()


# ==============================================================================
# BLOK UJI COBA MANDIRI
# ==============================================================================
if __name__ == "__main__":
    _enable_high_dpi_awareness()
    demo_root = tk.Tk()
    demo_root.withdraw()

    DURATIONS = {
        "1 Hari": timedelta(days=1),
        "1 Minggu": timedelta(weeks=1),
        "1 Bulan (30 hari)": timedelta(days=30),
        "1 Tahun (365 hari)": timedelta(days=365),
    }

    sample_files = [
        Path.home() / "Downloads" / "materi_kuliah.pdf",
        Path.home() / "Downloads" / "foto_kegiatan.jpg",
    ]

    def process_demo(index: int = 0):
        if index >= len(sample_files):
            print("Semua file contoh selesai diuji.")
            demo_root.destroy()
            return

        current_file = sample_files[index]

        def handle_result(res: dict):
            print(f"File  : {current_file.name}")
            print(f"Hasil : {res}\n")
            demo_root.after(250, lambda: process_demo(index + 1))

        ask_user(demo_root, current_file, DURATIONS, handle_result)

    demo_root.after(100, process_demo)
    demo_root.mainloop()