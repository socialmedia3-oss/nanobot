"""
Analisis Perbandingan Aplikasi Cek Plagiarisme
================================================
Turnitin vs Plagiarism Checker X vs Ithenticate vs Plagramme

Script ini menghasilkan analisis komprehensif dalam format Markdown
mengenai perbedaan dan alasan logis di balik perbedaan tersebut.
"""

ANALISIS = """
# 📊 Analisis Perbandingan Aplikasi Cek Plagiarisme

## 1. Gambaran Umum Aplikasi

| No | Aplikasi              | Pengembang                | Tahun Berdiri | Target Pengguna Utama              |
|----|-----------------------|---------------------------|---------------|------------------------------------|
| 1  | **Turnitin**          | Turnitin LLC (iParadigms) | 1998          | Universitas, institusi pendidikan  |
| 2  | **Plagiarism Checker X** | Plagiarism Checker X   | 2014          | Pelajar, blogger, penulis umum     |
| 3  | **iThenticate**       | Turnitin LLC              | 2004          | Peneliti, penerbit jurnal ilmiah   |
| 4  | **Plagramme**         | Plagramme                 | 2016          | Pelajar, penulis konten, freelancer|

---

## 2. Titik-Titik Perbedaan Utama

### 2.1 Database & Cakupan Sumber Referensi

| Aspek                  | Turnitin                          | Plagiarism Checker X         | iThenticate                        | Plagramme                     |
|------------------------|-----------------------------------|------------------------------|------------------------------------|-------------------------------|
| Database jurnal ilmiah | ✅ Sangat luas (160+ juta artikel)| ❌ Terbatas                  | ✅ Sangat luas (sama dgn Turnitin) | ⚠️ Sedang                    |
| Database internet      | ✅ Miliaran halaman web           | ✅ Miliaran halaman web      | ✅ Miliaran halaman web            | ✅ Miliaran halaman web       |
| Database karya mahasiswa| ✅ Ya (repository internal)       | ❌ Tidak ada                 | ❌ Tidak ada                       | ❌ Tidak ada                  |
| Buku & publikasi       | ✅ Kerjasama penerbit besar       | ⚠️ Terbatas                 | ✅ Kerjasama penerbit besar        | ⚠️ Terbatas                  |

**Alasan Logis:**
- **Turnitin** memiliki database terluas karena telah beroperasi sejak 1998 dan menjalin
  kerjasama eksklusif dengan ribuan universitas di seluruh dunia. Setiap karya yang diunggah
  mahasiswa otomatis masuk ke repository internal, menciptakan efek jaringan (network effect)
  yang tidak dimiliki kompetitor.
- **iThenticate** berbagi infrastruktur database dengan Turnitin (satu perusahaan induk),
  namun TIDAK menyimpan karya mahasiswa karena fokusnya pada peneliti profesional dan penerbit.
- **Plagiarism Checker X** dan **Plagramme** mengandalkan crawling internet publik dan API
  mesin pencari, sehingga cakupannya terbatas pada konten yang terindeks secara publik.

---

### 2.2 Metode Deteksi & Algoritma

| Aspek                     | Turnitin                    | Plagiarism Checker X      | iThenticate                 | Plagramme                  |
|---------------------------|-----------------------------|---------------------------|-----------------------------|----------------------------|
| String matching           | ✅ Advanced fingerprinting  | ✅ Basic string matching  | ✅ Advanced fingerprinting  | ✅ Moderate matching       |
| Deteksi parafrase         | ✅ Ya (AI-powered)          | ⚠️ Terbatas              | ✅ Ya (AI-powered)          | ⚠️ Terbatas               |
| Deteksi terjemahan        | ✅ Ya (cross-language)      | ❌ Tidak                  | ✅ Ya (cross-language)      | ❌ Tidak                   |
| Deteksi AI-generated text | ✅ Ya (sejak 2023)          | ❌ Tidak                  | ⚠️ Terbatas               | ❌ Tidak                   |
| Fuzzy matching            | ✅ Ya                       | ⚠️ Dasar                 | ✅ Ya                       | ⚠️ Dasar                  |

**Alasan Logis:**
- **Turnitin** menggunakan algoritma **document fingerprinting** yang canggih, memecah teks
  menjadi n-gram dan membandingkannya dengan hash di database. Investasi R&D yang besar
  (didukung pendapatan dari ribuan institusi) memungkinkan pengembangan deteksi parafrase
  dan AI-generated text.
- **Plagiarism Checker X** menggunakan pendekatan **exact string matching** yang lebih
  sederhana dan efisien secara komputasi, cocok untuk pengguna individu yang membutuhkan
  pengecekan cepat namun kurang akurat untuk parafrase kompleks.
- **iThenticate** mewarisi teknologi inti Turnitin tetapi dioptimalkan untuk dokumen
  penelitian yang lebih panjang dan teknis.
- **Plagramme** menggunakan kombinasi string matching dan beberapa heuristik tambahan,
  namun tanpa investasi R&D sebesar Turnitin.

---

### 2.3 Model Bisnis & Harga

| Aspek                | Turnitin                         | Plagiarism Checker X          | iThenticate                      | Plagramme                     |
|----------------------|----------------------------------|-------------------------------|----------------------------------|-------------------------------|
| Model harga          | Lisensi institusi (tahunan)      | Freemium + langganan          | Per dokumen / langganan          | Freemium + langganan          |
| Akses individu      | ❌ Hanya via institusi           | ✅ Ya                         | ✅ Ya (mahal)                    | ✅ Ya                         |
| Harga perkiraan      | $3-5/mahasiswa/tahun (institusi) | Gratis - $49.95/tahun         | $100/25 dokumen                  | Gratis - $9.99/bulan          |
| Free tier            | ❌ Tidak ada                     | ✅ 1000 kata/pencarian        | ❌ Tidak ada                     | ✅ Terbatas                   |

**Alasan Logis:**
- **Turnitin** menggunakan model B2B (Business-to-Business) karena value proposition
  utamanya adalah integrasi dengan LMS (Learning Management System) seperti Moodle,
  Canvas, dan Blackboard. Ini menciptakan switching cost yang tinggi bagi institusi.
- **Plagiarism Checker X** dan **Plagramme** menggunakan model freemium untuk menarik
  pengguna individu yang tidak memiliki akses institusional ke Turnitin.
- **iThenticate** mengenakan harga premium karena target pasarnya adalah penerbit jurnal
  dan peneliti yang membutuhkan akurasi tinggi dan laporan detail untuk peer review.

---

### 2.4 Integrasi & Ekosistem

| Aspek                  | Turnitin                        | Plagiarism Checker X       | iThenticate                    | Plagramme                  |
|------------------------|---------------------------------|----------------------------|--------------------------------|----------------------------|
| Integrasi LMS          | ✅ Moodle, Canvas, Blackboard   | ❌ Tidak ada               | ❌ Tidak ada                   | ❌ Tidak ada               |
| API untuk developer    | ✅ Ya                           | ⚠️ Terbatas               | ✅ Ya                          | ❌ Tidak ada               |
| Plugin browser         | ❌ Tidak                        | ✅ Ya (Chrome, Firefox)    | ❌ Tidak                       | ❌ Tidak                   |
| Aplikasi desktop       | ❌ Web-based                    | ✅ Ya (Windows, Mac)       | ❌ Web-based                   | ❌ Web-based               |
| Laporan kolaboratif    | ✅ Ya (feedback instruktur)     | ❌ Tidak                   | ✅ Ya (reviewer comments)      | ❌ Tidak                   |

**Alasan Logis:**
- **Turnitin** berinvestasi besar pada integrasi LMS karena ini adalah jalur distribusi
  utamanya. Dengan terintegrasi langsung ke platform pembelajaran, penggunaan menjadi
  seamless dan meningkatkan retensi pelanggan institusi.
- **Plagiarism Checker X** menyediakan aplikasi desktop dan plugin browser karena target
  penggunanya adalah individu yang membutuhkan akses cepat tanpa login ke platform tertentu.
- **iThenticate** fokus pada API dan integrasi dengan sistem editorial jurnal (seperti
  ScholarOne, Editorial Manager) karena target pasarnya adalah penerbit.

---

### 2.5 Akurasi & Keandalan Hasil

| Aspek                     | Turnitin        | Plagiarism Checker X | iThenticate     | Plagramme       |
|---------------------------|-----------------|----------------------|-----------------|-----------------|
| Akurasi keseluruhan       | ⭐⭐⭐⭐⭐ (95%+) | ⭐⭐⭐ (70-80%)       | ⭐⭐⭐⭐⭐ (95%+) | ⭐⭐⭐ (70-80%)  |
| False positive rate       | Rendah          | Sedang-Tinggi        | Rendah          | Sedang-Tinggi   |
| False negative rate       | Rendah          | Sedang               | Rendah          | Sedang          |
| Konsistensi hasil         | Tinggi          | Bervariasi           | Tinggi          | Bervariasi      |
| Detail laporan            | Sangat detail   | Cukup detail         | Sangat detail   | Cukup detail    |

**Alasan Logis:**
- **Turnitin & iThenticate** memiliki akurasi tertinggi karena:
  1. Database yang jauh lebih besar dan komprehensif
  2. Algoritma fingerprinting yang lebih canggih
  3. Kemampuan mendeteksi parafrase dan manipulasi teks
  4. Investasi R&D berkelanjutan selama 25+ tahun
- **Plagiarism Checker X & Plagramme** memiliki false positive lebih tinggi karena
  algoritma matching yang lebih sederhana sering menandai frasa umum (common phrases)
  sebagai plagiarisme, dan false negative lebih tinggi karena tidak dapat mendeteksi
  parafrase yang cerdik.

---

### 2.6 Format Dokumen & Bahasa

| Aspek                  | Turnitin                    | Plagiarism Checker X     | iThenticate               | Plagramme                |
|------------------------|-----------------------------|--------------------------|---------------------------|--------------------------|
| Format didukung        | PDF, DOCX, TXT, RTF, HTML  | PDF, DOCX, TXT, RTF     | PDF, DOCX, TXT, RTF      | PDF, DOCX, TXT          |
| Batas ukuran file      | 100 MB / 800 halaman       | 25.000 kata (free)       | 400 halaman               | 10.000 kata (free)      |
| Dukungan bahasa        | 30+ bahasa                  | 10+ bahasa               | 30+ bahasa                | 5+ bahasa               |
| Bahasa Indonesia       | ✅ Ya                       | ⚠️ Terbatas             | ✅ Ya                     | ⚠️ Terbatas             |

**Alasan Logis:**
- **Turnitin & iThenticate** mendukung lebih banyak bahasa karena basis pelanggan global
  mereka menuntut dukungan multibahasa. Universitas di Asia, Eropa, dan Amerika Latin
  membutuhkan pengecekan dalam bahasa lokal.
- **Plagiarism Checker X & Plagramme** memiliki dukungan bahasa terbatas karena fokus
  pasar utama mereka adalah pengguna berbahasa Inggris.

---

## 3. Tabel Ringkasan Perbandingan

| Kriteria                | Turnitin | Plagiarism Checker X | iThenticate | Plagramme |
|-------------------------|:--------:|:--------------------:|:-----------:|:---------:|
| Database                | ★★★★★    | ★★☆☆☆               | ★★★★★       | ★★☆☆☆    |
| Akurasi deteksi         | ★★★★★    | ★★★☆☆               | ★★★★★       | ★★★☆☆    |
| Deteksi parafrase       | ★★★★★    | ★★☆☆☆               | ★★★★☆       | ★★☆☆☆    |
| Deteksi AI text         | ★★★★★    | ★☆☆☆☆               | ★★★☆☆       | ★☆☆☆☆    |
| Harga terjangkau        | ★★☆☆☆    | ★★★★★               | ★☆☆☆☆       | ★★★★★    |
| Akses individu          | ★☆☆☆☆    | ★★★★★               | ★★★☆☆       | ★★★★★    |
| Integrasi LMS           | ★★★★★    | ★☆☆☆☆               | ★★☆☆☆       | ★☆☆☆☆    |
| Kemudahan penggunaan    | ★★★★☆    | ★★★★★               | ★★★☆☆       | ★★★★★    |
| Dukungan bahasa         | ★★★★★    | ★★★☆☆               | ★★★★★       | ★★☆☆☆    |
| Laporan detail          | ★★★★★    | ★★★☆☆               | ★★★★★       | ★★★☆☆    |

---

## 4. Alasan Logis Utama di Balik Perbedaan

### 4.1 Faktor Sejarah & First-Mover Advantage
Turnitin (1998) memiliki keunggulan **first-mover** yang signifikan. Dengan beroperasi
hampir 3 dekade, mereka telah mengumpulkan database karya mahasiswa terbesar di dunia.
Setiap universitas yang bergabung menambah nilai database ini, menciptakan **network effect**
yang hampir mustahil ditiru oleh kompetitor baru seperti Plagramme (2016).

### 4.2 Faktor Model Bisnis & Pendanaan
- **Turnitin** menghasilkan pendapatan ratusan juta dolar per tahun dari lisensi institusi,
  memungkinkan investasi R&D besar untuk fitur canggih seperti deteksi AI dan parafrase.
- **Plagiarism Checker X & Plagramme** beroperasi dengan model freemium dan pendapatan
  yang jauh lebih kecil, sehingga fitur deteksi mereka lebih sederhana.

### 4.3 Faktor Target Pasar
- **Turnitin** → Institusi pendidikan: membutuhkan akurasi tinggi, integrasi LMS, dan
  repository karya mahasiswa.
- **iThenticate** → Penerbit & peneliti: membutuhkan akurasi tinggi untuk peer review
  dan integritas publikasi ilmiah.
- **Plagiarism Checker X** → Individu & blogger: membutuhkan akses mudah, cepat, dan murah.
- **Plagramme** → Pelajar & freelancer: membutuhkan solusi gratis/murah untuk pengecekan dasar.

### 4.4 Faktor Teknologi & Infrastruktur
Turnitin dan iThenticate memiliki infrastruktur cloud enterprise-grade yang mampu memproses
jutaan dokumen per hari. Plagiarism Checker X dan Plagramme menggunakan infrastruktur yang
lebih sederhana, yang membatasi kecepatan dan kedalaman analisis mereka.

### 4.5 Faktor Regulasi & Kepercayaan
Turnitin telah membangun kepercayaan dengan institusi melalui sertifikasi keamanan data
(SOC 2, GDPR compliance) dan kebijakan privasi yang ketat. Ini menjadi barrier to entry
bagi kompetitor yang ingin memasuki pasar institusi pendidikan.

---

## 5. Kesimpulan

Perbedaan mendasar antara keempat aplikasi ini bukan sekadar perbedaan fitur, melainkan
mencerminkan **perbedaan fundamental dalam strategi bisnis, target pasar, dan skala operasi**:

1. **Turnitin** = Standar emas untuk institusi pendidikan (akurasi tertinggi, harga tertinggi)
2. **iThenticate** = Standar emas untuk publikasi ilmiah (akurasi setara Turnitin, fokus riset)
3. **Plagiarism Checker X** = Solusi praktis untuk individu (mudah diakses, akurasi moderat)
4. **Plagramme** = Alternatif ekonomis untuk pengecekan dasar (gratis/murah, akurasi dasar)

> **Catatan:** Tidak ada satu aplikasi yang "terbaik" secara absolut. Pilihan tergantung
> pada kebutuhan spesifik: akurasi vs harga, institusi vs individu, akademik vs konten umum.
"""


def generate_report(output_path: str = "analisis_plagiarisme.md") -> None:
    """Menulis analisis ke file Markdown."""
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ANALISIS.strip() + "\n")
    print(f"✅ Laporan berhasil ditulis ke: {output_path}")
    print(f"   Total {len(ANALISIS.splitlines())} baris analisis.")


if __name__ == "__main__":
    generate_report()
