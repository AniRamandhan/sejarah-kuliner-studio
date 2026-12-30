# SOP PRODUKSI HARIAN (SEMI-OTOMATIS, AMAN)

## 0. PRE-FLIGHT CHECK (WAJIB SEBELUM MULAI)
- Cek tanggal hari ini WIB (UTC+7).
- Baca 00_tema/tema_hari_ini.md. Pastikan tanggal di dalamnya sama dengan hari ini.
- Jika belum/telat (GitHub Actions delay): baca 00_tema/kalender_100_tema.csv, cari baris tanggal hari ini, lalu tulis ulang 00_tema/tema_hari_ini.md. Laporkan bahwa tema diperbaiki manual.
- Baca README.md dan PANDUAN_PRODUKSI.md jika ada.
- Jangan pernah mencetak atau menyimpan API key/token di repo.

## 1. BATASAN MODE
- Mode SEMI-OTOMATIS: berhenti di Langkah 4. Jangan render video final.
- DILARANG menjalankan VoxCPM2, Colab, edge-tts, atau membuat skrip TTS. Dubbing dilakukan manual oleh pemilik.
- DILARANG menggambar/merender visual dengan PyCairo, stickman, atau kode gambar sederhana.

## 2. STANDAR KONTEN
- 5 adegan, tiap adegan 7–8 detik, total 45–48 detik (<50 detik).
- 110–125 kata narasi Bahasa Indonesia, hangat, informatif, sedikit humor.
- HOOK 3 DETIK WAJIB di awal adegan 1 (8–14 kata pertama), langsung pattern interrupt. DILARANG diawali "Bayangkan...", sapaan, atau basa-basi.
- Gaya visual: WAJIB mengikuti 00_tema/STYLE_LOCK.md (strict 2D cel-shaded anime, hand-drawn 2D animation, karakter anime 2D ekspresif; DILARANG 3D/CGI/fotorealistis/manusia nyata/semi-realistic).
- Setiap adegan WAJIB memuat aksi manusia nyata: mengulek, memotong/membelah, menjual-beli, tawar-menawar, berdiskusi, memasak, menyajikan, makan bersama.
- Dinamika benda wajib: berputar, terbelah, terlempar, mengalir, berjatuhan.
- Animasi grafis 2D (tanpa teks): panah melengkung, garis jalur, badge melingkar, partikel berputar.
- Negatif prompt WAJIB untuk semua prompt Flow: "no 3D render, no CGI, no photorealistic, no realistic human, no real skin texture, no live-action, no subtitles, no text, no letters, no arrows, no circles, no badges, no icons, no graphic overlays, no UI elements, no comic symbols, no watermark, no logo, no morphing, no flicker, no static slideshow".
## 3. OUTPUT FILE (prefix YYYY-MM-DD_<slug>)
1. 01_riset/YYYY-MM-DD_<slug>_riset.md — minimal 5 fakta + sumber.
2. 02_naskah/YYYY-MM-DD_<slug>_naskah.md — 5 adegan + hook 3 detik + arahan visual/SFX.
3. 02_naskah/YYYY-MM-DD_<slug>_teks_dubbing.md
   - BAGIAN A: TEKS UTUH 1 paragraf (untuk 1x generate TTS manual).
   - BAGIAN B: TEKS 5 ADEGAN.
   Teks bersih, tanpa bullet markdown di dalam paragraf agar mudah disalin.
4. 03_prompt_gambar/YYYY-MM-DD_<slug>_prompts_gambar.md — 5 prompt gambar master aksi, Scene 1 extreme close-up hook.
5. 04_gambar_master/scene_1.png s.d. scene_5.png — opsional: generate jika tool image AI tersedia & kuota cukup.
   Jika gagal/kena quota: JANGAN ulangi terus-menerus, JANGAN batalkan PR. Laporkan status dan lanjutkan.
6. 05_prompt_flow/YYYY-MM-DD_<slug>_prompts_flow.md — 5 prompt Omni Flash 1.2, 360p, 8 detik, 9:16, dramatis + negatif prompt.

## 4. GOOGLE FLOW
- Omni Flash 1.2, resolusi 360p, durasi 8 detik, 9:16.
- Rencana kredit: 5 × 8 = 40 kredit (sisa 10 dari 50/hari).

## 5. QA SEBELUM COMMIT
- Verifikasi hook 3 detik ada di awal teks dubbing bagian A.
- Verifikasi total kata 110–125.
- Verifikasi semua 5 prompt Flow memuat "no subtitles, no text".
- Verifikasi nama file memakai prefix tanggal + slug.
- Verifikasi tidak ada file sensitif/rahasia.

## 6. GIT ANTI-403 (WAJIB)
- JANGAN push langsung ke main.
- Buat branch: ep-YYYY-MM-DD-<slug>
- Commit semua file.
- Push branch dengan:
  git push "https://x-access-token:$(gh auth token)@github.com/AniRamandhan/sejarah-kuliner-studio.git" HEAD:<nama_branch>
- Buat PR: gh pr create --base main --head <nama_branch> --title "Episode YYYY-MM-DD: <judul>" --body "Ringkasan file & status."
- Jika push gagal, laporkan error lengkap tanpa mencetak token.

## 7. LAPORAN AKHIR
- Tema hari ini + kategori + slug.
- Daftar file dibuat/diperbarui.
- Status gambar master (berhasil sebagian/semua/tidak).
- Total kredit Flow direncanakan (40).
- Tautan PR.
- BERHENTI.
