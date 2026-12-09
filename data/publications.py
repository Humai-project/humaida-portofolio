"""Publikasi terbit dan karya riset/penulisan ilmiah yang belum dipublikasikan.

PENTING: dua daftar ini sengaja dipisah. Jangan memindahkan karya dari WRITINGS ke
PUBLISHED kecuali statusnya sudah terbit dan kamu punya tautan resminya.
Label indeksasi (SINTA) hanya diisi bila sudah diverifikasi.
"""

from data.media import photo

PUBLISHED = [
    {
        "title": "In Silico Analysis of the B28 Pro→Lys Mutation in Human Insulin",
        "venue": "Indonesian Journal of Biotechnology and Biodiversity (IJOBB)",
        "issue": "Vol. 10 No. 2 (2026)",
        "authors": "Humaida Athifah, Sri Asri Napitupulu, Akmal Wirasuta, Muhammad Alif Ibrahimauviq",
        "topic": "Bioinformatika",
        "summary": (
            "Menganalisis pengaruh mutasi asam amino B28 Pro→Lys pada struktur protein insulin "
            "manusia dengan pendekatan bioinformatika in silico. Struktur wild-type "
            "dibandingkan dengan struktur termutasi, dimodelkan dan divisualisasikan dalam 3D "
            "dengan Discovery Studio Visualizer, lalu dianalisis perubahan fleksibilitas dan "
            "bentuk strukturnya."
        ),
        "result": (
            "Mutasi Pro28 menjadi Lys28 meningkatkan fleksibilitas dan perubahan struktur lokal "
            "insulin, sementara struktur utama protein tetap stabil."
        ),
        "links": [
            {"label": "Baca artikel di IJOBB", "href": "https://ijobb.esaunggul.ac.id/index.php/IJOBB/article/view/291"},
        ],
        # TODO(konfirmasi): label SINTA 4 belum bisa diverifikasi dari halaman jurnal.
        "indexing": None,
        "cover": photo("publications/ijobb-insulin-b28", "Halaman artikel In Silico Analysis of the B28 Pro→Lys Mutation in Human Insulin di situs IJOBB", "Halaman artikel di situs IJOBB, Vol. 10 No. 2 (2026)", fit="contain"),
        "color": "blue",
    },
    {
        "title": "Rancang Bangun UI/UX Aplikasi Laundry KLIIN Berbasis Mobile",
        "venue": "Journal of Artificial Intelligence and Digital Business",
        "issue": "Vol. 5 No. 2 (2026), Mei–Juli. Terbit 23 Juni 2026",
        "authors": "Humaida Athifah, Sri Asri Napitupulu, Lulu Ilmahpudoh, Reza Syafrizal",
        "topic": "UI/UX",
        "summary": (
            "Merancang aplikasi laundry mobile KLIIN yang memudahkan pelanggan memesan layanan "
            "laundry secara online, memilih jadwal dan lokasi penjemputan, melacak status "
            "cucian, membayar lewat GoPay, transfer bank, atau COD, serta mengelola profil dan "
            "pesanan. Metodenya Design Thinking (Empathize, Define, Ideate, Prototype, Test) "
            "dengan Figma."
        ),
        "result": (
            "Menghasilkan user flow, wireframe, dan prototype high-fidelity. Pengujian "
            "usability belum dilakukan."
        ),
        "links": [
            {"label": "Baca artikel di GARUDA", "href": "https://garuda.kemdiktisaintek.go.id/documents/detail/6586249"},
        ],
        # Terverifikasi: pengumuman jurnal (28 Agustus 2026) menyebut akreditasi SINTA 5
        # mencakup sampai Vol. 5 No. 2 Tahun 2026, yaitu edisi artikel ini.
        "indexing": "Edisi ini masuk cakupan akreditasi SINTA 5 jurnal",
        "cover": photo("publications/klin-laundry-uiux", "Halaman artikel Rancang Bangun UI/UX Aplikasi Laundry KLIIN Berbasis Mobile", "Halaman artikel di situs jurnal, Vol. 5 No. 2 (2026)", fit="contain"),
        "color": "rose",
    },
]

# Belum dipublikasikan. TODO(konfirmasi): status pengerjaan tiap karya (draft, diajukan,
# dsb.). Selama belum jelas, yang tertulis hanya "Belum dipublikasikan".
WRITINGS = [
    {
        "title": "Watermarking Citra Medis yang Kuat Menggunakan Hybrid DWT-DCT-SVD dengan Alpha Adaptif dan Arnold Scrambling",
        "kind": "Academic Research",
        "topic": "Pengolahan citra",
        "summary": (
            "Penelitian tentang watermarking citra medis dengan metode hybrid DWT-DCT-SVD, "
            "alpha adaptif, dan Arnold Scrambling."
        ),
        "links": [],
        "color": "blue",
    },
    {
        "title": "Etika Islam dalam Era Disrupsi Teknologi: Studi Literatur terhadap Prinsip Maqashid Syariah dalam Pengembangan Kecerdasan Buatan untuk Kemaslahatan Umat",
        "kind": "Scientific Writing",
        "topic": "Etika AI",
        "team": "Tim MaqAiTech",
        "summary": (
            "Karya tulis ilmiah tentang bagaimana Maqashid Syariah dapat menjadi pedoman etika "
            "dalam pengembangan dan penggunaan AI agar tetap sesuai nilai-nilai Islam. "
            "Pembahasannya mencakup manfaat dan risiko AI, kejujuran, keadilan, amanah, dan "
            "tanggung jawab dalam teknologi, lima prinsip Maqashid Syariah (menjaga agama, "
            "jiwa, akal, keturunan, dan harta), tantangan seperti bias algoritma, "
            "penyalahgunaan data, pelanggaran privasi, hoaks, dan dampak sosial, serta strategi "
            "penerapannya lewat regulasi, pendidikan, riset, dan literasi digital."
        ),
        "method": "Studi literatur (library research) dengan pendekatan kualitatif deskriptif.",
        "links": [{"label": "Juara Favorit II KI-PTKIN 2025", "href": "/achievements#ki-ptkin-2025", "internal": True}],
        "color": "gold",
    },
    {
        "title": "Analisis Pengaruh Penggunaan Visual Studio Code terhadap Pemahaman Mahasiswa Informatika dalam Pembelajaran Pemrograman Web",
        "kind": "Academic Research",
        "topic": "Pendidikan informatika",
        "summary": (
            "Penelitian yang berfokus pada pemahaman mahasiswa Informatika dalam pembelajaran "
            "pemrograman web ketika memakai Visual Studio Code."
        ),
        "links": [],
        "color": "sage",
    },
    {
        "title": "Aplikasi Sistem Linear pada Jalur yang Mengalami Kemacetan di Alun-Alun Serang",
        "kind": "Academic Project",
        "topic": "Pemodelan matematika",
        "summary": (
            "Pemodelan sistem linear untuk jalur yang mengalami kemacetan di Alun-Alun Serang."
        ),
        "links": [],
        "color": "rose",
    },
]

# Proyek teknologi yang punya sisi riset; ditautkan ke halaman Projects.
RELATED_PROJECTS = [
    {"label": "HajiCare, gagasan inovasi OASE III PTKIN 2026", "href": "/projects#hajicare"},
    {"label": "Phishing Website Detection (XGBoost + GridSearchCV)", "href": "/projects#phishing-detection"},
]
