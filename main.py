
import sys
import socket
from pathlib import Path

# (a) Kalau dijalankan lewat pythonw.exe tidak ada terminal, jadi print() dan error
#     akan hilang. Arahkan semuanya ke app.log supaya bisa dibaca kalau ada masalah.
_LOG = Path(__file__).parent / "app.log"
if sys.stdout is None:
    sys.stdout = open(_LOG, "a", encoding="utf-8", buffering=1)
if sys.stderr is None:
    sys.stderr = sys.stdout

# (b) Cegah program berjalan dua kali (misal sudah jalan di latar belakang, lalu dijalankan lagi dari VS Code).
try:
    _kunci = socket.socket()
    _kunci.bind(("127.0.0.1", 50555))
except OSError:
    sys.exit(0)

# ====================================================================
import os
import queue
import threading
import time
import tkinter as tk

import config
from timer_manager import TimerManager
from datetime import timedelta
from yaallahjanganeror import UIManager   # tampilan pop-up 
from watcher import buat_observer

# Ikon tray 
try:
    import pystray
    from PIL import Image, ImageDraw
except ImportError:
    pystray = None

# --------------------------------------------------------------------
# Data bersama
# --------------------------------------------------------------------
antrean = queue.Queue()               # kotak surat: (jenis, path), jenis = "baru" atau "pengingat"
sedang_popup = False                  # True kalau masih ada pop-up yang terbuka
sudah_antre = set()                   # path yang sedang antre / sedang ditampilkan (cegah dobel)
permintaan_keluar = threading.Event() # diisi oleh menu tray "Keluar"

FILE_AKTIF = config.DATA_FILE.with_name("terakhir_aktif.txt")   # kapan program terakhir hidup
FILE_TANYA = config.DATA_FILE.with_name("jadwal_tanya.json")    # jadwal "tanyakan lagi"



# fungsi yang DIBERIKAN ke watcher / timer (jalan di thread lain)

def file_selesai(path):
    # Hanya menaruh ke antrean. JANGAN menyentuh tkinter di sini.
    path = os.path.abspath(str(path))
    if path in sudah_antre:
        return
    sudah_antre.add(path)
    antrean.put(("baru", path))


def file_pengingat(path):
    # Dipanggil timer_tanya saat jeda "tanyakan lagi" habis -> tampilkan pop-up "Time to Review!"
    path = os.path.abspath(str(path))
    if path in sudah_antre:
        return
    sudah_antre.add(path)
    antrean.put(("pengingat", path))



# main mengecek antrean (thread utama)
def cek_antrean():
    global sedang_popup

    if permintaan_keluar.is_set():     # menu tray "Keluar" ditekan
        root.quit()
        return

    if not sedang_popup and not antrean.empty():
        jenis, path = antrean.get()
        if not os.path.exists(path):   # file sudah hilang sebelum sempat ditanyakan
            sudah_antre.discard(path)
        else:
            sedang_popup = True
            nama = os.path.basename(path)
            if jenis == "baru":
                ui.popup_file_baru(nama, lambda _nama, aksi, p=path: hasil_popup(p, aksi))
            else:
                ui.popup_pengingat(nama, lambda _nama, aksi, p=path: hasil_pengingat(p, aksi))
    root.after(200, cek_antrean)



# pop-up selesai, jalankan pilihan pengguna
def ubah_ke_timedelta(aksi):
    """Ubah kode aksi dari pop-up menjadi (timedelta, label), atau None kalau bukan durasi."""
    if aksi == "1_hari":
        return timedelta(days=1), "1 Hari"
    if aksi == "1_minggu":
        return timedelta(weeks=1), "1 Minggu"
    if aksi.startswith("custom_"):                 # contoh: "custom_3_days"
        _, angka, satuan = aksi.split("_")
        angka = int(angka)
        satuan_detik = {
            "seconds": 1, "minutes": 60, "hours": 3600, "days": 86400,
            "weeks": 7 * 86400, "months": 30 * 86400, "years": 365 * 86400,
        }
        return timedelta(seconds=angka * satuan_detik[satuan]), f"{angka} {satuan}"
    return None


def hasil_popup(path, aksi):
    global sedang_popup
    sedang_popup = False
    sudah_antre.discard(path)

    durasi = ubah_ke_timedelta(aksi)
    if durasi is not None:
        timer.add_file(path, durasi[0].total_seconds(), label=durasi[1])
    elif aksi == "permanen":
        print(f"[Permanen] dibiarkan di Downloads: {path}")
    elif aksi == "tanya_nanti":
        # DISIMPAN ke file (bukan hanya di memori), jadi tetap ada walau program dimatikan
        timer_tanya.add_file(path, config.REMIND_AGAIN_MINUTES * 60, label="Tanya lagi")


def hasil_pengingat(path, aksi):
    global sedang_popup
    sedang_popup = False
    sudah_antre.discard(path)

    if aksi == "hapus":
        handler.hapus_ke_trash(path)             # ke Recycle Bin
    elif aksi == "simpan":
        print(f"[Disimpan] dibiarkan di Downloads: {path}")
    else:                                        # jendela ditutup dengan tombol X
        timer_tanya.add_file(path, config.REMIND_AGAIN_MINUTES * 60, label="Tanya lagi")



# mengingat kapan program terakhir hidup
def baca_terakhir_aktif():
    try:
        return float(FILE_AKTIF.read_text().strip())
    except (OSError, ValueError):
        return None          # belum pernah jalan sebelumnya


def simpan_terakhir_aktif():
    try:
        FILE_AKTIF.write_text(str(time.time()))
    except OSError:
        pass


def simpan_berkala():
    # Diperbarui tiap 30 detik, jadi walau program dimatikan paksa (taskkill),
    # selisihnya paling lama sekitar 30 detik.
    simpan_terakhir_aktif()
    root.after(30000, simpan_berkala)


# mendeteksi file yang masuk saat program mati
def nama_file_valid(nama):
    if nama.lower().endswith(tuple(config.TEMP_EXTENSIONS)):
        return False
    if nama in config.IGNORED_NAMES:
        return False
    if nama.startswith(config.IGNORED_PREFIXES):
        return False
    if config.IGNORE_HIDDEN_FILES and nama.startswith("."):
        return False
    return True


def pindai_file_saat_mati(batas_waktu):
    """Masukkan ke antrean file di Downloads yang dibuat setelah `batas_waktu`."""
    sudah_terjadwal = set(timer.get_active_schedules()) | set(timer_tanya.get_active_schedules())
    jumlah = 0
    for p in Path(config.DOWNLOADS_DIR).iterdir():
        try:
            if not p.is_file() or not nama_file_valid(p.name):
                continue
            info = p.stat()
            if max(info.st_ctime, info.st_mtime) <= batas_waktu:
                continue
        except OSError:
            continue
        if os.path.abspath(str(p)) in sudah_terjadwal:
            continue
        file_selesai(p)
        jumlah += 1
    print(f"[Pindai] {jumlah} file baru ditemukan yang masuk saat program mati")


#ikon tray dengan menu "Keluar"
def buat_ikon_tray():
    if pystray is None:
        print("[Tray] pystray/pillow belum di-install, program jalan tanpa ikon tray")
        return None

    gambar = Image.new("RGB", (64, 64), "#292524")
    ImageDraw.Draw(gambar).ellipse((16, 16, 48, 48), fill="white")

    def keluar(icon, item):
        permintaan_keluar.set()      # hanya memberi tanda; main thread yang menutup program

    menu = pystray.Menu(
        pystray.MenuItem("Auto Delete Downloads (aktif)", lambda icon, item: None, enabled=False),
        pystray.MenuItem("Keluar", keluar),
    )
    return pystray.Icon("autodelete", gambar, "Auto Delete Downloads", menu)



# Menyalakan semuanya
root = tk.Tk()
root.withdraw()
ui = UIManager(root)

observer, handler = buat_observer(config.DOWNLOADS_DIR, file_selesai)

# timer 1: saat waktu habis -> file dibuang ke Recycle Bin
timer = TimerManager(
    on_expire_callback=handler.hapus_ke_trash,
    schedule_file=config.DATA_FILE,
    check_interval=config.CHECK_INTERVAL_SEC,
)
# timer 2: saat waktu habis -> file ditanyakan lagi lewat pop-up
timer_tanya = TimerManager(
    on_expire_callback=file_pengingat,
    schedule_file=FILE_TANYA,
    check_interval=config.CHECK_INTERVAL_SEC,
)

observer.start()
timer.start()
timer_tanya.start()
print(f"Memantau folder: {config.DOWNLOADS_DIR}... (Ctrl+C untuk berhenti)")

# pindai file yang masuk saat program mati (harus SEBELUM simpan_terakhir_aktif)
terakhir = baca_terakhir_aktif()
if terakhir is None:
    print("[Pindai] program baru pertama kali jalan, file lama di Downloads tidak ditanyakan")
else:
    pindai_file_saat_mati(terakhir)
simpan_berkala()

ikon = buat_ikon_tray()
if ikon is not None:
    ikon.run_detached()

root.after(200, cek_antrean)

try:
    root.mainloop()
except KeyboardInterrupt:
    pass
finally:
    simpan_terakhir_aktif()
    # File yang masih antre / pop-upnya sedang terbuka saat program ditutup: simpan ke
    # jadwal "tanya lagi" (waktu 0) supaya langsung ditanyakan begitu program dinyalakan lagi.
    for p in list(sudah_antre):
        if os.path.exists(p):
            timer_tanya.add_file(p, 0, label="Belum dijawab")
    if ikon is not None:
        ikon.stop()
    timer.stop()
    timer_tanya.stop()
    observer.stop()
    observer.join()