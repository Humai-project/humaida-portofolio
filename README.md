# Portofolio Humaida Athifah

Python + Flask + Jinja2 + HTML + CSS + JavaScript vanilla. Tanpa Node.js, npm, atau proses build.

## Menjalankan di Windows (VS Code)

1. Buka folder `humaida-portfolio` di VS Code (File, Open Folder).
2. Buka terminal: Ctrl+` .
3. Sekali saja: `python -m venv .venv`, lalu `.venv\Scripts\activate`, lalu `pip install -r requirements.txt`.
   Jika muncul error "running scripts is disabled": `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.
4. Jalankan: `python app.py`, lalu buka http://127.0.0.1:5000

## Halaman

Home, About, Projects (filter kategori), Research (terbit dan belum dipublikasikan dipisah), Achievements (galeri dan lightbox), Contact, dan 404.

## Mengubah isi (semua ada di folder `data/`)

| Ingin mengubah | Berkas |
|---|---|
| Bio, pendidikan, pengalaman organisasi, bidang di Home, kalimat penutup | `data/profile.py` |
| Semester berjalan (satu tempat) | `CURRENT_SEMESTER` di `data/profile.py` |
| Skill dan ikonnya | `data/skills.py` |
| Proyek (tambah, ubah status, foto) | `data/projects.py` |
| Artikel terbit dan karya belum terbit | `data/publications.py` |
| Pencapaian, sertifikat, kursus | `data/achievements.py` |
| Email, GitHub, LinkedIn, ResearchGate, GARUDA | `data/site.py` |

Cari `TODO(konfirmasi)` di folder `data/` untuk melihat isi yang masih perlu kamu cek.

### Foto profil (dua foto berbeda)

- Home: `static/images/profile/home-portrait.webp` (latar biru)
- About: `static/images/profile/about-portrait.webp` (latar rose gold)

Timpa berkas dengan nama yang sama. Rasio terbaik 4:5, lebar minimal 800 px. Jika wajah terpotong,
ubah `focus` di `PROFILE["portraits"]` pada `data/profile.py` (angka kedua: 0% atas, 100% bawah).

### Menambah foto atau sertifikat

1. Simpan dua berkas di `static/images/<folder>/`: `nama.webp` (maks. sekitar 1800 px) dan `nama-thumb.webp` (sekitar 900 px).
2. Di berkas data, tambahkan `photo("folder/nama", alt="deskripsi gambar", caption="keterangan")`.
   Gunakan `fit="contain"` untuk dokumen dan sertifikat supaya tidak terpotong.
3. Opsional: tambahkan ukuran piksel ke `data/media.json` agar halaman tidak bergeser saat gambar dimuat.

Sebelum mengunggah sertifikat, samarkan NISN, nomor mahasiswa, dan tanggal lahir.

### Menambah proyek

Salin satu blok di `PROJECTS` pada `data/projects.py`. Isi `category` dengan salah satu kategori di `CATEGORIES`.
Jangan isi `repo` atau `status` jika belum pasti; bagian itu otomatis tidak tampil.

## Warna dan gerak

Token ada di bagian atas `static/css/style.css`: Cream #FFF6E9, Dusty Rose #E9AFAF, Butter Gold #E9B66B,
Sage #A9BDA5, Powder Blue #A9C7D8, Dark Mocha #493829. Semua teks Mocha; warna lain hanya sebagai isian.

Gerak di Home (penanda kata, pita bidang yang bisa dijeda, reveal saat scroll) otomatis mati bila perangkat
memakai pengaturan "reduce motion".

## Lightbox

Foto dan sertifikat bisa diperbesar: klik atau Enter untuk membuka, tombol panah kiri/kanan untuk berpindah,
klik gambar untuk zoom, Escape atau klik area kosong untuk menutup. Tanpa JavaScript, tautan membuka gambar penuh.

## Ikon

Ikon teknologi di `static/icons/` berasal dari Simple Icons (CC0), disimpan lokal. Lisensinya ada di folder yang sama.

## Hosting

Aplikasi ini butuh hosting yang mendukung Python (Flask). Belum ada deployment atau perubahan DNS.
