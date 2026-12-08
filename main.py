import queue
import tkinter as tk
from pathlib import Path

import config
from timer_manager import TimerManager
from ui_popup import ask_user, _enable_high_dpi_awareness
from watcher import buat_observer

# Kotak surat: watcher menaruh path di sini, main mengambilnya
antrean = queue.Queue()
sedang_popup = False  # True kalau masih ada pop-up yang terbuka


# ---------------------------------------------------------------
# LANGKAH A: fungsi yang DIBERIKAN ke watcher
# ---------------------------------------------------------------
def file_selesai(path):
    # Dipanggil watcher (thread watcher). Hanya menaruh ke antrean.
    antrean.put(path)


# ---------------------------------------------------------------
# LANGKAH B: main mengecek antrean (thread utama)
# ---------------------------------------------------------------
def cek_antrean():
    global sedang_popup
    if not sedang_popup and not antrean.empty():
        path = antrean.get()
        sedang_popup = True
        ask_user(root, Path(path), config.DURATIONS, lambda hasil: hasil_popup(path, hasil))
    root.after(200, cek_antrean)


# ---------------------------------------------------------------
# LANGKAH C: pop-up selesai, jalankan pilihan pengguna
# ---------------------------------------------------------------
def hasil_popup(path, hasil):
    global sedang_popup
    pilihan = hasil["pilihan"]
    durasi = hasil["durasi"]

    if pilihan == "hapus":
        # BARU: jadwalkan hapus. Timer yang akan menghapus saat waktunya habis.
        timer.add_file(path, durasi.total_seconds(), label=str(durasi))
    elif pilihan == "permanen":
        print(f"[Permanen] dibiarkan di Downloads: {path}")
    elif pilihan == "tanya_lagi":
        ms = config.REMIND_AGAIN_MINUTES * 60 * 1000
        root.after(ms, lambda: antrean.put(path))  # BARU: tanya lagi nanti
        print(f"[Tanya lagi] {config.REMIND_AGAIN_MINUTES} menit lagi: {path}")

    sedang_popup = False  # pop-up berikutnya (kalau ada) boleh tampil


# ---------------------------------------------------------------
# Menyalakan semuanya
# ---------------------------------------------------------------
_enable_high_dpi_awareness()
root = tk.Tk()
root.withdraw()

observer, handler = buat_observer(config.DOWNLOADS_DIR, file_selesai)

# BARU: timer. Saat jadwal habis, timer memanggil handler.hapus_ke_trash(path).
timer = TimerManager(
    on_expire_callback=handler.hapus_ke_trash,
    schedule_file=config.DATA_FILE,
    check_interval=config.CHECK_INTERVAL_SEC,
)

observer.start()
timer.start()
print(f"Memantau folder: {config.DOWNLOADS_DIR}... (Ctrl+C untuk berhenti)")

root.after(200, cek_antrean)

try:
    root.mainloop()
except KeyboardInterrupt:
    pass
finally:
    timer.stop()
    observer.stop()
    observer.join()