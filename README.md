# sejarah-kuliner-studio

Studio konten faceless sejarah kuliner Nusantara 2D.

## Alur Kerja Harian

1. **Tema Otomatis (06.00 WIB)**: GitHub Actions menjalankan `scripts/update_tema_harian.py` setiap pukul 06.00 WIB untuk memilih tema hari ini dari `00_tema/kalender_100_tema.csv` dan menulisnya ke `00_tema/tema_hari_ini.md`.
2. **Produksi oleh Antigravity** *(berhenti di tahap prompt & aset visual)*:
   - **Riset**: Kumpulkan fakta terverifikasi dan sumber.
   - **Naskah**: Tulis naskah 5 adegan (< 50 detik).
   - **Teks Dubbing Siap Salin**: Buat file teks bersih (tanpa format markdown rumit) berisi (a) teks utuh 1 paragraf untuk 1× generate dan (b) teks 5 adegan.
   - **Prompt Gambar Master**: Buat 5 prompt gambar 9:16 (gaya 2D semi-realistic anime / golden hour).
   - **Generate Gambar Master**: Generate `scene_1.png` s.d. `scene_5.png` (jika tool image AI tersedia).
   - **Prompt Google Flow**: Buat 5 prompt Image-to-Video untuk **Google Flow Omni Flash 1.2** (360p, 8 detik, 9:16).
   - **Git**: Commit ke branch baru, push ke `origin`, dan buat Pull Request ke `main`. **Berhenti di sini.**
3. **Produksi Manual oleh Pemilik**:
   - Salin teks dubbing dari `02_naskah/YYYY-MM-DD_<slug>_teks_dubbing.md`.
   - Generate 1 audio utuh (`vo_full`) menggunakan TTS pilihan sendiri (misal Google TTS), lalu unggah ke `06_audio_dubbing/`.
   - Generate 5 klip video di **Google Flow** berdasarkan gambar master & prompt Flow, lalu simpan ke `07_video_flow/`.
   - Lakukan editing akhir dan upload dari `08_output_final/`.

---

## Standar Penamaan File Keluaran Tiap Episode

Gunakan prefix `YYYY-MM-DD_<slug>` untuk setiap episode:

- `01_riset/YYYY-MM-DD_<slug>_riset.md`
- `02_naskah/YYYY-MM-DD_<slug>_naskah.md`
- `02_naskah/YYYY-MM-DD_<slug>_teks_dubbing.md` *(WAJIB: berisi teks utuh 1 paragraf & teks 5 adegan, bersih tanpa markdown rumit)*
- `03_prompt_gambar/YYYY-MM-DD_<slug>_prompts_gambar.md`
- `04_gambar_master/scene_1.png` s.d. `scene_5.png` *(jika tool image AI tersedia)*
- `05_prompt_flow/YYYY-MM-DD_<slug>_prompts_flow.md`

---

## Aturan Hook 3 Detik (Wajib di Setiap Episode)

Setiap episode wajib membuka dengan satu pola **hook 3 detik (8–14 kata)** sesuai kategori:
- **Fakta Bumbu**: *"Bukan Asli Nusantara"* / *"Lebih Mahal dari Emas"*
- **Sejarah Makanan**: *"Lahir dari Masa Sulit/Keraton"* / *"Satu Nama Banyak Versi"*
- **Minuman Tradisional**: *"Rahasia Pelaut/Raja"* / *"Pahit Manis Penuh Rahasia"*
- **Resep & Rahasia Dapur**: *"Tanpa Bahan Ini Hambar"* / *"Rahasia Sains Dapur"*
- **Sejarah & Ekonomi Kuliner**: *"Pemicu Perebutan Dunia"* / *"Dari Kaki Lima ke Mendunia"*

### Aturan Teknis Hook
1. **Detik 0–3**: Kalimat hook langsung (tanpa sapaan atau kata *"Bayangkan"*).
2. **Detik 3–8**: Jembatan konteks di Adegan 1 yang sama.
3. **File `teks_dubbing.md`**: Wajib menandai kalimat hook di awal paragraf utuh.
4. **Prompt Gambar Master Adegan 1**: Wajib visual hook (*extreme close-up*, kontras kuat, tekstur bumbu/makanan tajam).
5. **Prompt Flow Adegan 1**: Wajib gerakan pembuka menarik (*push-in* halus/cepat, uap/percikan/api) lalu stabil.

---

## Aturan Visual & Video: Dramatis & Hidup (Anti-Slideshow)

Setiap episode wajib menghindari kesan *slideshow* statis dengan memenuhi aturan berikut:

1. **Aksi Manusia Wajib**: Setiap adegan harus memuat aktivitas manusia nyata (mengulek, memotong/membelah, menjual-beli, tawar-menawar, berdiskusi, memasak, menyajikan, atau makan bersama).
2. **Dinamika Benda Wajib**: Benda dalam adegan harus bergerak dinamis (berputar, terbelah, terlempar, mengalir, atau berjatuhan).
3. **Animasi Grafis 2D**: Sertakan elemen grafis 2D seperti panah melengkung, garis jalur, *badge* melingkar, partikel berputar, atau efek gerak komik (**tanpa teks atau angka**).
4. **Negative Prompt Wajib di Setiap Prompt Flow**:
   `no subtitles, no text, no letters, no watermark, no logo, no morphing, no flicker, no static slideshow`
5. **Gambar Master Tidak Boleh Statis**: Wajib menampilkan pose aksi, tangan yang sedang bekerja, atau interaksi orang—bukan sekadar objek diam di atas meja.
6. **Spesifikasi Google Flow**: Tetap gunakan **Google Flow Omni Flash 1.2**, resolusi **360p**, durasi **8 detik**, rasio **9:16**.
