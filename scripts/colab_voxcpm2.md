# [OPSIONAL / ARSIP] Panduan Dubbing VoxCPM2 via Google Colab

> [!NOTE]
> **Status: OPSIONAL / ARSIP.** Panduan ini **tidak dipakai di alur kerja utama**.
> Di alur kerja saat ini, dubbing/TTS (`vo_full`) di-generate secara manual oleh pemilik menggunakan TTS pilihan sendiri dari file `02_naskah/YYYY-MM-DD_<slug>_teks_dubbing.md`.

---

## 1. Siapkan Runtime Colab
1. Buka [Google Colab](https://colab.research.google.com/).
2. Pilih **Runtime -> Change runtime type -> T4 GPU**.

## 2. Instalasi Dependensi
```bash
!pip install -q voxcpm soundfile torch torchaudio
```

## 3. Contoh Penggunaan
```python
import soundfile as sf
from voxcpm import VoxCPM

model = VoxCPM.from_pretrained("openbmb/VoxCPM2")
wav = model.generate(text="Masukkan teks dubbing di sini.", sample_rate=48000)
sf.write("vo_full.wav", wav, 48000)
```
