# Collaboration-DDP_2
# 🐼 This Is Panda Cleaner!

Alat kecil yang membantu kamu mencegah penumpukan file di folder Downloads.
Cukup beri tahu Panda mau disimpan berapa lama, dan Panda yang akan membereskannya.

## Cara kerja

1. Download file dari browser (Chrome atau Edge).
2. Panda muncul dan bertanya: *"File ini mau kamu simpan berapa lama?"*
3. Pilih salah satu:
   - **Hapus otomatis** setelah durasi tertentu: 1 Hari, 1 Minggu, 1 Bulan, 1 Tahun, atau atur sendiri (detik, menit, jam, hari).
   - **Simpan permanen**: file dibiarkan di folder Downloads dan tidak dijadwalkan.
   - **Tanyakan lagi nanti**: Panda bertanya lagi setelah 60 menit.
4. Saat waktunya habis, file dibuang ke **Recycle Bin**, bukan dihapus permanen. Kalau kamu berubah pikiran, file masih bisa dipulihkan.

## Fitur

- Memantau folder Downloads secara real-time di latar belakang.
- Hanya bereaksi pada unduhan yang benar-benar selesai. File sementara browser dan file yang kamu salin sendiri ke Downloads diabaikan.
- Pop-up muncul satu per satu kalau beberapa unduhan selesai berdekatan.
- Jadwal hapus tersimpan di `jadwal.json`, jadi tidak hilang saat aplikasi ditutup.
- Kalau file sudah kamu hapus atau pindahkan sendiri, jadwalnya dilewati tanpa error.
- Kalau penghapusan gagal (misalnya file sedang dibuka), Panda mencoba lagi beberapa kali.

## Yang perlu kamu tahu

- Aplikasi harus sedang berjalan agar file bisa dihapus. Kalau aplikasi dimatikan, jadwal tetap tersimpan, dan file yang waktunya sudah lewat akan dibuang saat aplikasi dinyalakan lagi.
- Penghapusan bisa terlambat sedikit, sesuai interval pengecekan timer (`CHECK_INTERVAL_SEC` di `config.py`).
- "Tanyakan lagi nanti" tidak diingat kalau aplikasi ditutup.
- Saat ini baru mendeteksi unduhan Chrome dan Edge. Browser lain belum diuji.

## Instalasi

Butuh Python 3.10 atau lebih baru.

```bash
pip install watchdog send2trash
```

`tkinter` sudah termasuk di instalasi Python standar.

## Menjalankan

```bash
python main.py
```

Biarkan terminal tetap terbuka. Tekan `Ctrl+C` untuk berhenti.

### Mode demo

Untuk mencoba tanpa menunggu lama, ubah `DEMO_MODE = True` di `config.py`.
Pilihan "15 Detik (Demo)" akan muncul di pop-up, dan timer mengecek tiap 2 detik.

## Struktur proyek

```
panda-cleaner/
├── main.py            # Titik masuk, menyambungkan semua modul
├── watcher.py         # Memantau Downloads dan membuang file ke Recycle Bin
├── timer_manager.py   # Menyimpan jadwal dan menghapus saat waktunya habis
├── ui_popup.py        # Pop-up pilihan durasi
├── config.py          # Semua pengaturan (folder, durasi, interval)
└── jadwal.json        # Dibuat otomatis, berisi jadwal hapus
```

Founder:
1. Anisa Nur Febrianti (2606858903)
2. Azka Tri Zhufaira (2606895262)
3. Hanzalah Rizky Akbar Safei (2606748370)
4. Regan Zausa Hulio Nugroho (2606888396)