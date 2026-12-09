"""Helper foto: menghubungkan kunci gambar ke berkas di static/images/.

Setiap gambar punya dua berkas: <nama>.webp (ukuran penuh, untuk lightbox) dan
<nama>-thumb.webp (pratinjau). Ukuran piksel dibaca dari media.json supaya browser
bisa menyiapkan ruang sebelum gambar dimuat (tidak ada layout loncat).

Menambah foto baru: taruh <nama>.webp dan <nama>-thumb.webp di folder yang sesuai,
lalu panggil photo("folder/nama", alt=..., caption=...). Jika kunci belum ada di
media.json, foto tetap tampil; hanya ukuran awalnya tidak diketahui.
"""

import json
from pathlib import Path

_MANIFEST = json.loads((Path(__file__).with_name("media.json")).read_text(encoding="utf-8"))


def photo(key, alt, caption=None, fit="cover", focus=None, ratio=None):
    """fit: 'cover' untuk foto kegiatan, 'contain' untuk sertifikat dan dokumen.
    focus: titik fokus saat dipotong, mis. "50% 25%" (kiri%, atas%). Opsional.
    ratio: bentuk kotak tampilan, mis. "4 / 5" untuk foto potret. Bawaan 4 / 3."""
    dims = _MANIFEST.get(key, {})
    return {
        "src": f"images/{key}.webp",
        "thumb": f"images/{key}-thumb.webp",
        "w": dims.get("w"),
        "h": dims.get("h"),
        "alt": alt,
        "caption": caption or alt,
        "fit": fit,
        "focus": focus,
        "ratio": ratio,
    }
