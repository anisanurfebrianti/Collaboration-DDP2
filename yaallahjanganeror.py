import ctypes
import sys
import tkinter as tk
from tkinter import messagebox


class UIManager:
    # ==========================================
    # TEMA PANDA FASILKOM UI - LASKAR BIRU MERAH
    # ==========================================
    BG = "#0B1320"
    SURFACE = "#131F33"
    CARD_BORDER = "#243652"
    BLUE = "#1565C0"
    BLUE_HOVER = "#1E78DE"
    RED = "#B8293D"
    RED_HOVER = "#D1364B"
    CYAN = "#0E7490"
    CYAN_HOVER = "#148BA8"
    SLATE = "#213047"
    SLATE_HOVER = "#2C3F5E"
    GREEN = "#18866C"
    GREEN_HOVER = "#209E80"
    WHITE = "#FFFFFF"
    MUTED = "#B8C7DC"
    ACCENT_BLUE = "#38BDF8"

    def __init__(self, root):
        self.root = root

    # ==========================================
    # GELAPKAN TITLE BAR WINDOWS AGAR SENADA
    # ==========================================
    def _atur_titlebar_gelap(self, window):
        if sys.platform != "win32":
            return
        try:
            window.update_idletasks()
            hwnd = ctypes.windll.user32.GetParent(window.winfo_id())
            ctypes.windll.dwmapi.DwmSetWindowAttribute(
                hwnd, 20, ctypes.byref(ctypes.c_int(1)), ctypes.sizeof(ctypes.c_int)
            )
            ctypes.windll.dwmapi.DwmSetWindowAttribute(
                hwnd, 35, ctypes.byref(ctypes.c_int(0x0020130B)), ctypes.sizeof(ctypes.c_int)
            )
            ctypes.windll.dwmapi.DwmSetWindowAttribute(
                hwnd, 36, ctypes.byref(ctypes.c_int(0x00FFFFFF)), ctypes.sizeof(ctypes.c_int)
            )
        except Exception:
            pass

    # ==========================================
    # HEADER DENGAN ILUSTRASI KARAKTER PANDA (MINI)
    # ==========================================
    def buat_header(self, parent, judul, subjudul, mode="detect"):
        width = 360
        height = 100

        canvas = tk.Canvas(
            parent,
            width=width,
            height=height,
            bg=self.BG,
            highlightthickness=0
        )
        canvas.pack(fill="x")

        # Latar belakang gradasi / aksen diagonal merah-biru
        canvas.create_rectangle(0, 0, width, height - 3, fill="#0D192B", outline="")
        canvas.create_polygon(0, 0, 155, 0, 85, height - 3, 0, height - 3, fill="#112A4E", outline="")
        canvas.create_polygon(width, 0, width - 40, 0, width - 105, height - 3, width - 65, height - 3, fill="#8F1D2C", outline="")
        canvas.create_polygon(width, 0, width, 50, width - 52, height - 3, width - 72, height - 3, fill="#1565C0", outline="")

        # Garis aksen horizontal bawah (biru di kiri, merah di kanan)
        canvas.create_rectangle(0, height - 3, width - 72, height, fill="#2563EB", outline="")
        canvas.create_rectangle(width - 72, height - 3, width, height, fill="#DC2626", outline="")

        # ==========================================
        # ILUSTRASI KARAKTER PANDA (SKALA MINI)
        # ==========================================
        outline_dark = "#0F172A"

        # 1. Jubah Biru
        canvas.create_polygon(
            10, 97, 16, 65, 32, 55, 78, 55, 90, 73, 94, 97,
            fill="#1565C0", outline=outline_dark, width=1.8, smooth=True
        )
        canvas.create_line(18, 97, 26, 69, fill="#0D47A1", width=1.5)
        canvas.create_line(84, 97, 80, 67, fill="#0D47A1", width=1.5)

        # 2. Badan Panda
        canvas.create_oval(27, 59, 80, 107, fill="#F8FAFC", outline=outline_dark, width=1.8)
        canvas.create_arc(27, 55, 80, 85, start=180, extent=180, fill="#1E293B", outline=outline_dark, width=1.5)

        # 3. Kerah / Syal Merah
        canvas.create_polygon(
            19, 61, 24, 50, 78, 50, 83, 62, 66, 69, 36, 69,
            fill="#DC2626", outline=outline_dark, width=1.8, smooth=True
        )
        canvas.create_line(28, 59, 52, 64, 75, 59, fill="#991B1B", width=1.5, smooth=True)

        # 4. Telinga Panda
        canvas.create_oval(22, 10, 39, 27, fill="#1E293B", outline=outline_dark, width=1.8)
        canvas.create_oval(27, 15, 35, 23, fill="#0F172A", outline="")
        canvas.create_oval(64, 10, 81, 27, fill="#1E293B", outline=outline_dark, width=1.8)
        canvas.create_oval(69, 15, 77, 23, fill="#0F172A", outline="")

        # 5. Kepala Panda
        canvas.create_oval(24, 15, 80, 61, fill="#FFFFFF", outline=outline_dark, width=1.8)

        # 6. Lingkar Mata & Bola Mata
        canvas.create_oval(32, 31, 47, 46, fill="#1E293B", outline="")
        canvas.create_oval(58, 31, 73, 46, fill="#1E293B", outline="")
        canvas.create_oval(38, 34, 43, 39, fill="#FFFFFF", outline="")
        canvas.create_oval(63, 34, 68, 39, fill="#FFFFFF", outline="")
        canvas.create_oval(36, 40, 38, 42, fill="#FFFFFF", outline="")
        canvas.create_oval(61, 40, 63, 42, fill="#FFFFFF", outline="")

        # 7. Hidung & Senyum
        canvas.create_oval(49, 43, 56, 48, fill="#0F172A", outline="")
        canvas.create_line(52, 48, 52, 51, fill=outline_dark, width=1.5)
        canvas.create_arc(46, 47, 52, 53, start=190, extent=160, style="arc", outline=outline_dark, width=1.6)
        canvas.create_arc(52, 47, 58, 53, start=190, extent=160, style="arc", outline=outline_dark, width=1.6)

        if mode == "detect":
            # Aksen Garis Seru Merah-Biru
            canvas.create_polygon(84, 25, 89, 17, 92, 19, fill="#EF4444", outline="")
            canvas.create_polygon(86, 29, 96, 23, 98, 26, fill="#EF4444", outline="")
            canvas.create_polygon(86, 32, 95, 33, 94, 36, fill="#2563EB", outline="")

            # Dokumen PDF di tangan panda
            canvas.create_polygon(
                56, 53, 80, 55, 76, 88, 52, 86,
                fill="#FFFFFF", outline=outline_dark, width=1.5
            )
            canvas.create_polygon(56, 53, 62, 54, 55, 59, fill="#CBD5E1", outline=outline_dark, width=1.1)
            canvas.create_line(64, 60, 75, 61, fill="#94A3B8", width=1.4)
            canvas.create_line(60, 64, 74, 66, fill="#94A3B8", width=1.4)
            canvas.create_polygon(55, 69, 75, 71, 73, 81, 53, 79, fill="#DC2626", outline="")
            canvas.create_text(64, 75, text="PDF", fill="#FFFFFF", font=("Segoe UI", 6, "bold"))

            # Tangan memegang PDF
            canvas.create_oval(39, 70, 58, 83, fill="#1E293B", outline=outline_dark, width=1.6)
            canvas.create_oval(73, 68, 86, 81, fill="#1E293B", outline=outline_dark, width=1.6)
        else:
            # Tanda tanya biru
            canvas.create_text(14, 28, text="?", fill="#38BDF8", font=("Segoe UI", 19, "bold"))
            # Tangan berpikir
            canvas.create_oval(45, 55, 62, 69, fill="#1E293B", outline=outline_dark, width=1.6)
            canvas.create_oval(35, 67, 55, 83, fill="#1E293B", outline=outline_dark, width=1.6)
            canvas.create_oval(59, 77, 81, 90, fill="#1E293B", outline=outline_dark, width=1.6)

        # Judul & Subjudul Header
        canvas.create_text(
            112, 40,
            text=judul,
            anchor="w",
            fill=self.WHITE,
            font=("Segoe UI", 15, "bold")
        )
        canvas.create_text(
            112, 62,
            text=subjudul,
            anchor="w",
            fill=self.MUTED,
            font=("Segoe UI", 9)
        )

    # ==========================================
    # KARTU INFORMASI FILE PDF (MINI)
    # ==========================================
    def buat_kartu_file(self, parent, nama_file):
        outer = tk.Frame(
            parent,
            bg=self.SURFACE,
            highlightbackground=self.CARD_BORDER,
            highlightthickness=1,
            padx=10,
            pady=7
        )
        outer.pack(fill="x", padx=14, pady=(8, 8))

        icon_canvas = tk.Canvas(
            outer,
            width=28,
            height=34,
            bg=self.SURFACE,
            highlightthickness=0
        )
        icon_canvas.pack(side="left", padx=(2, 10))

        icon_canvas.create_polygon(2, 2, 19, 2, 26, 9, 26, 32, 2, 32, fill="#F1F5F9", outline="#CBD5E1")
        icon_canvas.create_polygon(19, 2, 19, 9, 26, 9, fill="#CBD5E1", outline="")
        icon_canvas.create_rectangle(4, 15, 24, 26, fill="#D32F2F", outline="")
        icon_canvas.create_text(14, 21, text="PDF", fill="#FFFFFF", font=("Segoe UI", 7, "bold"))

        info_frame = tk.Frame(outer, bg=self.SURFACE)
        info_frame.pack(side="left", fill="both", expand=True)

        tk.Label(
            info_frame,
            text="FILE PDF",
            font=("Segoe UI", 8, "bold"),
            bg=self.SURFACE,
            fg=self.ACCENT_BLUE
        ).pack(anchor="w")

        tk.Label(
            info_frame,
            text=nama_file,
            font=("Segoe UI", 10, "bold"),
            bg=self.SURFACE,
            fg=self.WHITE,
            wraplength=265,
            justify="left"
        ).pack(anchor="w", pady=(1, 0))

    # ==========================================
    # SUB-HEADER PERTANYAAN DENGAN GARIS BIRU
    # ==========================================
    def buat_label_pertanyaan(self, parent, teks):
        row = tk.Frame(parent, bg=self.BG)
        row.pack(fill="x", padx=14, pady=(0, 5))

        bar = tk.Frame(row, bg=self.ACCENT_BLUE, width=3, height=15)
        bar.pack(side="left", padx=(0, 7))

        tk.Label(
            row,
            text=teks,
            font=("Segoe UI", 10, "bold"),
            bg=self.BG,
            fg=self.WHITE
        ).pack(side="left")

    # ==========================================
    # GAMBAR IKON VEKTOR GARIS (LINE ICONS MINI)
    # ==========================================
    def _gambar_ikon_vektor(self, canvas, tipe, bg_warna):
        canvas.delete("all")
        canvas.configure(bg=bg_warna)
        c = self.WHITE

        if tipe == "trash":
            canvas.create_line(6, 7, 18, 7, fill=c, width=1.4)
            canvas.create_rectangle(9, 4, 15, 7, outline=c, width=1.3)
            canvas.create_polygon(7, 7, 17, 7, 16, 19, 8, 19, outline=c, fill="", width=1.4)
            canvas.create_line(10, 10, 10, 16, fill=c, width=1.3)
            canvas.create_line(14, 10, 14, 16, fill=c, width=1.3)

        elif tipe == "calendar":
            canvas.create_rectangle(6, 6, 18, 18, outline=c, width=1.4)
            canvas.create_line(6, 10, 18, 10, fill=c, width=1.3)
            canvas.create_line(9, 4, 9, 8, fill=c, width=1.4)
            canvas.create_line(15, 4, 15, 8, fill=c, width=1.4)
            canvas.create_oval(9, 13, 11, 15, fill=c, outline="")
            canvas.create_oval(13, 13, 15, 15, fill=c, outline="")

        elif tipe == "clock":
            canvas.create_oval(6, 6, 18, 18, outline=c, width=1.4)
            canvas.create_line(12, 12, 12, 8, fill=c, width=1.4)
            canvas.create_line(12, 12, 15, 12, fill=c, width=1.4)

        elif tipe == "bell":
            canvas.create_arc(7, 5, 17, 15, start=0, extent=180, style="arc", outline=c, width=1.4)
            canvas.create_line(7, 10, 6, 16, fill=c, width=1.4)
            canvas.create_line(17, 10, 18, 16, fill=c, width=1.4)
            canvas.create_line(4, 16, 20, 16, fill=c, width=1.4)
            canvas.create_arc(10, 16, 14, 19, start=180, extent=180, style="arc", outline=c, width=1.4)

        elif tipe == "save":
            canvas.create_polygon(6, 5, 16, 5, 18, 8, 18, 18, 6, 18, outline=c, fill="", width=1.4)
            canvas.create_rectangle(9, 5, 15, 10, outline=c, width=1.3)
            canvas.create_rectangle(9, 13, 15, 18, outline=c, width=1.3)

    # ==========================================
    # TOMBOL AKSI MODERN (COMPACT)
    # ==========================================
    def buat_tombol_aksi(self, parent, tipe_ikon, judul, subjudul, warna, hover, command):
        card = tk.Frame(
            parent,
            bg=warna,
            padx=10,
            pady=5,
            cursor="hand2"
        )
        card.pack(fill="x", padx=14, pady=2.5)

        icon_canvas = tk.Canvas(
            card,
            width=24,
            height=24,
            bg=warna,
            highlightthickness=0,
            cursor="hand2"
        )
        icon_canvas.pack(side="left", padx=(0, 8))
        self._gambar_ikon_vektor(icon_canvas, tipe_ikon, warna)

        text_box = tk.Frame(card, bg=warna, cursor="hand2")
        text_box.pack(side="left", fill="both", expand=True)

        lbl_judul = tk.Label(
            text_box,
            text=judul,
            font=("Segoe UI", 10, "bold"),
            bg=warna,
            fg=self.WHITE,
            anchor="w",
            cursor="hand2"
        )
        lbl_judul.pack(fill="x")

        lbl_sub = tk.Label(
            text_box,
            text=subjudul,
            font=("Segoe UI", 8),
            bg=warna,
            fg="#E2E8F0",
            anchor="w",
            cursor="hand2"
        )
        lbl_sub.pack(fill="x")

        lbl_arrow = tk.Label(
            card,
            text="›",
            font=("Segoe UI", 14, "bold"),
            bg=warna,
            fg="#E2E8F0",
            cursor="hand2"
        )
        lbl_arrow.pack(side="right", padx=(4, 2))

        widgets = [card, text_box, lbl_judul, lbl_sub, lbl_arrow]

        def on_enter(_):
            for w in widgets:
                w.configure(bg=hover)
            self._gambar_ikon_vektor(icon_canvas, tipe_ikon, hover)

        def on_leave(_):
            for w in widgets:
                w.configure(bg=warna)
            self._gambar_ikon_vektor(icon_canvas, tipe_ikon, warna)

        def on_click(_):
            command()

        for w in widgets + [icon_canvas]:
            w.bind("<Enter>", on_enter)
            w.bind("<Leave>", on_leave)
            w.bind("<Button-1>", on_click)

        return card

    # ==========================================
    # DIALOG MINI: CUSTOM DURATION
    # ==========================================
    def _buka_dialog_custom_durasi(self, parent_popup, on_confirm):
        dialog = tk.Toplevel(parent_popup)
        dialog.title("🐼 Custom Duration")
        dialog.resizable(False, False)
        dialog.configure(bg=self.BG)
        dialog.transient(parent_popup)
        dialog.grab_set()
        self._atur_titlebar_gelap(dialog)

        # Garis aksen atas biru-merah
        top_bar = tk.Canvas(dialog, width=290, height=3, bg=self.BG, highlightthickness=0)
        top_bar.pack(fill="x")
        top_bar.create_rectangle(0, 0, 210, 3, fill="#2563EB", outline="")
        top_bar.create_rectangle(210, 0, 290, 3, fill="#DC2626", outline="")

        tk.Label(
            dialog,
            text="Custom Auto-Delete Timer",
            font=("Segoe UI", 11, "bold"),
            bg=self.BG,
            fg=self.WHITE
        ).pack(anchor="w", padx=16, pady=(12, 2))

        tk.Label(
            dialog,
            text="Delete this file automatically after:",
            font=("Segoe UI", 9),
            bg=self.BG,
            fg=self.MUTED
        ).pack(anchor="w", padx=16, pady=(0, 10))

        # Input Angka + Pilihan Satuan
        input_row = tk.Frame(dialog, bg=self.BG)
        input_row.pack(fill="x", padx=16, pady=(0, 12))

        nilai_var = tk.StringVar(value="3")
        entry_angka = tk.Entry(
            input_row,
            textvariable=nilai_var,
            font=("Segoe UI", 11, "bold"),
            bg=self.SURFACE,
            fg=self.WHITE,
            insertbackground=self.WHITE,
            relief="flat",
            justify="center",
            width=7,
            highlightbackground=self.CARD_BORDER,
            highlightthickness=1
        )
        entry_angka.pack(side="left", ipady=5, padx=(0, 8))
        entry_angka.select_range(0, tk.END)
        entry_angka.focus_set()

        satuan_var = tk.StringVar(value="Days")
        opsi_satuan = ["Minutes", "Hours", "Days", "Weeks", "Months", "Years"]
        dropdown = tk.OptionMenu(input_row, satuan_var, *opsi_satuan)
        dropdown.configure(
            font=("Segoe UI", 10, "bold"),
            bg=self.SURFACE,
            fg=self.WHITE,
            activebackground=self.SLATE_HOVER,
            activeforeground=self.WHITE,
            relief="flat",
            highlightbackground=self.CARD_BORDER,
            highlightthickness=1,
            width=10,
            cursor="hand2"
        )
        dropdown["menu"].configure(
            bg=self.SURFACE,
            fg=self.WHITE,
            activebackground=self.BLUE,
            activeforeground=self.WHITE,
            font=("Segoe UI", 9)
        )
        dropdown.pack(side="left", fill="x", expand=True, ipady=2)

        # Tombol Batal & Simpan
        btn_row = tk.Frame(dialog, bg=self.BG)
        btn_row.pack(fill="x", padx=16, pady=(2, 14))

        def simpan_custom():
            teks = nilai_var.get().strip()
            if not teks.isdigit() or int(teks) <= 0:
                messagebox.showwarning(
                    "Invalid Duration",
                    "Please enter a valid number greater than 0.",
                    parent=dialog
                )
                return
            angka = int(teks)
            satuan = satuan_var.get().lower()
            dialog.destroy()
            on_confirm(f"custom_{angka}_{satuan}")

        btn_batal = tk.Button(
            btn_row,
            text="Cancel",
            font=("Segoe UI", 9, "bold"),
            bg=self.SLATE,
            fg=self.WHITE,
            activebackground=self.SLATE_HOVER,
            activeforeground=self.WHITE,
            relief="flat",
            padx=12,
            pady=5,
            cursor="hand2",
            command=dialog.destroy
        )
        btn_batal.pack(side="left", expand=True, fill="x", padx=(0, 5))

        btn_ok = tk.Button(
            btn_row,
            text="Apply Timer",
            font=("Segoe UI", 9, "bold"),
            bg=self.CYAN,
            fg=self.WHITE,
            activebackground=self.CYAN_HOVER,
            activeforeground=self.WHITE,
            relief="flat",
            padx=12,
            pady=5,
            cursor="hand2",
            command=simpan_custom
        )
        btn_ok.pack(side="left", expand=True, fill="x", padx=(5, 0))

        # Posisikan di tengah parent_popup setelah ukuran otomatis dihitung
        dialog.update_idletasks()
        parent_popup.update_idletasks()
        x = parent_popup.winfo_x() + (parent_popup.winfo_width() - dialog.winfo_width()) // 2
        y = parent_popup.winfo_y() + (parent_popup.winfo_height() - dialog.winfo_height()) // 2
        dialog.geometry(f"+{x}+{y}")

        dialog.bind("<Return>", lambda _: simpan_custom())
        dialog.bind("<Escape>", lambda _: dialog.destroy())

    # ==========================================
    # POP-UP 1: NEW FILE DETECTED (TINGGI OTOMATIS)
    # ==========================================
    def popup_file_baru(self, nama_file, callback):
        popup = tk.Toplevel(self.root)
        popup.title("🐼 Panda Cleaner")
        popup.resizable(False, False)
        popup.configure(bg=self.BG)
        self._atur_titlebar_gelap(popup)

        self.buat_header(
            popup,
            "New File Detected",
            "A new PDF file has been detected.",
            mode="detect"
        )

        self.buat_kartu_file(popup, nama_file)
        self.buat_label_pertanyaan(popup, "What would you like to do?")

        def pilih_aksi(aksi):
            popup.destroy()
            callback(nama_file, aksi)

        self.buat_tombol_aksi(
            popup, "trash",
            "Delete after 1 day",
            "Automatically remove after one day.",
            self.BLUE, self.BLUE_HOVER,
            lambda: pilih_aksi("1_hari")
        )

        self.buat_tombol_aksi(
            popup, "calendar",
            "Delete after 1 week",
            "Automatically remove after one week.",
            self.RED, self.RED_HOVER,
            lambda: pilih_aksi("1_minggu")
        )

        self.buat_tombol_aksi(
            popup, "clock",
            "Custom duration",
            "Set a custom auto-delete timer.",
            self.CYAN, self.CYAN_HOVER,
            lambda: self._buka_dialog_custom_durasi(popup, pilih_aksi)
        )

        self.buat_tombol_aksi(
            popup, "bell",
            "Remind me later",
            "Decide what to do with this file later.",
            self.SLATE, self.SLATE_HOVER,
            lambda: pilih_aksi("tanya_nanti")
        )

        self.buat_tombol_aksi(
            popup, "save",
            "Keep permanently",
            "Prevent automatic deletion.",
            self.GREEN, self.GREEN_HOVER,
            lambda: pilih_aksi("permanen")
        )

        tk.Label(
            popup,
            text="Choose an action to continue",
            font=("Segoe UI", 8),
            bg=self.BG,
            fg=self.MUTED
        ).pack(pady=(6, 10))

        return popup

    # ==========================================
    # POP-UP 2: TIME TO REVIEW (TINGGI OTOMATIS)
    # ==========================================
    def popup_pengingat(self, nama_file, callback):
        popup = tk.Toplevel(self.root)
        popup.title("🐼 Panda Cleaner")
        popup.resizable(False, False)
        popup.configure(bg=self.BG)
        self._atur_titlebar_gelap(popup)

        self.buat_header(
            popup,
            "Time to Review!",
            "Your file is waiting for a decision.",
            mode="reminder"
        )

        self.buat_kartu_file(popup, nama_file)
        self.buat_label_pertanyaan(popup, "Keep or delete this file?")

        def konfirmasi_hapus():
            yakin = messagebox.askyesno(
                "Confirm Deletion",
                f"Are you sure you want to delete this file?\n\n{nama_file}",
                parent=popup
            )
            if yakin:
                popup.destroy()
                callback(nama_file, "hapus")

        def pilih_simpan():
            popup.destroy()
            callback(nama_file, "simpan")

        self.buat_tombol_aksi(
            popup, "trash",
            "Delete File",
            "Remove from your Downloads folder.",
            self.RED, self.RED_HOVER,
            konfirmasi_hapus
        )

        self.buat_tombol_aksi(
            popup, "save",
            "Keep File",
            "Keep this file permanently.",
            self.BLUE, self.BLUE_HOVER,
            pilih_simpan
        )

        tk.Label(
            popup,
            text="Your files, your choice.",
            font=("Segoe UI", 8),
            bg=self.BG,
            fg=self.MUTED
        ).pack(pady=(8, 10))

        return popup


# ==========================================
# UJI COBA
# ==========================================
if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()

    jendela_aktif = []

    def saat_aksi_dipilih(nama_file, aksi):
        print(f"[LOG] File: {nama_file} -> Aksi: {aksi}")
        root.after(100, cek_jendela)

    def cek_jendela():
        if not any(w.winfo_exists() for w in jendela_aktif):
            root.destroy()

    ui = UIManager(root)

    win1 = ui.popup_file_baru("Materi_Kalkulus_UAS.pdf", saat_aksi_dipilih)
    win1.geometry("+100+40")

    win2 = ui.popup_pengingat("Materi_Kalkulus_UAS.pdf", saat_aksi_dipilih)
    win2.geometry("+490+80")

    jendela_aktif.extend([win1, win2])
    root.mainloop()