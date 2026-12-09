"""Pencapaian, sertifikasi, dan kursus. Satu sumber untuk Home dan halaman Achievements.

Semua isi dari dokumenmu. Yang belum diketahui dibiarkan None dan ditandai TODO(konfirmasi).
Sertifikat yang memuat data pribadi (NISN, tanggal lahir, nomor mahasiswa) sudah
disamarkan di berkas gambarnya.
"""

from data.media import photo

GROUPS = [
    ("competition", "Competition & Awards"),
    ("academic", "Academic & Teaching"),
    ("certification", "Certifications"),
    ("language", "Language Proficiency"),
    ("courses", "Courses & Conferences"),
]

ACHIEVEMENTS = [
    # ---- Competition & Awards ----
    {
        "id": "oase-iii-ptkin-2026",
        "group": "competition",
        "rank": "Juara II",
        "event": "OASE III PTKIN",
        "year": "2026",
        "category": "Literasi Inovasi Teknologi",
        "organizer": "Kementerian Agama RI, di UIN Sunan Kalijaga Yogyakarta, 3–7 November 2026",
        "description": (
            "Meraih Juara II pada cabang Literasi Inovasi Teknologi dalam Olimpiade Agama, "
            "Sains, dan Riset (OASE) III PTKIN 2026 bersama tim UIN Sultan Maulana "
            "Hasanuddin Banten, dengan gagasan inovasi HajiCare. Pengalaman ini melatih saya "
            "mengembangkan gagasan teknologi dan berkolaborasi untuk solusi yang bermanfaat."
        ),
        "links": [
            {"label": "Lihat HajiCare", "href": "/projects#hajicare", "internal": True},
            {"label": "Buka sertifikat (PDF)", "href": "/static/documents/sertifikat-oase-iii-ptkin-2026-juara-ii.pdf", "pdf": True},
        ],
        "photos": [
            photo("achievements/oase-2026-tim", "Tim UIN Sultan Maulana Hasanuddin Banten membawa bendera universitas di panggung OASE III PTKIN 2026", "Tim UIN SMH Banten di OASE III PTKIN 2026"),
            photo("achievements/oase-2026-penyerahan", "Penyerahan medali Juara II kepada tim UIN Sultan Maulana Hasanuddin Banten di panggung OASE III PTKIN 2026", "Penyerahan medali Juara II, OASE III PTKIN 2026", focus="58% 40%"),
            photo("achievements/oase-2026-medali", "Peserta memegang bendera UIN dengan medali", "Medali Juara II OASE III PTKIN 2026"),
            photo("achievements/oase-2026-sertifikat", "Sertifikat Juara II Literasi Inovasi Teknologi OASE III PTKIN 2026 atas nama Humaida Athifah", "Sertifikat Juara II Literasi Inovasi Teknologi, OASE III PTKIN 2026", fit="contain"),
        ],
        "color": "gold",
        "home": True,
    },
    {
        "id": "ki-ptkin-2025",
        "group": "competition",
        "rank": "Juara Favorit II",
        "event": "KI-PTKIN",
        "year": "2025",
        "category": "Lomba Karya Tulis Ilmiah Nasional",
        "organizer": "Forum Dekan Fakultas Sains dan Teknologi PTKIN se-Indonesia bersama UIN Raden Fatah Palembang, Juli 2025",
        "description": (
            "Penulis pertama sekaligus peraih Juara Favorit II pada Kompetisi Ilmiah "
            "Perguruan Tinggi Keagamaan Islam Negeri 2025, tema Sains, Etika, dan Teknologi: "
            "Harmoni untuk Masa Depan Umat. Karya tulisnya berjudul “Etika Islam dalam Era "
            "Disrupsi Teknologi: Studi Literatur terhadap Prinsip Maqashid Syariah dalam "
            "Pengembangan Kecerdasan Buatan untuk Kemaslahatan Umat” (tim MaqAiTech)."
        ),
        "links": [{"label": "Ringkasan karya tulisnya", "href": "/research#maqaitech", "internal": True}],
        "photos": [
            photo("achievements/ki-ptkin-2025-medali", "Peserta memakai medali sambil memegang dokumen penghargaan", "Medali Juara Favorit II KI-PTKIN 2025"),
            photo("achievements/ki-ptkin-2025-tim", "Tiga orang memegang dokumen penghargaan", "Dokumentasi penerimaan penghargaan KI-PTKIN 2025"),
        ],
        "color": "rose",
        "home": True,
    },
    {
        "id": "nyso-2025",
        "group": "competition",
        "rank": "3 medali",
        "event": "National Youth Science Olympiad (NYSO) 2.0",
        "year": "2025",
        "category": "Tingkat nasional",
        "organizer": "CV Alberta Nusa Education (Alberta Organizer), 28 Februari – 2 Maret 2025",
        "description": None,
        "details": ["Medali Perak Bahasa Indonesia", "Medali Perunggu Matematika", "Medali Perunggu Bahasa Inggris"],
        "links": [],
        "photos": [
            photo("achievements/nyso-perak-bahasa-indonesia", "Piagam NYSO 2.0, Medali Perak bidang Bahasa Indonesia", "Medali Perak, Bahasa Indonesia", fit="contain"),
            photo("achievements/nyso-perunggu-matematika", "Piagam NYSO 2.0, Medali Perunggu bidang Matematika", "Medali Perunggu, Matematika", fit="contain"),
            photo("achievements/nyso-perunggu-bahasa-inggris", "Piagam NYSO 2.0, Medali Perunggu bidang Bahasa Inggris", "Medali Perunggu, Bahasa Inggris", fit="contain"),
        ],
        "color": "blue",
    },
    {
        "id": "video-antikorupsi",
        "group": "competition",
        "rank": "Juara Favorit",
        "event": "Lomba Video Antikorupsi",
        "year": None,  # TODO(konfirmasi): tahun (brief menyebut 2022) dan peringkat ("Juara 1 Favorit"?)
        "category": "Memperingati Hari Antikorupsi Sedunia",
        "organizer": None,
        "description": (
            "Video berjudul “Korupsi Waktu”. Peran saya: penulis naskah, juru kamera, dan editor."
        ),
        "links": [
            {"label": "Tonton video", "href": "https://youtu.be/G4X0IE8KIpA"},
        ],
        "photos": [],
        "color": "sage",
    },
    {
        "id": "wushu-2019",
        "group": "competition",
        "rank": "Juara II",
        "event": "Kejuaraan Nasional Kungfu Indonesia",
        "year": "2019",
        "category": "Jurus Tangan Kosong Selatan B",
        "organizer": "Pra Fornas V, Piala Ketua Umum FORMI Nasional, Jakarta, 24 Februari 2019",
        "description": None,
        "links": [],
        "photos": [
            photo("achievements/wushu-2019-piagam", "Piagam penghargaan Juara II Jurus Tangan Kosong Selatan B, Kejuaraan Nasional Kungfu Indonesia Pra Fornas V 2019, atas nama Humaida Athifah", "Piagam Juara II, Kejuaraan Nasional Kungfu Indonesia 2019", fit="contain"),
        ],
        "color": "gold",
    },
    # ---- Academic & Teaching ----
    {
        "id": "asisten-fisika-dasar",
        "group": "academic",
        "rank": None,
        "event": "Asisten Praktikum Fisika Dasar",
        "year": None,
        "category": "UIN Sultan Maulana Hasanuddin Banten",
        "organizer": None,
        "description": (
            "Menjadi asisten praktikum Fisika Dasar, bagian dari perjalanan akademik untuk "
            "mengembangkan tanggung jawab, komunikasi, dan pengalaman di lingkungan praktikum."
        ),
        "links": [],
        "photos": [
            photo("achievements/asisten-praktikum-fisika", "Kegiatan praktikum Fisika Dasar di laboratorium", "Praktikum Fisika Dasar"),
        ],
        "color": "sage",
    },
    # ---- Certifications ----
    {
        "id": "bnsp-public-speaking",
        "group": "certification",
        "rank": "Kompeten",
        "event": "Sertifikasi BNSP Public Speaking",
        "year": "2026",
        "category": "Skema Okupasi Pembicara Publik",
        "organizer": "Lembaga Sertifikasi Profesi Public Relation Nusantara",
        "description": "Sertifikat kompetensi dengan predikat Kompeten, beserta daftar unit kompetensinya.",
        "links": [],
        "photos": [
            photo("achievements/bnsp-public-speaking", "Sertifikat kompetensi BNSP skema Pembicara Publik atas nama Humaida Athifah", "Sertifikat kompetensi Public Speaking", fit="contain"),
            photo("achievements/bnsp-daftar-unit", "Daftar unit kompetensi sertifikasi Public Speaking", "Daftar unit kompetensi", fit="contain"),
        ],
        "color": "gold",
    },
    {
        "id": "ukk-tkj-2023",
        "group": "certification",
        "rank": "Sangat Kompeten",
        "event": "Uji Kompetensi Keahlian Teknik Komputer dan Jaringan",
        "year": "2023",
        "category": None,
        "organizer": "SMK Labschool PULPEN Dairobby",
        "description": "Tugas: Troubleshooting Keamanan Jaringan pada WAN (Wide Area Network).",
        "links": [],
        "photos": [
            photo("achievements/ukk-tkj-2023", "Sertifikat uji kompetensi keahlian Teknik Komputer dan Jaringan dengan predikat Sangat Kompeten", "Sertifikat uji kompetensi (NISN disamarkan)", fit="contain"),
        ],
        "color": "blue",
    },
    # ---- Language ----
    {
        "id": "toefl-itp",
        "group": "language",
        "rank": "417",
        "event": "TOEFL ITP (resmi)",
        "year": "2024",
        "category": "Official Score Report, ETS",
        "organizer": None,
        "description": "Skor total 417. Tanggal tes 23 Januari 2024.",
        "links": [],
        "photos": [
            photo("achievements/toefl-itp", "Official Score Report TOEFL ITP dengan skor total 417", "Official Score Report (nomor mahasiswa dan tanggal lahir disamarkan)", fit="contain"),
        ],
        "color": "blue",
    },
    {
        "id": "toefl-prediction",
        "group": "language",
        "rank": "583",
        "event": "TOEFL Prediction",
        "year": "2023",
        "category": "Bukan TOEFL ITP resmi",
        "organizer": "WeCamp Desa Inggris",
        "description": (
            "Skor prediksi dari lembaga kursus, tes 17 Desember 2023. Skor ini terpisah dari "
            "TOEFL ITP resmi di atas dan tidak dimaksudkan sebagai penggantinya."
        ),
        "links": [],
        "photos": [
            photo("achievements/toefl-prediction", "Sertifikat TOEFL Prediction dari WeCamp Desa Inggris", "Sertifikat TOEFL Prediction", fit="contain"),
        ],
        "color": "rose",
    },
]

# Kursus dan konferensi: ditampilkan sebagai galeri sertifikat bertitel.
CERTIFICATES = [
    {"title": "Memulai Pemrograman dengan Java", "issuer": "Dicoding Indonesia", "date": "18 Maret 2026",
     "photo": photo("certificates/dicoding-java", "Sertifikat Dicoding: Memulai Pemrograman dengan Java", "Dicoding: Memulai Pemrograman dengan Java", fit="contain")},
    {"title": "Belajar Prinsip Pemrograman SOLID", "issuer": "Dicoding Indonesia", "date": "30 Mei 2026",
     "photo": photo("certificates/dicoding-solid", "Sertifikat Dicoding: Belajar Prinsip Pemrograman SOLID", "Dicoding: Belajar Prinsip Pemrograman SOLID", fit="contain")},
    {"title": "Pemrograman Dart Dasar", "issuer": "ID-Networkers (IDN.ID)", "date": None,
     "photo": photo("certificates/idn-dart-dasar", "Sertifikat ID-Networkers: Pemrograman Dart Dasar", "IDN: Pemrograman Dart Dasar", fit="contain")},
    {"title": "Cyber Security Dasar", "issuer": "ID-Networkers (IDN.ID)", "date": None,
     "photo": photo("certificates/idn-cyber-security", "Sertifikat ID-Networkers: Cyber Security Dasar", "IDN: Cyber Security Dasar", fit="contain")},
    {"title": "Belajar Linux dari Nol+", "issuer": "ID-Networkers (IDN.ID)", "date": None,
     "photo": photo("certificates/idn-linux", "Sertifikat ID-Networkers: Belajar Linux dari Nol+", "IDN: Belajar Linux dari Nol+", fit="contain")},
    {"title": "Cisco Dasar", "issuer": "ID-Networkers (IDN.ID)", "date": None,
     "photo": photo("certificates/idn-cisco", "Sertifikat ID-Networkers: Cisco Dasar", "IDN: Cisco Dasar", fit="contain")},
    {"title": "Jaringan Komputer Dasar", "issuer": "ID-Networkers (IDN.ID)", "date": None,
     "photo": photo("certificates/idn-jaringan-komputer", "Sertifikat ID-Networkers: Jaringan Komputer Dasar", "IDN: Jaringan Komputer Dasar", fit="contain")},
    {"title": "Mikrotik Dasar", "issuer": "ID-Networkers (IDN.ID)", "date": None,
     "photo": photo("certificates/idn-mikrotik", "Sertifikat ID-Networkers: Mikrotik Dasar", "IDN: Mikrotik Dasar", fit="contain")},
    {"title": "The 1st UPSI-Indonesia International Joint Conference 2026", "issuer": "Peserta, Certificate of Appreciation", "date": "21–22 November 2026",
     "photo": photo("certificates/upsi-conference-2026", "Certificate of Appreciation peserta The 1st UPSI-Indonesia International Joint Conference 2026", "Certificate of Appreciation, UPSI-Indonesia Joint Conference 2026", fit="contain")},
]


def home_highlights():
    """Dua pencapaian untuk Home: OASE (utama) dan KI-PTKIN."""
    return [a for a in ACHIEVEMENTS if a.get("home")]
