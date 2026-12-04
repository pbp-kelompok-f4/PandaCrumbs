# Project-PandaCrumbs

## Nama Aplikasi: PandaCrumbs

## Kelas: F

## Kelompok: 4

## Anggota Kelompok:

1. Muhammad Gathfaan Nur Aziz Suhendar (2506609214)
2. Malvin Lionard (2506591753)
3. Rakhel Aqeela Hapsari Ariwibowo (2506605462)
4. Mohammad Adzka Aulia (2506657005)
5. Fayiz Mahardika Ghulam Afandi (2506617374)

## Deskripsi Aplikasi:

PandaCrumbs adalah platform berbasis web yang berfokus pada pengurangan food waste melalui pengelolaan makanan yang lebih terencana, pemanfaatan bahan sisa, serta pembentukan kebiasaan konsumsi yang lebih berkelanjutan. Aplikasi ini ditujukan terutama bagi mahasiswa, anak kos dan individu yang mengelola makanan sendiri, namun tetap dapat digunakan oleh masyarakat umum. PandaCrumbs membantu pengguna mencatat stok makanan, memantau tanggal kedaluwarsa, menemukan resep dari bahan yang tersedia, mencatat makanan yang terbuang, membagikan makanan berlebih yang masih layak konsumsi, serta mengikuti tantangan zero-waste. Melalui fitur-fitur tersebut, PandaCrumbs bertujuan membantu pengguna mengurangi jumlah makanan yang terbuang sekaligus meningkatkan kesadaran terhadap dampak finansial dan lingkungan dari food waste.

Dengan menghubungkan proses penyimpanan, pemanfaatan, pencatatan, berbagi dan pembentukan kebiasaan dalam satu platform, PandaCrumbs diharapkan dapat membantu pengguna membangun pola konsumsi makanan yang lebih efesien.

## Tautan Proyek:

- [Deployment PWS](https://mohammad-adzka-pandacrumbs.pws.cs.ui.ac.id/)
- [Desain Figma](https://www.figma.com/design/2iKWKXaQK0sTRMc11aJH2J/Untitled)

## Daftar Modul Rencana:

### Modul Smart Pantry & Expiry Tracker (Gathfaan)

Manajemen inventaris makanan dengan fitur tracker kadaluarsa otomatis

- Data utama: nama makanan, jumlah stok, tanggal kadaluarsa, tanggal masuk penyimpanan, lokasi simpan, dan jenis makanan.
- Create: Menambah bahan makanan ke dalam kulkas atau storage melalui formulir input atau menggunakan auto-complete API.
- Read: Menampilkan daftar stok bahan makanan. Daftar stok dikelompokkan berdasarkan lokasi simpan dan status urgensi masa simpan (Aman, Hampir Basi, dan Kadaluarsa)
- Update: Memperbaharui atribut-atribut yang terdapat pada bahan makanan, seperti jumlah stok, tanggal kadaluarsa, tanggal dan waktu masuk bahan makanan.
- Delete: Menghapus item bahan makanan dengan sekali klik “Tandai Habis Dikonsumsi”.
- Interaktivitas AJAX:
  - Filter instan kategori tanpa reload halaman
  - Terdapat tombol quick-consume berbasis AJAX untuk mengurangi kuantitas atau menghapus item.
- Integrasi API: Open Food Facts API untuk metadata bahan makanan secara otomatis
- Filter Autentikasi: Data inventaris hanya bisa diakses dan dikelola oleh pemilik akun
  yang telah login. Bersifat strictly private.

### Modul Leftover Recipe (Adzka)

Membantu pengguna menemukan cara mengolah bahan yang sudah tersedia melalui resep yang dibuat komunitas.

- Data utama: judul resep, daftar bahan dan takaran, langkah memasak, porsi, serta pembuat.
- Create: menambahkan resep.
- Read: melihat daftar dan detail resep.
- Update: mengubah resep milik sendiri.
- Delete: menghapus resep milik sendiri.
- AJAX: mencari resep berdasarkan bahan yang dipilih dan menambah atau menghapus bookmark.
- API: menampilkan pilihan produk Open Food Facts sebagai referensi bahan kemasan, dengan filter kategori. Resep disimpan dalam database aplikasi.
- Akses: resep dapat dibaca publik; pembuatan resep dan bookmark memerlukan login. Bookmark bersifat pribadi.

### Modul Food Waste Audit (Fayiz)

Membantu pengguna mengenali makanan yang sering terbuang, penyebabnya, dan perkiraan kerugian uang.

- Data utama: makanan, jumlah terbuang, satuan, tanggal, alasan, dan perkiraan nilai kerugian.
- Create: menambahkan catatan makanan terbuang.
- Read: melihat riwayat dan ringkasan kerugian pribadi.
- Update: mengoreksi isi catatan.
- Delete: menghapus catatan yang keliru.
- AJAX: memfilter catatan berdasarkan periode atau alasan dan memperbarui ringkasan.
- API: menampilkan referensi produk Open Food Facts yang dapat difilter menurut kategori saat mencatat makanan kemasan.
- Akses: catatan dan ringkasan hanya dapat diakses pemiliknya.

### Modul Community Food Sharing (Malvin)

Mempertemukan pengguna yang memiliki makanan berlebih dengan pengguna yang ingin mengambilnya.

- Data utama: nama makanan, deskripsi, jumlah atau porsi, batas waktu pengambilan, lokasi, pemberi, dan status penawaran.
- Create: membuat penawaran makanan.
- Read: melihat daftar dan detail penawaran.
- Update: mengubah informasi serta status penawaran milik sendiri.
- Delete: menghapus penawaran yang belum diklaim.
- AJAX: mengajukan klaim melalui modal dan memperbarui status ketersediaan.
- API: menyediakan referensi produk Open Food Facts dengan filter kategori untuk penawaran makanan kemasan. Peta berbasis OpenStreetMap menjadi fitur tambahan.
- Akses: ringkasan penawaran dapat dibaca publik; klaim memerlukan login. Kontak dan detail titik jemput dibatasi kepada pemberi dan penerima yang disetujui.

### Modul Habit Challenge (Rakhel)

Membantu pengguna menjalankan target pribadi, misalnya menghabiskan bahan yang tersedia sebelum membeli kembali.

- Data utama: rencana tantangan pribadi, target, kategori makanan sasaran, periode, serta catatan check-in.
- Create: membuat rencana tantangan pribadi.
- Read: melihat tantangan aktif, riwayat, dan progres.
- Update: mengubah target atau periode tantangan.
- Delete: menghapus rencana tantangan.
- AJAX: melakukan check-in harian dan memperbarui progres serta streak.
- API: menampilkan referensi produk Open Food Facts yang difilter berdasarkan kategori makanan sasaran tantangan.
- Akses: rencana dan progres hanya dapat dikelola oleh pemiliknya.
  Streak dihitung dari check-in; nilainya tidak diubah langsung oleh pengguna.

## Public API yang dipakai:

### Open Food Facts API ([dokumentasi](https://openfoodfacts.github.io/openfoodfacts-server/api/))

- Kami menggunakan API Open Food Facts di modul “Smart Pantry” untuk pencarian metadata produk pangan kemasan.
- Implementasi CP2 memakai pencarian eksplisit melalui tombol Cari Produk (AJAX), filter kategori, cache satu jam, dan penanganan API gagal. Nama produk, kategori, barcode, serta foto dapat menjadi referensi. Tanggal kedaluwarsa diisi pengguna dari kemasan, bukan diperkirakan dari API. Autocomplete setiap ketikan dan pemindaian barcode belum diimplementasikan.

### OpenStreetMap atau Nominatim API (https://nominatim.openstreetmap.org/) dan Leaflet.js

- Kami merencanakan penggunaan OpenStreetMap di modul “Community Food Sharing & Claim” untuk membantu geocoding alamat dan visualisasi titik jemput; integrasi ini belum diimplementasikan.
- Nantinya, nama jalan atau alamat penjemputan akan diubah menjadi koordinat latitude dan longitude, dan merender peta interaktif penjemputan donasi makanan.

## Peran Pengguna:

Peran dan hak akses berikut mencakup rancangan seluruh aplikasi. Pada CP2, akses yang sudah tersedia adalah autentikasi, pantry pribadi, resep publik, CRUD resep milik sendiri, dan bookmark pribadi. Fitur modul lain serta fungsi administrator khusus di bawah masih berupa rencana:

### Pengguna Terdaftar (Household / Student User):

yang sudah memiliki akun dan login di aplikasi/website

- Mengelola inventaris dapur pribadi (Smart Pantry).
- Menjelajahi, mengunggah, dan menandai resep olahan pangan sisa.
- Mencatat dan memantau audit pembuangan makanan rumah tangganya
- Membuat penawaran donasi makanan dan melakukan klaim paket makanan komunal
- Mengikuti tantangan gaya hidup hijau dan melakukan check-in streak harian.

### Pengguna Publik / Tamu (Unauthenticated User):

pengguna guest yang tidak login ke aplikasinya

- Menjelajahi katalog resep olahan bahan sisa (dengan menggunakan fitur read-only).
- Melihat feed makanan berlebih yang tersedia untuk dibagikan di sekitar.
- Melihat papan peringkat (leaderboard) tantangan zero-waste komunitas.

### Administrator:

- Memvalidasi laporan postingan makanan berlebih yang mencurigakan.
- Mengelola master kategori bahan pangan dan kurasi resep rekomendasi.


## Food Waste Audit dan login SSO UI

Food Waste Audit menyediakan CRUD catatan pribadi, filter periode/alasan melalui
AJAX, ringkasan kerugian, dan referensi produk Open Food Facts berdasarkan
kategori. Panduan: [Food Waste Audit](docs/FOOD-WASTE-AUDIT.md).

Login biasa tetap tersedia. Login SSO UI merupakan opsi tambahan; konfigurasi,
pemetaan akun, serta batasan endpoint dijelaskan pada [SSO UI](docs/SSO-UI.md).

Setelah memperbarui dependensi, jalankan `python manage.py migrate` dan
`python manage.py test` sebelum menggunakan atau menggabungkan perubahan.

## Integrasi Web Service (Django REST Framework)

### Alur Pengintegrasian Data
Aplikasi mobile **PandaCrumbs** (`pandacrumbs_mobile`) terhubung secara asinkron dengan situs web Django (`PandaCrumbs`) yang di-deploy pada server PWS (`https://mohammad-adzka-pandacrumbs.pws.cs.ui.ac.id/`) menggunakan **Django REST Framework (DRF)** dengan format pertukaran data **JSON**.

1. **Autentikasi & Sesi:** Pengguna melakukan login atau registrasi melalui endpoint `/auth/login/` dan `/auth/register/`. Server Django mengirimkan cookie sesi yang disimpan oleh klien Flutter (`pbp_django_auth`) untuk mengautentikasi request berikutnya.
2. **Pengambilan Data (`GET`):** Halaman-halaman pada aplikasi Flutter mengirimkan HTTP `GET` request secara asinkron ke endpoint masing-masing modul, lalu mem-parsing respons JSON ke dalam model Dart untuk ditampilkan pada UI.
3. **Pengiriman & Perubahan Data (`POST`, `PUT`/`PATCH`, `DELETE`):** Interaksi pengguna seperti menambah catatan food waste, membuat penawaran makanan, mengklaim porsi, atau melakukan check-in habit dikirimkan dalam format JSON ke endpoint DRF terkait, divalidasi oleh serializer Django, dan disimpan langsung ke database PWS.

### Daftar Endpoint API
**Base URL:** `https://mohammad-adzka-pandacrumbs.pws.cs.ui.ac.id`

| Modul | Endpoint | Method | Akses | Fungsi |
| :--- | :--- | :--- | :--- | :--- |
| **Autentikasi** | `/auth/login/` | `POST` | Publik | Login pengguna dan membuat sesi Flutter |
| **Autentikasi** | `/auth/register/` | `POST` | Publik | Registrasi akun pengguna baru |
| **Autentikasi** | `/auth/logout/` | `POST` | Login | Menghapus sesi login pengguna |
| **Smart Pantry (Gathfaan)** | `/pantry/api/` | `GET` | Login | Mengambil daftar stok pantry pribadi (CP1 read-only) |
| **Leftover Recipe (Adzka)** | `/recipes/api/` | `GET`, `POST` | Publik (`GET`); login untuk membuat dan tab mine/saved | Daftar/filter resep dan membuat resep |
| **Leftover Recipe (Adzka)** | `/recipes/api/<id>/` | `GET`, `PUT`, `PATCH`, `DELETE` | Publik (`GET`); pemilik untuk perubahan | Detail, ubah, hapus resep sendiri |
| **Leftover Recipe (Adzka)** | `/recipes/api/<id>/bookmark/` | `POST` | Login | Simpan/hapus bookmark pribadi dengan `saved: true/false` |
| **Food Waste Audit (Fayiz)** | `/waste-audit/api/` | `GET`, `POST` | Login | Mengambil riwayat & menambah catatan makanan terbuang |
| **Food Waste Audit (Fayiz)** | `/waste-audit/api/<id>/` | `GET`, `PUT`, `PATCH`, `DELETE` | Login | Melihat detail, mengubah, atau menghapus catatan pribadi |
| **Food Waste Audit (Fayiz)** | `/waste-audit/api/summary/` | `GET` | Login | Mengambil ringkasan total catatan & estimasi kerugian |
| **Community Sharing (Malvin)** | `/community/api/` | `GET`, `POST` | Publik (`GET`) / Login (`POST`) | Melihat daftar penawaran makanan & membuat penawaran baru |
| **Community Sharing (Malvin)** | `/community/api/<id>/` | `GET`, `PUT`, `PATCH`, `DELETE` | Publik (`GET`) / Login | Melihat detail, mengubah, atau menghapus penawaran milik sendiri |
| **Community Sharing (Malvin)** | `/community/api/<id>/claim/` | `POST` | Login | Mengajukan klaim porsi makanan pada penawaran tersedia |
| **Community Sharing (Malvin)** | `/community/api/<id>/claims/` | `GET` | Publik | Melihat daftar klaim pada suatu penawaran makanan |
| **Habit Challenge (Rakhel)** | `/habit-challenge/api/plans/` | `GET`, `POST` | Login | Mengambil daftar & membuat rencana tantangan pribadi |
| **Habit Challenge (Rakhel)** | `/habit-challenge/api/plans/<id>/` | `GET`, `PUT`, `PATCH`, `DELETE` | Login | Melihat detail, mengubah, atau menghapus rencana tantangan |
| **Habit Challenge (Rakhel)** | `/habit-challenge/api/completions/` | `GET`, `POST` | Login | Mengambil riwayat & mencatat check-in harian tantangan |

### API CP1 modul 1–2

Detail tersedia pada `/pantry/api/<id>/` dan `/recipes/api/<id>/`. Alias
`/api/pantry/` dan `/api/recipes/` juga tersedia. Pantry masih read-only. Recipe mendukung CRUD pemilik dan bookmark pribadi.
Kontrak data, filter, dan autentikasi: [panduan API CP1](docs/CP1-MOBILE-API.md);
kontrak penulisan: [Leftover Recipe mobile API](docs/LEFTOVER-RECIPE-API.md).
