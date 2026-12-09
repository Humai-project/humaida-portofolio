"""Aplikasi Flask untuk portofolio Humaida Athifah.

Jalankan:  python app.py   lalu buka http://127.0.0.1:5000
"""

import re
from datetime import date
from pathlib import Path

from flask import Flask, render_template, request
from markupsafe import Markup, escape

from data.achievements import ACHIEVEMENTS, CERTIFICATES, GROUPS, home_highlights
from data.profile import EDUCATION, EXPERIENCE, EXPERTISE, INTERESTS, PROFILE
from data.projects import CATEGORIES, CATEGORY_COLORS, PROJECTS, home_projects
from data.publications import PUBLISHED, RELATED_PROJECTS, WRITINGS
from data.site import CONTACTS, NAV, SITE
from data.skills import SKILL_GROUPS

BASE_DIR = Path(__file__).resolve().parent

app = Flask(__name__)
app.jinja_env.trim_blocks = True
app.jinja_env.lstrip_blocks = True


@app.template_filter("mark_words")
def mark_words(text, marks):
    """Bungkus kemunculan pertama setiap kata di `text` dengan penanda warna.

    marks: daftar (kata, warna). Teks di-escape lebih dulu, jadi aman dari injeksi HTML.
    """
    safe = str(escape(text))
    for index, (phrase, color) in enumerate(marks):
        pattern = re.compile(r"(?<!\w)" + re.escape(str(escape(phrase))) + r"(?!\w)")
        safe = pattern.sub(
            lambda m, i=index, c=color: f'<span class="mk mk--{c}" style="--i:{i}">{m.group(0)}</span>',
            safe,
            count=1,
        )
    return Markup(safe)


@app.context_processor
def inject_globals():
    """Variabel yang tersedia di semua template."""
    # Foto dicek setiap request: begitu berkasnya ada, otomatis menggantikan placeholder.
    portraits = {
        key: {**cfg, "exists": (BASE_DIR / "static" / cfg["file"]).is_file()}
        for key, cfg in PROFILE["portraits"].items()
    }
    return {
        "site": SITE,
        "nav": NAV,
        "contacts": CONTACTS,
        "profile": PROFILE,
        "portraits": portraits,
        "year": date.today().year,
        "current_endpoint": request.endpoint,
        "canonical": SITE["url"] + request.path,
    }


# --- Halaman ---------------------------------------------------------------------


@app.route("/")
def index():
    return render_template(
        "index.html",
        projects=home_projects(),
        highlights=home_highlights(),
        research=PUBLISHED[0],
        expertise=EXPERTISE,
    )


@app.route("/about")
def about():
    return render_template(
        "about.html",
        education=EDUCATION,
        interests=INTERESTS,
        skill_groups=SKILL_GROUPS,
        experience=EXPERIENCE,
    )


@app.route("/projects")
def projects():
    return render_template(
        "projects.html",
        projects=PROJECTS,
        categories=[c for c in CATEGORIES if any(p["category"] == c for p in PROJECTS)],
        category_colors=CATEGORY_COLORS,
    )


@app.route("/research")
def research():
    return render_template(
        "research.html",
        published=PUBLISHED,
        writings=WRITINGS,
        related=RELATED_PROJECTS,
    )


@app.route("/achievements")
def achievements():
    grouped = [
        (key, title, [a for a in ACHIEVEMENTS if a["group"] == key])
        for key, title in GROUPS
        if key != "courses"
    ]
    return render_template("achievements.html", grouped=grouped, certificates=CERTIFICATES)


@app.route("/contact")
def contact():
    return render_template("contact.html")


@app.errorhandler(404)
def not_found(_error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    # debug=True hanya untuk pengembangan lokal (reload otomatis saat berkas berubah).
    app.run(host="127.0.0.1", port=5000, debug=True)
