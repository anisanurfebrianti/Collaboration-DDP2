import ctypes
import math
import sys
import tkinter as tk
from tkinter import messagebox

if sys.platform == "win32":
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except Exception:
        try:
            ctypes.windll.user32.SetProcessDPIAware()
        except Exception:
            pass


class UIManager:
    
    BG = "#0B1320"
    SURFACE = "#111C2E"
    CARD_BORDER = "#243652"
    BLUE = "#0E63C7"
    BLUE_HOVER = "#1875E0"
    BLUE_BORDER = "#2B82E8"
    RED = "#B52438"
    RED_HOVER = "#CC3146"
    RED_BORDER = "#D94559"
    SLATE = "#192538"
    SLATE_HOVER = "#23334D"
    SLATE_BORDER = "#2E4263"
    GREEN = "#157F64"
    GREEN_HOVER = "#1D9979"
    GREEN_BORDER = "#2AB38F"
    WHITE = "#FFFFFF"
    MUTED = "#A3B4CC"
    ACCENT_BLUE = "#38BDF8"

    def __init__(self, root):
        self.root = root

    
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
    # HEADER
    # ==========================================
    def buat_header(self, parent, judul, subjudul, mode="detect"):
        width = 430
        height = 122

        canvas = tk.Canvas(
            parent,
            width=width,
            height=height,
            bg=self.BG,
            highlightthickness=0
        )
        canvas.pack(fill="x")

        # Latar belakang 
        canvas.create_rectangle(0, 0, width, height - 3, fill="#0D1829", outline="")
        canvas.create_polygon(0, 0, 175, 0, 100, height - 3, 0, height - 3, fill="#112647", outline="")
        canvas.create_polygon(width - 75, 0, width - 48, 0, width - 125, height - 3, width - 152, height - 3, fill="#B52438", outline="")
        canvas.create_polygon(width - 38, 0, width - 11, 0, width - 88, height - 3, width - 115, height - 3, fill="#0E63C7", outline="")

        # Garis bawah
        canvas.create_rectangle(0, height - 3, width - 85, height, fill="#2563EB", outline="")
        canvas.create_rectangle(width - 85, height - 3, width, height, fill="#DC2626", outline="")

        # ==========================================
        # KARAKTER PANDA 
        # ==========================================
        outline_dark = "#0F172A"

        # 1. Jubah Biru
        canvas.create_polygon(
            14, 118, 22, 78, 38, 66, 92, 66, 106, 86, 110, 118,
            fill="#1565C0", outline=outline_dark, width=2, smooth=True
        )
        canvas.create_line(24, 118, 32, 82, fill="#0D47A1", width=2)
        canvas.create_line(98, 118, 94, 80, fill="#0D47A1", width=2)

        # 2. Badan Panda
        canvas.create_oval(32, 72, 94, 128, fill="#F8FAFC", outline=outline_dark, width=2)
        canvas.create_arc(32, 67, 94, 102, start=180, extent=180, fill="#1E293B", outline=outline_dark, width=2)

        # 3. Syal Merah
        canvas.create_polygon(
            23, 74, 29, 61, 91, 61, 97, 75, 77, 83, 43, 83,
            fill="#DC2626", outline=outline_dark, width=2, smooth=True
        )
        canvas.create_line(34, 72, 61, 78, 88, 71, fill="#991B1B", width=2, smooth=True)

        # 4. Telinga Panda
        canvas.create_oval(27, 14, 47, 34, fill="#1E293B", outline=outline_dark, width=2)
        canvas.create_oval(32, 19, 42, 29, fill="#0F172A", outline="")
        canvas.create_oval(76, 14, 96, 34, fill="#1E293B", outline=outline_dark, width=2)
        canvas.create_oval(81, 19, 91, 29, fill="#0F172A", outline="")

        # 5. Kepala Panda
        canvas.create_oval(30, 20, 94, 74, fill="#FFFFFF", outline=outline_dark, width=2)

        # 6. Lingkar Mata & Bola Mata
        canvas.create_oval(39, 38, 56, 55, fill="#1E293B", outline="")
        canvas.create_oval(68, 38, 85, 55, fill="#1E293B", outline="")
        canvas.create_oval(46, 42, 52, 48, fill="#FFFFFF", outline="")
        canvas.create_oval(74, 42, 80, 48, fill="#FFFFFF", outline="")
        canvas.create_oval(43, 49, 46, 52, fill="#FFFFFF", outline="")
        canvas.create_oval(71, 49, 74, 52, fill="#FFFFFF", outline="")

        # 7. Hidung & Senyum
        canvas.create_oval(58, 52, 66, 58, fill="#0F172A", outline="")
        canvas.create_line(62, 58, 62, 62, fill=outline_dark, width=2)
        canvas.create_arc(54, 57, 62, 65, start=190, extent=160, style="arc", outline=outline_dark, width=2)
        canvas.create_arc(62, 57, 70, 65, start=190, extent=160, style="arc", outline=outline_dark, width=2)

        if mode == "detect":
            # Aksen Garis Seru Merah-Biru
            canvas.create_polygon(99, 31, 105, 21, 108, 24, fill="#EF4444", outline="")
            canvas.create_polygon(102, 35, 114, 29, 116, 33, fill="#EF4444", outline="")
            canvas.create_polygon(102, 39, 113, 40, 112, 44, fill="#2563EB", outline="")

            # Dokumen PDF di tangan panda
            canvas.create_polygon(
                66, 65, 93, 68, 88, 106, 61, 103,
                fill="#FFFFFF", outline=outline_dark, width=2
            )
            canvas.create_polygon(66, 65, 73, 66, 65, 72, fill="#CBD5E1", outline=outline_dark, width=1)
            canvas.create_line(75, 73, 88, 74, fill="#94A3B8", width=2)
            canvas.create_line(71, 78, 87, 80, fill="#94A3B8", width=2)
            canvas.create_polygon(65, 84, 88, 87, 86, 99, 63, 96, fill="#DC2626", outline="")
            canvas.create_text(76, 91, text="PDF", fill="#FFFFFF", font=("Segoe UI", 7, "bold"))

            # Tangan memegang PDF
            canvas.create_oval(46, 85, 68, 100, fill="#1E293B", outline=outline_dark, width=2)
            canvas.create_oval(85, 83, 100, 98, fill="#1E293B", outline=outline_dark, width=2)
        else:
            # Tanda tanya biru
            canvas.create_text(17, 34, text="?", fill="#38BDF8", font=("Segoe UI", 22, "bold"))
            # Tangan berpikir
            canvas.create_oval(53, 67, 73, 83, fill="#1E293B", outline=outline_dark, width=2)
            canvas.create_oval(42, 81, 64, 99, fill="#1E293B", outline=outline_dark, width=2)
            canvas.create_oval(70, 93, 95, 108, fill="#1E293B", outline=outline_dark, width=2)

        # Judul & Subjudul Header
        canvas.create_text(
            132, 48,
            text=judul,
            anchor="w",
            fill=self.WHITE,
            font=("Segoe UI", 16, "bold")
        )
        canvas.create_text(
            132, 75,
            text=subjudul,
            anchor="w",
            fill=self.MUTED,
            font=("Segoe UI", 10)
        )

    # ==========================================
    # FILE PDF
    # ==========================================
    def buat_kartu_file(self, parent, nama_file):
        outer = tk.Frame(
            parent,
            bg=self.SURFACE,
            highlightbackground=self.CARD_BORDER,
            highlightthickness=1,
            padx=14,
            pady=12
        )
        outer.pack(fill="x", padx=18, pady=(12, 12))

        pdf_badge = tk.Label(
            outer,
            text="PDF",
            font=("Segoe UI", 10, "bold"),
            bg="#D32F2F",
            fg=self.WHITE,
            width=5,
            height=2
        )
        pdf_badge.pack(side="left", padx=(2, 14))

        info_frame = tk.Frame(outer, bg=self.SURFACE)
        info_frame.pack(side="left", fill="both", expand=True)

        tk.Label(
            info_frame,
            text="FILE PDF",
            font=("Segoe UI", 9, "bold"),
            bg=self.SURFACE,
            fg=self.ACCENT_BLUE
        ).pack(anchor="w")

        tk.Label(
            info_frame,
            text=nama_file,
            font=("Segoe UI", 11, "bold"),
            bg=self.SURFACE,
            fg=self.WHITE,
            wraplength=290,
            justify="left"
        ).pack(anchor="w", pady=(2, 0))

    # ==========================================
    # SUB-HEADER 
    # ==========================================
    def buat_label_pertanyaan(self, parent, teks):
        row = tk.Frame(parent, bg=self.BG)
        row.pack(fill="x", padx=18, pady=(2, 8))

        bar = tk.Frame(row, bg=self.ACCENT_BLUE, width=3, height=18)
        bar.pack(side="left", padx=(0, 9))

        tk.Label(
            row,
            text=teks,
            font=("Segoe UI", 11, "bold"),
            bg=self.BG,
            fg=self.WHITE
        ).pack(side="left")


    def _gambar_ikon_vektor(self, canvas, tipe, bg_warna):
        canvas.delete("all")
        canvas.configure(bg=bg_warna)
        c = self.WHITE

        if tipe == "trash":
            canvas.create_line(7, 9, 25, 9, fill=c, width=2)
            canvas.create_rectangle(12, 6, 20, 9, outline=c, width=2)
            canvas.create_polygon(9, 9, 23, 9, 21, 26, 11, 26, outline=c, fill="", width=2)
            canvas.create_line(13, 12, 14, 24, fill=c, width=1)
            canvas.create_line(19, 12, 18, 24, fill=c, width=1)
            canvas.create_line(10, 15, 22, 15, fill=c, width=1)
            canvas.create_line(11, 20, 21, 20, fill=c, width=1)

        elif tipe == "calendar":
            canvas.create_rectangle(7, 8, 25, 25, outline=c, width=2)
            canvas.create_line(7, 13, 25, 13, fill=c, width=2)
            canvas.create_line(12, 5, 12, 10, fill=c, width=2)
            canvas.create_line(20, 5, 20, 10, fill=c, width=2)
            for gx in (11, 15, 19):
                for gy in (16, 20):
                    canvas.create_rectangle(gx, gy, gx + 2, gy + 2, fill=c, outline="")

        elif tipe == "gear":
            cx, cy = 16, 16
            pts = []
            for i in range(16):
                angle = i * (2 * math.pi / 16)
                r = 10 if i % 2 == 0 else 7
                pts.extend([round(cx + r * math.cos(angle)), round(cy + r * math.sin(angle))])
            canvas.create_polygon(pts, outline=c, fill="", width=2)
            canvas.create_oval(12, 12, 20, 20, outline=c, width=2)

        elif tipe == "bell":
            canvas.create_arc(9, 6, 23, 20, start=0, extent=180, style="arc", outline=c, width=2)
            canvas.create_line(9, 13, 8, 22, fill=c, width=2)
            canvas.create_line(23, 13, 24, 22, fill=c, width=2)
            canvas.create_line(6, 22, 26, 22, fill=c, width=2)
            canvas.create_arc(13, 22, 19, 26, start=180, extent=180, style="arc", outline=c, width=2)

        elif tipe == "save":
            canvas.create_polygon(7, 6, 22, 6, 25, 9, 25, 25, 7, 25, outline=c, fill="", width=2)
            canvas.create_rectangle(11, 6, 20, 12, outline=c, width=2)
            canvas.create_rectangle(11, 16, 21, 25, outline=c, width=2)

    # TOMBOL AKSI MODERN (BORDER & IKON TAJAM)
    
    def buat_tombol_aksi(self, parent, tipe_ikon, judul, subjudul, warna, hover, border_warna, command):
        card = tk.Frame(
            parent,
            bg=warna,
            highlightbackground=border_warna,
            highlightthickness=1,
            padx=12,
            pady=9,
            cursor="hand2"
        )
        card.pack(fill="x", padx=18, pady=4)

        icon_canvas = tk.Canvas(
            card,
            width=32,
            height=32,
            bg=warna,
            highlightthickness=0,
            cursor="hand2"
        )
        icon_canvas.pack(side="left", padx=(2, 12))
        self._gambar_ikon_vektor(icon_canvas, tipe_ikon, warna)

        text_box = tk.Frame(card, bg=warna, cursor="hand2")
        text_box.pack(side="left", fill="both", expand=True)

        lbl_judul = tk.Label(
            text_box,
            text=judul,
            font=("Segoe UI", 11, "bold"),
            bg=warna,
            fg=self.WHITE,
            anchor="w",
            cursor="hand2"
        )
        lbl_judul.pack(fill="x")

        lbl_sub = tk.Label(
            text_box,
            text=subjudul,
            font=("Segoe UI", 9),
            bg=warna,
            fg="#E2E8F0",
            anchor="w",
            cursor="hand2"
        )
        lbl_sub.pack(fill="x", pady=(1, 0))

        lbl_arrow = tk.Label(
            card,
            text="›",
            font=("Segoe UI", 16, "bold"),
            bg=warna,
            fg=self.WHITE,
            cursor="hand2"
        )
        lbl_arrow.pack(side="right", padx=(6, 2))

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


    # DIALOG MINI: CUSTOM DURATION
    
    def _buka_dialog_custom_durasi(self, parent_popup, on_confirm):
        dialog = tk.Toplevel(parent_popup)
        dialog.title("🐼 Custom Duration")
        dialog.resizable(False, False)
        dialog.configure(bg=self.BG)
        dialog.transient(parent_popup)
        dialog.grab_set()
        self._atur_titlebar_gelap(dialog)

        top_bar = tk.Canvas(dialog, width=320, height=3, bg=self.BG, highlightthickness=0)
        top_bar.pack(fill="x")
        top_bar.create_rectangle(0, 0, 230, 3, fill="#2563EB", outline="")
        top_bar.create_rectangle(230, 0, 320, 3, fill="#DC2626", outline="")

        tk.Label(
            dialog,
            text="Custom Auto-Delete Timer",
            font=("Segoe UI", 12, "bold"),
            bg=self.BG,
            fg=self.WHITE
        ).pack(anchor="w", padx=18, pady=(14, 3))

        tk.Label(
            dialog,
            text="Delete this file automatically after:",
            font=("Segoe UI", 9),
            bg=self.BG,
            fg=self.MUTED
        ).pack(anchor="w", padx=18, pady=(0, 12))

        input_row = tk.Frame(dialog, bg=self.BG)
        input_row.pack(fill="x", padx=18, pady=(0, 14))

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

        btn_row = tk.Frame(dialog, bg=self.BG)
        btn_row.pack(fill="x", padx=18, pady=(2, 16))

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
            pady=6,
            cursor="hand2",
            command=dialog.destroy
        )
        btn_batal.pack(side="left", expand=True, fill="x", padx=(0, 5))

        btn_ok = tk.Button(
            btn_row,
            text="Apply Timer",
            font=("Segoe UI", 9, "bold"),
            bg=self.BLUE,
            fg=self.WHITE,
            activebackground=self.BLUE_HOVER,
            activeforeground=self.WHITE,
            relief="flat",
            padx=12,
            pady=6,
            cursor="hand2",
            command=simpan_custom
        )
        btn_ok.pack(side="left", expand=True, fill="x", padx=(5, 0))

        dialog.update_idletasks()
        parent_popup.update_idletasks()
        x = parent_popup.winfo_x() + (parent_popup.winfo_width() - dialog.winfo_width()) // 2
        y = parent_popup.winfo_y() + (parent_popup.winfo_height() - dialog.winfo_height()) // 2
        dialog.geometry(f"+{x}+{y}")

        dialog.bind("<Return>", lambda _: simpan_custom())
        dialog.bind("<Escape>", lambda _: dialog.destroy())

   
    # POP-UP 1: NEW FILE DETECTED
    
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
            "Automatically remove this file after 24 hours.",
            self.BLUE, self.BLUE_HOVER, self.BLUE_BORDER,
            lambda: pilih_aksi("1_hari")
        )

        self.buat_tombol_aksi(
            popup, "calendar",
            "Delete after 1 week",
            "Automatically remove this file after 7 days.",
            self.RED, self.RED_HOVER, self.RED_BORDER,
            lambda: pilih_aksi("1_minggu")
        )

        self.buat_tombol_aksi(
            popup, "gear",
            "Custom duration",
            "Set a custom auto-delete timer.",
            self.SLATE, self.SLATE_HOVER, self.SLATE_BORDER,
            lambda: self._buka_dialog_custom_durasi(popup, pilih_aksi)
        )

        self.buat_tombol_aksi(
            popup, "bell",
            "Remind me later",
            "Decide what to do with this file later.",
            self.SLATE, self.SLATE_HOVER, self.SLATE_BORDER,
            lambda: pilih_aksi("tanya_nanti")
        )

        self.buat_tombol_aksi(
            popup, "save",
            "Keep permanently",
            "Save this file and prevent automatic deletion.",
            self.GREEN, self.GREEN_HOVER, self.GREEN_BORDER,
            lambda: pilih_aksi("permanen")
        )

        tk.Label(
            popup,
            text="Choose an action to continue",
            font=("Segoe UI", 9),
            bg=self.BG,
            fg=self.MUTED
        ).pack(pady=(10, 14))

        return popup

    
    # POP-UP 2: TIME TO REVIEW
    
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
        self.buat_label_pertanyaan(popup, "Would you like to keep or delete this file?")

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
            "Permanently remove this file from Downloads.",
            self.RED, self.RED_HOVER, self.RED_BORDER,
            konfirmasi_hapus
        )

        self.buat_tombol_aksi(
            popup, "save",
            "Keep File",
            "Keep this file permanently.",
            self.BLUE, self.BLUE_HOVER, self.BLUE_BORDER,
            pilih_simpan
        )

        tk.Label(
            popup,
            text="Your files, your choice.",
            font=("Segoe UI", 9),
            bg=self.BG,
            fg=self.MUTED
        ).pack(pady=(12, 14))

        return popup


# ==========================================
# UJI COBA 
# ==========================================      
if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()

    ui = UIManager(root)

    # Atur berapa menit jeda sebelum "Time to Review"
    JEDA_PENGINGAT_MENIT = 0.1
    JEDA_MILIDETIK = int(JEDA_PENGINGAT_MENIT * 60 * 1000)

    def saat_aksi_review(nama_file, aksi):
        print(f"[LOG REVIEW] File: {nama_file} -> Keputusan akhir: {aksi}")
        root.destroy()

    def saat_aksi_file_baru(nama_file, aksi):
        print(f"[LOG] File: {nama_file} -> Aksi: {aksi}")

        if aksi == "tanya_nanti":
            print(f"[TIMER] Menunggu {JEDA_PENGINGAT_MENIT} menit sebelum memunculkan 'Time to Review!'...")
            # Jadwalkan pop-up "Time to Review!" muncul setelah jeda menit
            root.after(JEDA_MILIDETIK, lambda: munculkan_review(nama_file))
        else:
            root.destroy()

    def munculkan_review(nama_file):
        win_review = ui.popup_pengingat(nama_file, saat_aksi_review)
        win_review.geometry("+120+80")
        win_review.lift()
        win_review.focus_force()

    win1 = ui.popup_file_baru("Materi_Kalkulus_UAS.pdf", saat_aksi_file_baru)
    win1.geometry("+120+50")

    root.mainloop()
