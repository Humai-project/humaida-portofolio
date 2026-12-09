"""Profil, pendidikan, bidang yang didalami, dan pengalaman organisasi.

Tanda TODO(konfirmasi) menandai isi yang masih perlu kamu cek sendiri.
"""

from data.media import photo

PROFILE = {
    "name": "Humaida Athifah",
    "given_name": "Humaida",
    "family_name": "Athifah",
    "role": "Mahasiswa Informatika",
    "institution_short": "UIN Sultan Maulana Hasanuddin Banten",
    # Dua foto berbeda. Timpa berkasnya dengan nama yang sama untuk mengganti.
    #   hero = foto Home (latar biru), side = foto About (latar rose gold).
    # focus = titik fokus saat dipotong ke bingkai 4:5 (object-position: "kiri% atas%").
    # Jika wajah terpotong, naikkan/turunkan angka kedua (0% = atas, 100% = bawah).
    "portraits": {
        "hero": {
            "file": "images/profile/home-portrait.webp",
            "alt": "Humaida Athifah tersenyum tipis dengan tangan bersilang, berlatar biru muda",
            "focus": "50% 25%",
        },
        "side": {
            "file": "images/profile/about-portrait.webp",
            "alt": "Humaida Athifah tersenyum dengan tangan bersilang, berlatar rose gold",
            "focus": "50% 22%",
        },
    },
    "hero_lead": (
        "Mahasiswa Informatika yang tertarik pada riset, AI, dan teknologi. "
        "Saya mempelajari bagaimana teknologi membantu memahami masalah, "
        "mengolah informasi, dan membangun solusi yang bermanfaat."
    ),
    # Kata yang diberi penanda warna: (kata, warna). Warna: gold|rose|sage|blue.
    "hero_marks": [("riset", "gold"), ("AI", "gold"), ("teknologi", "gold")],
    "learning_statement": "Exploring ideas, questioning possibilities, building things along the way.",
    "learning_marks": [("questioning possibilities", "blue"), ("building things", "rose")],
    "story": [
        (
            "Perjalanan saya di bidang komputer dimulai dari jurusan Teknik Komputer dan "
            "Jaringan di SMK, lalu berlanjut ke Informatika. Dari sana saya tertarik pada "
            "hubungan antara riset dan teknologi: bagaimana teknologi dipakai untuk memahami "
            "masalah, mengolah informasi, dan mengembangkan solusi yang bermanfaat."
        ),
        (
            "Saat ini saya sedang memperdalam Artificial Intelligence, sambil terus "
            "membangun fondasi di pemrograman, pengembangan web, dan jaringan komputer."
        ),
    ],
}

# Semester diatur di SATU tempat ini. Isi angka, mis. 5; None menampilkan "Mahasiswa aktif".
CURRENT_SEMESTER = None  # TODO(konfirmasi): isi semester berjalan

EDUCATION = [
    {
        "period": "2024 – sekarang",
        "title": "Informatika",
        "line1": "Fakultas Sains dan Teknologi",
        "line2": "UIN Sultan Maulana Hasanuddin Banten",
        "note": "Peminatan Artificial Intelligence",
        "semester": CURRENT_SEMESTER,
    },
    {
        "period": "2020 – 2023",
        "title": "SMK Labschool PULPEN Dairobby",
        "line1": "Jurusan Teknik Komputer dan Jaringan",
        "line2": None,
        "note": None,
        "semester": None,
    },
]

# Bidang untuk pita di Home (sengaja pendek dan jujur dengan isi halaman).
EXPERTISE = [
    "Riset dan penulisan ilmiah",
    "Artificial Intelligence",
    "Machine Learning",
    "Internet of Things",
    "Pengembangan web",
    "Flutter",
    "MySQL",
    "PHP",
    "JavaScript",
    "Microsoft Office",
    "Linux Debian",
    "Konfigurasi Point-to-Point",
    "UI/UX",
]

# "Yang saya dalami" (About). Setiap butir boleh punya tautan ke bukti.
INTERESTS = [
    {
        "title": "Riset dan penulisan ilmiah",
        "body": (
            "Dua artikel saya terbit di jurnal: analisis in silico mutasi insulin manusia, "
            "dan perancangan UI/UX aplikasi laundry mobile."
        ),
        "links": [
            {"label": "Baca di IJOBB", "href": "https://ijobb.esaunggul.ac.id/index.php/IJOBB/article/view/291"},
            {"label": "Baca di GARUDA", "href": "https://garuda.kemdiktisaintek.go.id/documents/detail/6586249"},
        ],
    },
    {
        "title": "Artificial Intelligence",
        "body": (
            "Bidang peminatan yang sedang saya perdalam, antara lain lewat eksperimen "
            "deteksi phishing dengan XGBoost."
        ),
        "links": [
            {"label": "Repositori GitHub", "href": "https://github.com/Humai-project/phishing-detection-xgboost"},
        ],
    },
    {
        "title": "Pengembangan web",
        "body": "Fondasinya HTML, CSS, JavaScript, Laravel, dan Tailwind CSS. Python lewat Flask juga saya pakai untuk web, termasuk situs ini.",
        "links": [],
    },
    {
        "title": "Jaringan komputer",
        "body": (
            "Saya terbiasa dengan Linux Debian dan instalasi serta konfigurasi koneksi "
            "Point-to-Point, yang pernah saya terapkan di proyek SMAKDAR NET."
        ),
        "links": [{"label": "Lihat proyeknya", "href": "/projects#smakdar-net", "internal": True}],
    },
    {
        "title": "Internet of Things",
        "body": (
            "Pernah membuat prototype rumah pintar: jemuran otomatis yang bergerak ke bawah "
            "atap saat hujan, serta deteksi api dan gas dengan alarm."
        ),
        "links": [{"label": "Lihat prototype", "href": "/projects#smart-home-iot", "internal": True}],
    },
    {
        "title": "Pengembangan mobile",
        "body": "Membuat She Period, aplikasi pencatat siklus haid dan istihadhoh.",
        "links": [{"label": "Lihat aplikasinya", "href": "/projects#she-period", "internal": True}],
    },
]

EXPERIENCE = [
    {
        "organization": "HMPS Informatika",
        "role": "Departemen Ekonomi Kreatif",
        "period": "2025/2026",
        "color": "sage",
        "summary": (
            "Berkontribusi dalam kegiatan yang menggabungkan kreativitas, komunikasi, "
            "promosi digital, dan pemberdayaan ekonomi."
        ),
        "activities": [
            "Sosialisasi dan pendampingan pembayaran digital QRIS bagi UMKM di sekitar kampus.",
            "Open PO PBAK Kit untuk mahasiswa baru.",
        ],
        "links": [{"label": "Instagram @himif_dekraf", "href": "https://www.instagram.com/himif_dekraf/"}],
        "photos": [
            photo("organization/hmps-qris-umkm", "Dua orang berpose di depan warung, salah satunya memegang ponsel yang menampilkan kode QRIS", "Sosialisasi QRIS untuk UMKM di sekitar kampus", focus="50% 40%", ratio="4 / 5"),
            photo("organization/hmps-open-po-pbak-kit", "Poster Open PO PBAK Kit untuk mahasiswa baru di akun Instagram himif_dekraf", "Poster Open PO PBAK Kit 2025", fit="contain", ratio="4 / 5"),
            photo("organization/hmps-dekraf-tim", "Foto anggota Departemen Ekonomi Kreatif HMPS Informatika 2025/26", "Kabinet Sinergi, Departemen Ekonomi Kreatif HMPS Informatika 2025/26", ratio="4 / 5"),
            photo("organization/hmps-anggota-divisi", "Kartu perkenalan anggota divisi Departemen Ekonomi Kreatif HMPS Informatika", "Kartu perkenalan anggota Departemen Ekonomi Kreatif", ratio="4 / 5"),
        ],
    },
    {
        "organization": "OSIS SMK Labschool PULPEN Dairobby",
        "role": "Wakil Ketua OSIS",
        "period": "2021 – 29 Oktober 2022",
        "color": "gold",
        "summary": (
            "Mengawasi kegiatan OSIS dan berkolaborasi dengan Ketua OSIS serta anggota "
            "lain, mengatasi tantangan yang muncul, dan sering menjadi ketua panitia "
            "dalam beberapa acara. Dari peran ini saya melatih kepemimpinan, kerja sama, "
            "komunikasi, dan pengambilan keputusan."
        ),
        "activities": [],
        "links": [],
        "photos": [
            photo("organization/osis-kegiatan-1", "Foto bersama pengurus dan anggota OSIS", "Dokumentasi kegiatan OSIS"),
            photo("organization/osis-kegiatan-2", "Foto bersama anggota OSIS berseragam di halaman sekolah", "Dokumentasi kegiatan OSIS"),
        ],
    },
]
