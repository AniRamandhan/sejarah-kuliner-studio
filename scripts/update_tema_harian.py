#!/usr/bin/env python3
"""
Read 00_tema/kalender_100_tema.csv, find today's theme (WIB / UTC+7),
and write 00_tema/tema_hari_ini.md.
"""

import csv
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

WIB = timezone(timedelta(hours=7))


def main() -> None:
    repo_root = Path(__file__).resolve().parent.parent
    csv_path = repo_root / "00_tema" / "kalender_100_tema.csv"
    out_path = repo_root / "00_tema" / "tema_hari_ini.md"

    if not csv_path.exists():
        print(f"ERROR: File kalender tidak ditemukan: {csv_path}", file=sys.stderr)
        sys.exit(1)

    today_str = datetime.now(WIB).strftime("%Y-%m-%d")

    matched_row = None
    with csv_path.open("r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row.get("tanggal") == today_str:
                matched_row = row
                break

    if matched_row is None:
        print(
            f"ERROR: Tidak ada tema terjadwal untuk tanggal hari ini ({today_str} WIB) "
            f"di {csv_path}.",
            file=sys.stderr,
        )
        sys.exit(1)

    hari = matched_row["hari"]
    tanggal = matched_row["tanggal"]
    kategori = matched_row["kategori"]
    judul = matched_row["judul_tema"]
    slug = matched_row["slug"]
    bahan = matched_row["bahan_utama"]
    hook = matched_row["sudut_cerita_hook"]
    status = matched_row["status"]

    content = f"""# Tema Hari Ini — Hari ke-{hari} ({tanggal})

- **Hari ke-**: {hari}
- **Tanggal (WIB)**: {tanggal}
- **Kategori**: {kategori}
- **Judul**: {judul}
- **Slug**: `{slug}`
- **Bahan Utama**: {bahan}
- **Sudut Cerita / Hook**: {hook}
- **Status**: `{status}`

---

## Instruksi Produksi (Langkah 1–4)

1. **Langkah 1 — Riset (`01_riset/`)**
   - Kumpulkan fakta sejarah, asal-usul, dan detail menarik tentang **{bahan}** / **{judul}**.
   - Simpan catatan riset di `01_riset/{slug}.md`.

2. **Langkah 2 — Naskah & Teks Dubbing (`02_naskah/`)**
   - Tulis naskah faceless 5 adegan berdurasi total **< 50 detik** di `02_naskah/{tanggal}_{slug}_naskah.md`.
   - **Wajib Hook 3 Detik (8–14 kata)** di Adegan 1 (detik 0–3 tanpa sapaan/"Bayangkan", detik 3–8 jembatan konteks).
   - Buat file teks dubbing siap salin di `02_naskah/{tanggal}_{slug}_teks_dubbing.md` (tandai kalimat hook di awal paragraf utuh).

3. **Langkah 3 — Prompt Gambar & Video Flow (`03_prompt_gambar/`, `04_gambar_master/`, `05_prompt_flow/`)**
   - Buat 5 prompt gambar 2D (9:16) di `03_prompt_gambar/{tanggal}_{slug}_prompts_gambar.md` (Adegan 1 wajib visual hook: *extreme close-up*, kontras kuat, tekstur tajam) dan simpan hasilnya di `04_gambar_master/scene_1.png` s.d. `scene_5.png`.
   - Buat 5 prompt Google Flow Omni Flash 1.2 (360p, 8 detik, 9:16) di `05_prompt_flow/{tanggal}_{slug}_prompts_flow.md` (Adegan 1 wajib gerakan pembuka menarik: *push-in*, uap/percikan/api, lalu stabil).

4. **Langkah 4 — Editing & Output Final (`08_output_final/`)**
   - Gabungkan klip video, audio dubbing, dan subtitle menjadi video final di `08_output_final/{slug}.mp4`.
"""

    out_path.write_text(content, encoding="utf-8")
    print(f"Berhasil memperbarui {out_path} untuk tanggal {tanggal} ({judul}).")


if __name__ == "__main__":
    main()
