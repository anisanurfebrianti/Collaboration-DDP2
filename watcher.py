import time
from pathlib import Path
from send2trash import send2trash
from watchdog.events import FileSystemEvent, FileSystemEventHandler
from watchdog.observers import Observer
import config

TEMP_EXTENSIONS = (".crdownload", ".part", ".tmp", ".download")


class MyEventHandler(FileSystemEventHandler):
    def __init__(self, on_ready) -> None:
        super().__init__()
        self.on_ready = on_ready    # fungsi dari main, dipanggil saat unduhan selesai
        self.file_diproses = set()  # poin 5: file yang sudah terdeteksi selesai
        self.diabaikan = set()      # poin 6: file yang sedang diurus aplikasi sendiri

    def abaikan(self, file_path: str) -> None:
        # dipanggil sebelum aplikasi memindah / menghapus file
        self.diabaikan.add(file_path)
        self.file_diproses.discard(file_path)  # BARU: file ini sudah tidak dipantau lagi

    def hapus_ke_trash(self, file_path: str) -> bool:
        # BARU: buang file ke Recycle Bin. Dipanggil timer saat waktu habis.
        if not Path(file_path).exists():
            print(f"[Dilewati, file sudah tidak ada] {file_path}")
            return False

        self.abaikan(file_path)  # supaya event hapus ini tidak dianggap "File Hilang"

        for percobaan in range(config.MAX_RETRY):
            try:
                send2trash(file_path)
                print(f"[Dihapus ke Recycle Bin] {file_path}")
                return True
            except OSError:
                # biasanya karena file sedang dibuka program lain
                print(f"[Gagal hapus, percobaan {percobaan + 1}/{config.MAX_RETRY}] {file_path}")
                time.sleep(1)

        self.diabaikan.discard(file_path)  # gagal, jangan abaikan event berikutnya
        return False

    def on_moved(self, event: FileSystemEvent) -> None:
        if event.is_directory:
            return
        src = event.src_path
        dest = event.dest_path

        # poin 6: event ini akibat aksi aplikasi sendiri, abaikan
        if src in self.diabaikan or dest in self.diabaikan:
            self.diabaikan.discard(src)
            self.diabaikan.discard(dest)
            return

        # poin 4: selesai = dari file sementara menjadi nama akhir
        if src.lower().endswith(TEMP_EXTENSIONS) and not dest.lower().endswith(TEMP_EXTENSIONS):
            # poin 5: jangan proses file yang sama dua kali
            if dest in self.file_diproses:
                return
            self.file_diproses.add(dest)
            print(f"[Download Selesai] {dest}")
            self.on_ready(dest)

        # poin 7: file yang sedang dipantau di-rename / dipindah pengguna
        elif src in self.file_diproses:
            self.file_diproses.remove(src)
            print(f"[File Hilang] {src}")

    def on_deleted(self, event: FileSystemEvent) -> None:
        if event.is_directory:
            return
        file_path = event.src_path

        # poin 6: dihapus oleh aplikasi sendiri, abaikan
        if file_path in self.diabaikan:
            self.diabaikan.discard(file_path)
            return

        # poin 7: file yang sedang dipantau dihapus pengguna
        if file_path in self.file_diproses:
            self.file_diproses.remove(file_path)
            print(f"[File Hilang] {file_path}")


def buat_observer(folder, on_ready):
    handler = MyEventHandler(on_ready)  # BARU: handler disimpan supaya bisa dikembalikan
    observer = Observer()
    observer.schedule(handler, folder, recursive=False)
    return observer, handler            # BARU: mengembalikan dua hal


# bagian ini hanya jalan kalau watcher.py dijalankan langsung (untuk uji sendiri)
if __name__ == "__main__":
    observer, handler = buat_observer(
        config.DOWNLOADS_DIR,
        lambda path: print(f"[Main tiruan menerima] {path}"),
    )
    print(f"Memantau folder: {config.DOWNLOADS_DIR}...")
    observer.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()