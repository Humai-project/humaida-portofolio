"""Daftar proyek. Semua isi bersumber dari dokumen yang kamu berikan.

Aturan: tidak ada angka akurasi, fitur, atau status yang ditebak. Bila tidak diketahui,
nilainya None dan tidak ditampilkan. Tanda TODO(konfirmasi) = perlu kamu cek.

category: AI / Machine Learning | Web Development | Mobile & Desktop |
          IoT & Networking | Innovation
status:   teks bebas (mis. "Prototype", "Konsep inovasi") atau None bila belum pasti.
"""

from data.media import photo

CATEGORIES = [
    "AI / Machine Learning",
    "Web Development",
    "Mobile & Desktop",
    "IoT & Networking",
    "Innovation",
]

# Satu warna per kategori, dipakai konsisten (rose | gold | sage | blue).
CATEGORY_COLORS = {
    "AI / Machine Learning": "blue",
    "Web Development": "sage",
    "Mobile & Desktop": "rose",
    "IoT & Networking": "gold",
    "Innovation": "rose",
}

PROJECTS = [
    {
        "slug": "hajicare",
        "name": "HajiCare",
        "category": "Innovation",
        "kind": "Innovation Project",
        "status": "Konsep inovasi yang diajukan di OASE III PTKIN 2026",
        "feature": True,
        "summary": (
            "E-platform pendampingan, navigasi, keselamatan, dan aksesibilitas bagi jamaah "
            "haji dan umrah, khususnya lansia serta jamaah penyandang disabilitas."
        ),
        "description": (
            "HajiCare diajukan sebagai gagasan inovasi pada cabang Literasi Inovasi Teknologi "
            "OASE III PTKIN 2026 dan meraih Juara II. Ini konsep yang diajukan, bukan produk "
            "yang sudah seluruhnya diimplementasikan."
        ),
        "pillars": [
            {"title": "Safety", "items": ["Companion Tracking", "SOS (tombol darurat)", "Health Monitoring melalui gelang pintar", "Bantuan penjemputan"]},
            {"title": "Accessibility", "items": ["Pengenalan uang Riyal Saudi", "Text-to-Speech", "Speech-to-Text", "Penerjemahan Indonesia–Inggris–Arab", "Komunikasi berbasis bahasa isyarat"]},
            {"title": "Ibadah Support", "items": ["Peta interaktif", "Informasi fasilitas dan lokasi", "Informasi pendukung ibadah"]},
        ],
        "tech": [],
        "repo": None,
        "links": [
            {"label": "Video HajiCare 1", "href": "https://youtu.be/1-vkskKcj-U", "kind": "video"},
            {"label": "Video HajiCare 2", "href": "https://youtu.be/U7ot8C7yGcc", "kind": "video"},
            {"label": "Pencapaian: Juara II OASE III", "href": "/achievements#oase-iii-ptkin-2026", "internal": True},
        ],
        "photos": [
            photo("achievements/oase-2026-tim", "Tim UIN Sultan Maulana Hasanuddin Banten membawa bendera universitas di panggung OASE III PTKIN 2026", "Tim UIN SMH Banten di OASE III PTKIN 2026, UIN Sunan Kalijaga Yogyakarta"),
            photo("achievements/oase-2026-penyerahan", "Penyerahan medali Juara II kepada tim UIN Sultan Maulana Hasanuddin Banten di panggung OASE III PTKIN 2026", "Penyerahan medali Juara II, OASE III PTKIN 2026", focus="58% 40%"),
            photo("achievements/oase-2026-medali", "Peserta memegang bendera UIN dengan medali di OASE III PTKIN 2026", "Medali Juara II Literasi Inovasi Teknologi"),
            photo("projects/hajicare-smartband", "Prototipe smartband HajiCare di pergelangan tangan, layar OLED menampilkan pembacaan suhu sensor", "Prototipe smartband HajiCare dengan sensor suhu"),
        ],
        "home": True,
    },
    {
        "slug": "phishing-detection",
        "name": "Phishing Website Detection using XGBoost + GridSearchCV",
        "short_name": "Phishing Detection",
        "category": "AI / Machine Learning",
        "kind": "Research Project",
        "status": None,  # TODO(konfirmasi)
        "summary": "Mendeteksi website phishing dengan machine learning, membandingkan tiga model.",
        "description": (
            "Penelitian ini mendeteksi website phishing menggunakan tiga model: Decision Tree, "
            "Random Forest, dan XGBoost yang dioptimalkan dengan GridSearchCV. Dokumentasinya "
            "berupa hasil evaluasi dari eksperimen: perbandingan metrik, confusion matrix tiap "
            "model, dan ROC Curve."
        ),
        "tech": ["Python", "Decision Tree", "Random Forest", "XGBoost", "GridSearchCV"],
        "repo": "https://github.com/Humai-project/phishing-detection-xgboost",
        "links": [],
        "photos": [
            photo("projects/phishing-metrik-evaluasi", "Kumpulan grafik hasil evaluasi: perbandingan metrik, confusion matrix tiga model, dan ROC Curve", "Hasil evaluasi eksperimen: metrik, confusion matrix, dan ROC Curve", fit="contain"),
        ],
        "home": True,
    },
    {
        "slug": "smart-home-iot",
        "name": "Smart Home IoT Prototype",
        "category": "IoT & Networking",
        "kind": "Prototype",
        "status": "Prototype",
        "summary": "Prototype rumah pintar dengan sensor hujan, api, gas, dan suhu/kelembapan.",
        "description": (
            "Prototype rumah pintar yang memakai sensor hujan, sensor api, sensor gas, dan "
            "sensor suhu/kelembapan. Salah satu fiturnya jemuran otomatis: saat hujan "
            "terdeteksi, jemuran bergerak ke bawah atap. Sistem juga mendeteksi api dan gas "
            "dengan alarm sebagai peringatan. Ini prototype, bukan produk komersial."
        ),
        "tech": ["ESP32", "Sensor hujan", "Sensor api", "Sensor gas MQ-2", "Sensor DHT11", "Servo"],
        "repo": None,
        "links": [],
        "photos": [
            photo("projects/smart-home-prototype-sensor", "Maket rumah dengan sensor terpasang di dinding dan atap", "Prototype fisik: sensor terpasang pada maket rumah"),
            photo("projects/smart-home-prototype-servo", "Maket rumah dengan sensor hujan di atap dan servo penggerak jemuran", "Sensor hujan di atap dan servo penggerak jemuran"),
            photo("projects/smart-home-rangkaian", "Skema rangkaian ESP32 dengan sensor hujan, gas, api, DHT11, dan servo", "Rangkaian sistem jemuran otomatis berbasis IoT dengan ESP32", fit="contain"),
        ],
        "home": True,
    },
    {
        "slug": "study-focus-pomodoro",
        "name": "Study Focus",
        "kind": "Aplikasi desktop",
        "category": "Mobile & Desktop",
        "status": None,
        "summary": "Aplikasi manajemen waktu belajar berbasis teknik Pomodoro.",
        "description": (
            "Banyak mahasiswa kesulitan mengatur waktu, menunda tugas, dan baru panik "
            "menjelang deadline. Study Focus adalah aplikasi desktop berbasis Java Swing yang "
            "membantu mengatur waktu belajar dengan teknik Pomodoro, daftar tugas, dan "
            "penyimpanan ke database MySQL."
        ),
        "tech": ["Java Swing", "MySQL"],
        "repo": "https://github.com/Humai-project/study-focus-pomodoro",
        "links": [],
        "photos": [
            photo("projects/study-focus-aplikasi", "Tampilan aplikasi Study Focus: pengatur waktu fokus 25 menit dan daftar tugas dengan deadline", "Timer fokus 25 menit dan daftar tugas", fit="contain"),
        ],
    },
    {
        "slug": "clickbait-detector",
        "name": "Clickbait Detector Web App",
        "category": "AI / Machine Learning",
        "kind": "Aplikasi web",
        "status": None,
        "summary": "Aplikasi web pendeteksi judul berita clickbait berbahasa Indonesia.",
        "description": (
            "Aplikasi web untuk mendeteksi judul berita clickbait berbahasa Indonesia dengan "
            "Stacking Ensemble yang menggabungkan Naive Bayes, Support Vector Machine (SVM), "
            "dan XGBoost, memakai TF-IDF dan fitur linguistik. Dikembangkan sebagai proyek "
            "mata kuliah Artificial Intelligence."
        ),
        "tech": ["Naive Bayes", "SVM", "XGBoost", "TF-IDF"],
        "repo": "https://github.com/Humai-project/clickbait-detector",
        "links": [],
        "photos": [
            photo("projects/clickbait-detector-web", "Halaman Indonesian Clickbait Detector dengan kolom input judul berita", "Antarmuka Indonesian Clickbait Detector", fit="contain"),
        ],
        "home": False,
    },
    {
        "slug": "sweetbakery",
        "name": "SweetBakery Website",
        "category": "Web Development",
        "kind": "Aplikasi web",
        "status": None,
        "summary": "Website bakery dengan tampilan produk dan informasi toko.",
        "description": "Proyek pengembangan website bakery dengan tampilan produk dan informasi toko.",
        "tech": [],  # TODO(konfirmasi): teknologi yang dipakai
        "repo": "https://github.com/Humai-project/sweetbakeryy",
        "links": [],
        "photos": [
            photo("projects/sweetbakery-beranda", "Beranda website SweetBakery dengan foto aneka kue dan roti", "Beranda SweetBakery", fit="contain"),
        ],
    },
    {
        "slug": "she-period",
        "name": "She Period",
        "category": "Mobile & Desktop",
        "kind": "Aplikasi mobile",
        "status": None,
        "summary": "Aplikasi pencatat siklus haid dan istihadhoh.",
        "description": (
            "Aplikasi Haid & Istihadhoh Tracker untuk mencatat dan memantau siklus haid. "
            "Fiturnya mencakup pencatatan tanggal haid, batas maksimal haid 15 hari, "
            "penentuan kondisi istihadhoh, serta perkiraan masa subur dan siklus berikutnya. "
            "Aplikasi ini alat bantu pencatatan, bukan alat diagnosis medis."
        ),
        "tech": ["Flutter"],  # TODO(konfirmasi): teknologi yang dipakai
        "repo": None,
        "links": [],
        "photos": [
            photo("projects/she-period-kalender", "Layar kalender She Period dengan statistik haid dan hari bertanda warna", "Kalender dan statistik siklus", fit="contain"),
            photo("projects/she-period-splash", "Layar pembuka aplikasi She Period berwarna merah muda", "Layar pembuka She Period", fit="contain"),
        ],
    },
    {
        "slug": "smakdar-net",
        "name": "SMAKDAR NET",
        "category": "IoT & Networking",
        "kind": "Proyek bisnis dan pembelajaran teknologi di SMK",
        "status": None,
        "period": "September 2022 – November 2022",
        "summary": "Layanan internet RT/RW Net dengan koneksi Point-to-Point, dari sekolah ke SD di sekitar desa.",
        "description": (
            "Proyek bisnis dan pembelajaran teknologi di lingkungan SMK. Kami menyalurkan "
            "internet sekolah ke sebuah SD di desa sekitar lewat koneksi Point-to-Point, "
            "sehingga SD tersebut menjadi pelanggan. Kegiatan lain: pengembangan website "
            "sederhana, desain konten digital berupa poster dan publikasi online, serta "
            "seminar edukasi teknologi untuk siswa SMP tentang konfigurasi MikroTik, "
            "jaringan, Point-to-Point, RT/RW Net, dan logical thinking untuk bisnis."
        ),
        "tech": ["MikroTik", "Point-to-Point", "RT/RW Net"],
        "repo": None,
        "links": [{"label": "Instagram @smakdar.tech", "href": "https://www.instagram.com/smakdar.tech/"}],
        "photos": [
            photo("projects/smakdar-net-dokumentasi", "Dua foto dokumentasi pengerjaan jaringan SMAKDAR NET", "Dokumentasi pengerjaan jaringan"),
        ],
    },
]

for _p in PROJECTS:
    _p["color"] = CATEGORY_COLORS.get(_p["category"], "rose")
    _p.setdefault("period", None)
    _p.setdefault("feature", False)
    _p.setdefault("home", False)
    _p.setdefault("short_name", _p["name"])


def home_projects():
    """Proyek pilihan yang tampil di Home (2–3)."""
    return [p for p in PROJECTS if p["home"]]
