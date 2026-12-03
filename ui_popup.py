import tkinter as tk
from tkinter import ttk, font as tkfont
from pathlib import Path
from datetime import timedelta


def _get_clean_font(root: tk.Tk) -> str:
    """Memilih font modern terbaik yang tersedia di sistem operasi."""
    available = set(tkfont.families(root))
    preferred = [
        "Segoe UI Variable Text",
        "Segoe UI",
        "SF Pro Text",
        "Inter",
        "Helvetica Neue",
        "Roboto",
        "Arial",
    ]
    for name in preferred:
        if name in available:
            return name
    return "TkDefaultFont"


def _truncate_filename(filename: str, max_length: int = 55) -> str:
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
    Menampilkan jendela pop-up modern untuk menentukan nasib file baru.

    Parameter sesuai kontrak modul:
    - root: instance utama tk.Tk()
    - file_path: pathlib.Path menuju file yang baru diunduh
    - durations: dict mapping label durasi -> datetime.timedelta
    - callback: fungsi penerima dict {"pilihan": str, "durasi": timedelta | None}
    """
    # --- Palet Warna Neutral Modern ---
    BG_WINDOW = "#F7F8FA"       # Latar belakang netral hangat
    BG_SURFACE = "#FFFFFF"      # Putih bersih untuk kartu
    BORDER_COLOR = "#E2E8F0"    # Garis batas tipis & rapi
    TEXT_PRIMARY = "#0F172A"    # Hitam-slate pekat untuk keterbacaan maksimal
    TEXT_SECONDARY = "#64748B"  # Abu-abu slate untuk teks pendukung
    TEXT_DANGER = "#DC2626"     # Merah lembut untuk pesan validasi
    ACCENT_BG = "#1E293B"       # Slate gelap untuk aksi utama
    ACCENT_HOVER = "#0F172A"    # Lebih gelap saat diarahkan kursor
    BTN_SEC_BG = "#FFFFFF"      # Tombol sekunder putih bersih
    BTN_SEC_HOVER = "#F1F5F9"   # Abu-abu lembut saat hover

    FONT_FAMILY = _get_clean_font(root)

    # Buat jendela pop-up
    popup = tk.Toplevel(root)
    popup.title("Konfirmasi Unduhan Baru")
    popup.configure(bg=BG_WINDOW)
    popup.resizable(False, False)

    # Selalu di atas & fokus sesuai spesifikasi dokumen proyek
    popup.attributes("-topmost", True)
    popup.lift()
    popup.focus_force()

    # --- Styling TTK ---
    style = ttk.Style(popup)
    if "clam" in style.theme_names():
        style.theme_use("clam")

    # Padding internal disesuaikan agar tinggi combobox sejajar presisi dengan tombol
    style.configure(
        "Modern.TCombobox",
        fieldbackground=BG_SURFACE,
        background="#F1F5F9",
        foreground=TEXT_PRIMARY,
        bordercolor=BORDER_COLOR,
        lightcolor=BORDER_COLOR,
        darkcolor=BORDER_COLOR,
        arrowcolor=TEXT_PRIMARY,
        padding=(10, 8),
    )
    style.map(
        "Modern.TCombobox",
        fieldbackground=[("readonly", BG_SURFACE)],
        selectbackground=[("readonly", BG_SURFACE)],
        selectforeground=[("readonly", TEXT_PRIMARY)],
    )

    # --- Helper Penutup & Pengirim Callback ---
    is_resolved = False

    def submit_choice(pilihan: str, durasi: timedelta | None = None):
        nonlocal is_resolved
        if is_resolved:
            return
        is_resolved = True
        popup.destroy()
        callback({"pilihan": pilihan, "durasi": durasi})

    # Perilaku tombol X dianggap "Tanyakan Lagi Nanti"
    popup.protocol("WM_DELETE_WINDOW", lambda: submit_choice("tanya_lagi", None))

    # --- Container Utama ---
    main_frame = tk.Frame(popup, bg=BG_WINDOW, padx=26, pady=24)
    main_frame.pack(fill="both", expand=True)

    # Judul & Subjudul
    tk.Label(
        main_frame,
        text="File Baru Selesai Diunduh",
        font=(FONT_FAMILY, 14, "bold"),
        fg=TEXT_PRIMARY,
        bg=BG_WINDOW,
        anchor="w",
    ).pack(fill="x")

    tk.Label(
        main_frame,
        text="Pilih tindakan yang akan diterapkan pada file berikut:",
        font=(FONT_FAMILY, 9),
        fg=TEXT_SECONDARY,
        bg=BG_WINDOW,
        anchor="w",
    ).pack(fill="x", pady=(3, 14))

    # --- Kartu Detail File ---
    file_card = tk.Frame(
        main_frame,
        bg=BG_SURFACE,
        highlightbackground=BORDER_COLOR,
        highlightthickness=1,
        padx=14,
        pady=12,
    )
    file_card.pack(fill="x", pady=(0, 18))

    display_name = _truncate_filename(file_path.name, max_length=55)
    tk.Label(
        file_card,
        text=display_name,
        font=(FONT_FAMILY, 10, "bold"),
        fg=TEXT_PRIMARY,
        bg=BG_SURFACE,
        anchor="w",
    ).pack(fill="x")

    tk.Label(
        file_card,
        text=str(file_path.parent),
        font=(FONT_FAMILY, 8),
        fg=TEXT_SECONDARY,
        bg=BG_SURFACE,
        anchor="w",
    ).pack(fill="x", pady=(3, 0))

    # --- Bagian 1: Hapus Otomatis (Preset & Custom) ---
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

    # Baris Dropdown + Tombol Hapus Otomatis (grid dengan uniform/sticky="ns" agar tinggi sama persis)
    auto_row = tk.Frame(main_frame, bg=BG_WINDOW)
    auto_row.pack(fill="x")
    auto_row.columnconfigure(1, weight=1)

    combo_durasi = ttk.Combobox(
        auto_row,
        textvariable=selected_duration,
        values=duration_labels,
        state="readonly",
        style="Modern.TCombobox",
        font=(FONT_FAMILY, 9, "bold"),
        width=21,
    )
    combo_durasi.grid(row=0, column=0, sticky="ns", padx=(0, 10))

    # --- Panel Input Durasi Custom (Tersembunyi secara default) ---
    custom_panel = tk.Frame(
        main_frame,
        bg=BG_SURFACE,
        highlightbackground=BORDER_COLOR,
        highlightthickness=1,
        padx=12,
        pady=10,
    )

    custom_inner = tk.Frame(custom_panel, bg=BG_SURFACE)
    custom_inner.pack(fill="x")

    tk.Label(
        custom_inner,
        text="Hapus dalam:",
        font=(FONT_FAMILY, 9, "bold"),
        fg=TEXT_SECONDARY,
        bg=BG_SURFACE,
    ).pack(side="left", padx=(0, 8))

    custom_val_var = tk.StringVar(value="3")
    entry_custom = tk.Entry(
        custom_inner,
        textvariable=custom_val_var,
        font=(FONT_FAMILY, 9, "bold"),
        fg=TEXT_PRIMARY,
        bg=BG_WINDOW,
        relief="flat",
        highlightbackground=BORDER_COLOR,
        highlightthickness=1,
        width=8,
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
        style="Modern.TCombobox",
        font=(FONT_FAMILY, 9, "bold"),
        width=10,
    )
    combo_unit.pack(side="left")

    lbl_error = tk.Label(
        custom_panel,
        text="",
        font=(FONT_FAMILY, 8),
        fg=TEXT_DANGER,
        bg=BG_SURFACE,
        anchor="w",
    )

    def update_window_geometry():
        """Menyesuaikan tinggi jendela secara otomatis agar layout selalu rapi."""
        popup.update_idletasks()
        req_w = 490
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
            custom_td = timedelta(**{unit_key: amount})
            submit_choice("hapus", custom_td)
        else:
            submit_choice("hapus", durations.get(chosen_label))

    btn_auto = tk.Button(
        auto_row,
        text="Hapus Otomatis Setelah Durasi",
        font=(FONT_FAMILY, 9, "bold"),
        fg="#FFFFFF",
        bg=ACCENT_BG,
        activebackground=ACCENT_HOVER,
        activeforeground="#FFFFFF",
        relief="flat",
        cursor="hand2",
        padx=14,
        pady=8,
        command=on_auto_delete,
    )
    btn_auto.grid(row=0, column=1, sticky="nsew")
    btn_auto.bind("<Enter>", lambda e: btn_auto.config(bg=ACCENT_HOVER))
    btn_auto.bind("<Leave>", lambda e: btn_auto.config(bg=ACCENT_BG))

    # --- Garis Pemisah Tipis ---
    separator = tk.Frame(main_frame, bg=BORDER_COLOR, height=1)
    separator.pack(fill="x", pady=18)

    # --- Bagian 2: Opsi Lainnya (Simpan Permanen & Tanyakan Lagi Nanti) ---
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
            highlightbackground=BORDER_COLOR,
            highlightthickness=1,
            relief="flat",
            cursor="hand2",
            padx=12,
            pady=8,
            command=cmd,
        )
        btn.bind("<Enter>", lambda e: btn.config(bg=BTN_SEC_HOVER))
        btn.bind("<Leave>", lambda e: btn.config(bg=BTN_SEC_BG))
        return btn

    btn_perm = create_secondary_button(
        bottom_row,
        "Simpan Permanen",
        lambda: submit_choice("permanen", None),
    )
    btn_perm.pack(side="left", fill="x", expand=True, padx=(0, 6))

    btn_later = create_secondary_button(
        bottom_row,
        "Tanyakan Lagi Nanti",
        lambda: submit_choice("tanya_lagi", None),
    )
    btn_later.pack(side="left", fill="x", expand=True, padx=(6, 0))

    # Hitung & posisikan ukuran awal jendela secara presisi
    update_window_geometry()


# ==============================================================================
# BLOK UJI COBA MANDIRI (Bisa langsung di-run untuk mengetes GUI)
# ==============================================================================
if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()

    # Mengaktifkan High-DPI scaling di Windows agar font tajam dan tidak buram
    try:
        from ctypes import windll
        windll.shcore.SetProcessDpiAwareness(1)
    except Exception:
        pass

    DURATIONS = {
        "15 Detik (Demo)": timedelta(seconds=15),
        "1 Hari": timedelta(days=1),
        "1 Minggu": timedelta(weeks=1),
        "1 Bulan (30 hari)": timedelta(days=30),
        "1 Tahun (365 hari)": timedelta(days=365),
    }

    sample_files = [
        Path.home() / "Downloads" / "materi_kuliah.pdf",
        Path.home() / "Downloads" / "foto_kegiatan.jpg",
    ]

    def process_next(index: int = 0):
        if index >= len(sample_files):
            print("Semua file contoh selesai diuji.")
            root.destroy()
            return

        current_file = sample_files[index]

        def handle_result(result: dict):
            print(f"File   : {current_file.name}")
            print(f"Hasil  : {result}\n")
            root.after(300, lambda: process_next(index + 1))

        ask_user(root, current_file, DURATIONS, handle_result)

    root.after(100, lambda: process_next(0))
    root.mainloop()
