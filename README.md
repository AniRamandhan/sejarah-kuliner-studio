# sejarah-kuliner-studio

Studio konten faceless sejarah kuliner Nusantara 2D.

## Alur Kerja Harian

1. **Tema Otomatis (06.00 WIB)**: GitHub Actions menjalankan `scripts/update_tema_harian.py` setiap pukul 06.00 WIB untuk memilih tema hari ini dari `00_tema/kalender_100_tema.csv` dan menulisnya ke `00_tema/tema_hari_ini.md`.
2. **Riset (`01_riset/`)**: Kumpulkan fakta sejarah dan detail bahan utama sesuai tema hari ini.
3. **Naskah 5 Adegan (`02_naskah/`)**: Tulis naskah faceless 5 adegan dengan durasi total **< 50 detik**.
4. **Dubbing (`06_audio_dubbing/`)**: Rekam atau generate audio narasi dari naskah.
5. **5 Prompt Gambar (`03_prompt_gambar/` -> `04_gambar_master/`)**: Buat 5 prompt ilustrasi 2D dan simpan gambar master-nya.
6. **5 Prompt Google Flow (`05_prompt_flow/`)**: Buat 5 prompt Google Flow Omni Flash 1.2 (360p, 8 detik) dari gambar master.
7. **Generate Video Manual (`07_video_flow/`)**: Generate klip video secara manual menggunakan prompt Flow.
8. **Editing (`08_output_final/`)**: Gabungkan klip video, audio dubbing, dan subtitle menjadi video final.

## Alur Harian

Untuk menjalankan produksi episode harian secara konsisten (mode semi-otomatis, aman dari error 403, dengan standar hook 3 detik dan visual dramatis), ikuti SOP lengkap di [00_tema/PROMPT_HARIAN.md](00_tema/PROMPT_HARIAN.md).

