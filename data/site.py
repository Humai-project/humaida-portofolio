"""Metadata situs, navigasi, dan tautan kontak."""

SITE = {
    "title": "Humaida Athifah",
    "url": "https://humaida.web.id",
    "description": (
        "Portofolio Humaida Athifah, mahasiswa Informatika UIN Sultan Maulana "
        "Hasanuddin Banten yang tertarik pada riset, AI, dan teknologi."
    ),
    "locale": "id_ID",
}

# Navigasi utama (maksimal 6 item). "endpoint" = nama fungsi route di app.py.
NAV = [
    {"label": "Home", "endpoint": "index"},
    {"label": "About", "endpoint": "about"},
    {"label": "Projects", "endpoint": "projects"},
    {"label": "Research", "endpoint": "research"},
    {"label": "Achievements", "endpoint": "achievements"},
    {"label": "Contact", "endpoint": "contact"},
]

# "icon" = nama berkas di static/icons/ (tanpa .svg); None memakai huruf awal.
CONTACTS = [
    {
        "label": "Email",
        "href": "mailto:humaidastudy@gmail.com",
        "display": "humaidastudy@gmail.com",
        "external": False,
        "icon": "gmail",
        "note": "Jalur paling langsung untuk pertanyaan, kolaborasi, atau diskusi riset.",
    },
    {
        "label": "GitHub",
        "href": "https://github.com/Humai-project",
        "display": "github.com/Humai-project",
        "external": True,
        "icon": "github",
        "note": "Kode dan repositori proyek.",
    },
    {
        "label": "LinkedIn",
        "href": "https://www.linkedin.com/in/humaida-athifah-812866371/",
        "display": "linkedin.com/in/humaida-athifah",
        "external": True,
        "icon": "linkedin",
        "note": "Profil profesional.",
    },
    {
        "label": "ResearchGate",
        "href": "https://www.researchgate.net/profile/Humaida-Athifah?ev=hdr_xprf",
        "display": "researchgate.net/profile/Humaida-Athifah",
        "external": True,
        "icon": "researchgate",
        "note": "Profil peneliti dan publikasi.",
    },
    {
        "label": "GARUDA",
        "href": "https://garuda.kemdiktisaintek.go.id/author/view/11053544",
        "display": "garuda.kemdiktisaintek.go.id",
        "external": True,
        "icon": None,
        "note": "Daftar karya ilmiah di Garuda (Garda Rujukan Digital).",
    },
]
