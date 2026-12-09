"""Skill per kelompok, tanpa angka atau persentase.

"icon" = berkas di static/icons/ (tanpa .svg). Jika None, yang tampil adalah huruf awal
(`mono`). Ikon teknologi dari Simple Icons (lisensi CC0), disimpan lokal.
"""


def _s(name, icon=None, mono=None):
    return {"name": name, "icon": icon, "mono": mono or name[:2]}


SKILL_GROUPS = [
    {"title": "Programming", "color": "sage",
     "items": [_s("Python", "python"), _s("JavaScript", "javascript"), _s("PHP", "php"), _s("Dart", "dart")]},
    {"title": "Web Development", "color": "gold",
     "items": [_s("HTML", "html5"), _s("CSS", "css3"), _s("Tailwind CSS", "tailwindcss"),
               _s("Laravel", "laravel"), _s("Flask", "flask")]},
    {"title": "Data & Database", "color": "rose",
     "items": [_s("MySQL", "mysql"), _s("MATLAB", None, "Ml")]},
    {"title": "Mobile Development", "color": "blue",
     "items": [_s("Flutter", "flutter")]},
    {"title": "UI/UX", "color": "sage",
     "items": [_s("UI/UX Design", "figma")]},
    {"title": "Computer Networking", "color": "gold",
     "items": [_s("Linux Debian", "debian"), _s("Instalasi dan konfigurasi Point-to-Point Connection", None, "P2P")]},
    {"title": "Productivity", "color": "rose",
     "items": [_s("Microsoft Word", None, "W"), _s("Microsoft Excel", None, "X"), _s("Microsoft PowerPoint", None, "P")]},
    {"title": "Currently Exploring", "color": "blue",
     "items": [_s("Artificial Intelligence", None, "AI"), _s("Machine Learning", None, "ML"),
               _s("Internet of Things", "espressif")]},
]
