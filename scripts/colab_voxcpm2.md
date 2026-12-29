# Panduan Dubbing VoxCPM2 via Google Colab (GPU T4 Gratis)

Karena VM lokal tidak memiliki GPU, gunakan Google Colab (Runtime T4 GPU) jika ingin menghasilkan audio dubbing berkualitas tinggi 48 kHz menggunakan **VoxCPM2**.

## 1. Siapkan Runtime Colab
1. Buka [Google Colab](https://colab.research.google.com/).
2. Pilih **Runtime -> Change runtime type -> T4 GPU**.

## 2. Instalasi Dependensi
```bash
!pip install -q voxcpm soundfile torch torchaudio
```

## 3. Script Generate 5 Adegan (WAV 48 kHz)
Salin dan jalankan sel berikut di Colab:

```python
import soundfile as sf
# Sesuaikan import dengan versi VoxCPM2 terbaru
from voxcpm import VoxCPM

model = VoxCPM.from_pretrained("openbmb/VoxCPM2")

scenes = {
    "vo_scene_1": "Bayangkan makan bakso atau ayam geprek tanpa sambal. Hambar, kan? Tapi percaya tidak, cabai yang kita cintai ini sebenarnya bukan tanaman asli Nusantara!",
    "vo_scene_2": "Jauh sebelum abad keenam belas, nenek moyang kita memakai lada, jahe, dan cabai jawa untuk rasa pedas. Belum ada cabai rawit di dapur!",
    "vo_scene_3": "Lalu dari mana asalnya? Dari benua Amerika! Pelaut Portugis dan Spanyol membawanya melintasi samudra pada abad keenam belas hingga berlabuh di Nusantara.",
    "vo_scene_4": "Kenapa langsung populer? Karena lada dulu mahal sekali buat ekspor, sedangkan cabai gampang tumbuh di halaman rumah. Solusi pedas yang ramah di kantong!",
    "vo_scene_5": "Akhirnya, cabai bertemu terasi dan bawang di atas cobek, melahirkan ratusan sambal kebanggaan kita. Tamu dari jauh, tapi langsung jadi tuan rumah di lidah!",
}

for name, text in scenes.items():
    wav = model.generate(text=text, sample_rate=48000)
    sf.write(f"{name}.wav", wav, 48000)
    print(f"Saved {name}.wav")
```

## 4. Unduh & Simpan ke Repo
Unduh `vo_scene_1.wav` s.d. `vo_scene_5.wav` dari Colab dan letakkan ke folder `06_audio_dubbing/` di repositori.
