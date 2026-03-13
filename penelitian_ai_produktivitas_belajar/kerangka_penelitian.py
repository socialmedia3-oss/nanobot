"""
=============================================================================
KERANGKA PENELITIAN: Pengaruh Penggunaan AI terhadap Produktivitas Belajar
=============================================================================

Skrip ini menyediakan:
1. Struktur variabel penelitian dan indikator pengukuran
2. Template kuesioner lengkap dengan skala Likert
3. Panduan pengumpulan data dan sampling
4. Kerangka analisis statistik yang direkomendasikan
5. Simulasi contoh analisis data

Jalankan: python kerangka_penelitian.py
"""

import json
from dataclasses import dataclass, field, asdict
from typing import Optional
from pathlib import Path


# =============================================================================
# 1. DEFINISI VARIABEL PENELITIAN
# =============================================================================

VARIABEL_PENELITIAN = {
    "variabel_independen": {
        "nama": "Penggunaan AI dalam Belajar",
        "indikator": [
            {
                "kode": "X1",
                "nama": "Intensitas Penggunaan",
                "deskripsi": "Frekuensi dan durasi penggunaan AI per minggu",
                "item_kuesioner": [
                    "Saya menggunakan AI (ChatGPT, Gemini, dll.) setiap hari untuk keperluan belajar.",
                    "Rata-rata saya menggunakan AI lebih dari 2 jam per hari untuk tugas akademik.",
                    "Saya menggunakan AI untuk hampir semua mata kuliah yang saya ambil.",
                    "Saya merasa tidak nyaman jika tidak menggunakan AI saat mengerjakan tugas.",
                ],
            },
            {
                "kode": "X2",
                "nama": "Jenis Penggunaan",
                "deskripsi": "Tujuan dan cara penggunaan AI dalam konteks akademik",
                "item_kuesioner": [
                    "Saya menggunakan AI untuk mencari dan merangkum referensi akademik.",
                    "Saya menggunakan AI untuk membantu menulis esai atau laporan.",
                    "Saya menggunakan AI untuk memahami konsep yang sulit dari materi kuliah.",
                    "Saya menggunakan AI untuk memeriksa dan memperbaiki tulisan saya.",
                    "Saya menggunakan AI untuk membantu mengerjakan soal latihan atau tugas.",
                    "Saya menggunakan AI untuk membantu coding atau analisis data.",
                ],
            },
            {
                "kode": "X3",
                "nama": "Kedalaman Penggunaan",
                "deskripsi": "Sejauh mana AI digunakan dalam proses belajar",
                "item_kuesioner": [
                    "Saya menggunakan AI hanya sebagai titik awal, lalu mengembangkan sendiri.",
                    "Saya selalu memverifikasi informasi yang diberikan AI dengan sumber lain.",
                    "Saya menggunakan AI untuk berdiskusi dan mendalami topik, bukan hanya mencari jawaban.",
                    "Saya menyesuaikan dan mengedit output AI sebelum menggunakannya.",
                ],
            },
        ],
    },
    "variabel_dependen": {
        "nama": "Produktivitas Belajar",
        "indikator": [
            {
                "kode": "Y1",
                "nama": "Efisiensi Waktu",
                "deskripsi": "Kemampuan menyelesaikan tugas akademik secara efisien",
                "item_kuesioner": [
                    "Saya dapat menyelesaikan tugas kuliah lebih cepat dibandingkan sebelum menggunakan AI.",
                    "Penggunaan AI membantu saya mengatur waktu belajar dengan lebih baik.",
                    "Saya memiliki lebih banyak waktu untuk mempelajari materi secara mendalam.",
                    "Saya dapat mengerjakan lebih banyak tugas dalam waktu yang sama.",
                ],
            },
            {
                "kode": "Y2",
                "nama": "Kualitas Output Akademik",
                "deskripsi": "Kualitas hasil kerja akademik yang dihasilkan",
                "item_kuesioner": [
                    "Kualitas tugas dan makalah saya meningkat sejak menggunakan AI.",
                    "Saya mendapatkan nilai yang lebih baik pada tugas yang dikerjakan dengan bantuan AI.",
                    "Dosen memberikan feedback positif terhadap tugas yang saya kerjakan.",
                    "Saya merasa hasil kerja saya lebih terstruktur dan komprehensif.",
                ],
            },
            {
                "kode": "Y3",
                "nama": "Pemahaman Materi",
                "deskripsi": "Tingkat pemahaman terhadap materi perkuliahan",
                "item_kuesioner": [
                    "Saya merasa lebih memahami materi kuliah dengan bantuan AI.",
                    "AI membantu saya memahami konsep yang sebelumnya sulit dipahami.",
                    "Saya dapat menjelaskan kembali materi yang saya pelajari dengan bantuan AI.",
                    "Pemahaman saya terhadap materi bertahan lama, bukan hanya sesaat.",
                ],
            },
            {
                "kode": "Y4",
                "nama": "Output Akademik",
                "deskripsi": "Jumlah dan capaian akademik secara keseluruhan",
                "item_kuesioner": [
                    "IPK saya meningkat sejak aktif menggunakan AI dalam belajar.",
                    "Saya lebih produktif dalam menghasilkan karya akademik (makalah, presentasi, dll.).",
                    "Saya lebih aktif berpartisipasi dalam diskusi kelas.",
                    "Saya merasa lebih siap menghadapi ujian.",
                ],
            },
        ],
    },
    "variabel_moderasi": {
        "nama": "Faktor Moderasi",
        "indikator": [
            {
                "kode": "M1",
                "nama": "Literasi AI",
                "deskripsi": "Pemahaman tentang cara kerja, kemampuan, dan keterbatasan AI",
                "item_kuesioner": [
                    "Saya memahami bahwa AI dapat menghasilkan informasi yang tidak akurat (hallucination).",
                    "Saya mengetahui keterbatasan AI dalam memberikan jawaban yang selalu benar.",
                    "Saya memahami cara kerja dasar AI generatif (seperti ChatGPT).",
                    "Saya mampu mengevaluasi kualitas output yang dihasilkan AI.",
                    "Saya mengetahui isu etika terkait penggunaan AI dalam konteks akademik.",
                ],
            },
            {
                "kode": "M2",
                "nama": "Motivasi Belajar",
                "deskripsi": "Tingkat motivasi intrinsik dan ekstrinsik dalam belajar",
                "item_kuesioner": [
                    "Saya belajar karena saya benar-benar ingin memahami materi (bukan hanya untuk nilai).",
                    "Saya menikmati proses belajar dan menemukan hal-hal baru.",
                    "Saya tetap berusaha memahami materi secara mandiri meskipun AI bisa memberikan jawaban.",
                    "Saya memiliki tujuan akademik yang jelas dan termotivasi untuk mencapainya.",
                ],
            },
            {
                "kode": "M3",
                "nama": "Kemandirian Belajar",
                "deskripsi": "Kemampuan mengatur dan mengarahkan proses belajar sendiri",
                "item_kuesioner": [
                    "Saya mampu merencanakan jadwal belajar saya sendiri.",
                    "Saya dapat menentukan kapan harus menggunakan AI dan kapan harus belajar mandiri.",
                    "Saya memiliki strategi belajar yang jelas, dengan atau tanpa AI.",
                    "Saya mampu mengevaluasi kemajuan belajar saya sendiri.",
                ],
            },
        ],
    },
}


# =============================================================================
# 2. TEMPLATE KUESIONER LENGKAP
# =============================================================================

SKALA_LIKERT = {
    1: "Sangat Tidak Setuju (STS)",
    2: "Tidak Setuju (TS)",
    3: "Netral (N)",
    4: "Setuju (S)",
    5: "Sangat Setuju (SS)",
}

BAGIAN_KUESIONER = [
    {
        "bagian": "A",
        "judul": "Data Demografis",
        "tipe": "isian",
        "pertanyaan": [
            {"kode": "A1", "pertanyaan": "Nama (opsional)", "tipe": "teks"},
            {"kode": "A2", "pertanyaan": "Jenis Kelamin", "tipe": "pilihan", "opsi": ["Laki-laki", "Perempuan"]},
            {"kode": "A3", "pertanyaan": "Usia", "tipe": "angka"},
            {"kode": "A4", "pertanyaan": "Program Studi", "tipe": "teks"},
            {"kode": "A5", "pertanyaan": "Fakultas", "tipe": "teks"},
            {"kode": "A6", "pertanyaan": "Semester saat ini", "tipe": "angka"},
            {"kode": "A7", "pertanyaan": "IPK terakhir", "tipe": "angka_desimal"},
            {
                "kode": "A8",
                "pertanyaan": "Perangkat utama yang digunakan untuk belajar",
                "tipe": "pilihan",
                "opsi": ["Laptop/PC pribadi", "Smartphone", "Tablet", "Komputer kampus/warnet"],
            },
            {
                "kode": "A9",
                "pertanyaan": "Kualitas akses internet",
                "tipe": "pilihan",
                "opsi": ["Sangat baik", "Baik", "Cukup", "Kurang baik", "Sangat kurang"],
            },
        ],
    },
    {
        "bagian": "B",
        "judul": "Profil Penggunaan AI",
        "tipe": "isian",
        "pertanyaan": [
            {
                "kode": "B1",
                "pertanyaan": "Platform AI yang paling sering digunakan (boleh pilih lebih dari satu)",
                "tipe": "pilihan_ganda",
                "opsi": [
                    "ChatGPT (OpenAI)",
                    "Google Gemini",
                    "Microsoft Copilot",
                    "Perplexity AI",
                    "Claude (Anthropic)",
                    "DeepSeek",
                    "Grammarly AI",
                    "Quillbot",
                    "Lainnya (sebutkan)",
                ],
            },
            {
                "kode": "B2",
                "pertanyaan": "Sudah berapa lama Anda menggunakan AI untuk keperluan belajar?",
                "tipe": "pilihan",
                "opsi": [
                    "Kurang dari 3 bulan",
                    "3-6 bulan",
                    "6-12 bulan",
                    "1-2 tahun",
                    "Lebih dari 2 tahun",
                ],
            },
            {
                "kode": "B3",
                "pertanyaan": "Rata-rata berapa kali per minggu Anda menggunakan AI untuk belajar?",
                "tipe": "pilihan",
                "opsi": [
                    "1-2 kali",
                    "3-4 kali",
                    "5-6 kali",
                    "Setiap hari",
                    "Beberapa kali sehari",
                ],
            },
            {
                "kode": "B4",
                "pertanyaan": "Rata-rata berapa lama per sesi Anda menggunakan AI?",
                "tipe": "pilihan",
                "opsi": [
                    "Kurang dari 15 menit",
                    "15-30 menit",
                    "30-60 menit",
                    "1-2 jam",
                    "Lebih dari 2 jam",
                ],
            },
            {
                "kode": "B5",
                "pertanyaan": "Apakah Anda menggunakan versi berbayar (premium) dari platform AI?",
                "tipe": "pilihan",
                "opsi": ["Ya", "Tidak", "Pernah, tapi sekarang tidak lagi"],
            },
        ],
    },
    {
        "bagian": "C",
        "judul": "Penggunaan AI dalam Belajar (Variabel Independen)",
        "tipe": "likert",
        "catatan": "Berikan penilaian 1-5 sesuai skala Likert",
    },
    {
        "bagian": "D",
        "judul": "Produktivitas Belajar (Variabel Dependen)",
        "tipe": "likert",
        "catatan": "Berikan penilaian 1-5 sesuai skala Likert",
    },
    {
        "bagian": "E",
        "judul": "Faktor Moderasi (Literasi AI, Motivasi, Kemandirian)",
        "tipe": "likert",
        "catatan": "Berikan penilaian 1-5 sesuai skala Likert",
    },
    {
        "bagian": "F",
        "judul": "Persepsi Dampak AI",
        "tipe": "likert",
        "pertanyaan_tambahan": [
            "Penggunaan AI membuat saya malas berpikir sendiri.",
            "Saya khawatir terlalu bergantung pada AI dalam belajar.",
            "Menurut saya, menggunakan AI untuk mengerjakan tugas tanpa modifikasi adalah bentuk plagiarisme.",
            "Saya merasa kemampuan berpikir kritis saya menurun sejak sering menggunakan AI.",
            "AI seharusnya diintegrasikan secara resmi ke dalam kurikulum perkuliahan.",
            "Dosen perlu memberikan panduan yang jelas tentang penggunaan AI yang diperbolehkan.",
        ],
    },
    {
        "bagian": "G",
        "judul": "Pertanyaan Terbuka",
        "tipe": "terbuka",
        "pertanyaan": [
            {
                "kode": "G1",
                "pertanyaan": "Ceritakan pengalaman paling positif Anda menggunakan AI dalam belajar.",
            },
            {
                "kode": "G2",
                "pertanyaan": "Ceritakan pengalaman negatif atau tantangan yang Anda hadapi saat menggunakan AI untuk belajar.",
            },
            {
                "kode": "G3",
                "pertanyaan": "Menurut Anda, bagaimana seharusnya AI digunakan dalam proses pembelajaran di perguruan tinggi?",
            },
        ],
    },
]


# =============================================================================
# 3. PANDUAN SAMPLING DAN PENGUMPULAN DATA
# =============================================================================

PANDUAN_SAMPLING = {
    "populasi": "Seluruh mahasiswa aktif di universitas target yang pernah menggunakan AI untuk keperluan belajar",
    "teknik_sampling": "Proportionate Stratified Random Sampling",
    "stratifikasi": [
        "Fakultas/rumpun ilmu (Sains & Teknologi, Sosial & Humaniora, Kesehatan, dll.)",
        "Jenjang semester (awal: 1-2, menengah: 3-4, akhir: 5-8+)",
    ],
    "ukuran_sampel": {
        "metode_perhitungan": "Rumus Slovin atau tabel Krejcie-Morgan",
        "rekomendasi_minimum": 200,
        "rekomendasi_ideal": "300-400 responden",
        "catatan": "Untuk analisis SEM, disarankan minimal 200 responden (Hair et al., 2019)",
    },
    "kriteria_inklusi": [
        "Mahasiswa aktif (terdaftar pada semester berjalan)",
        "Pernah menggunakan minimal satu platform AI untuk keperluan belajar",
        "Bersedia menjadi responden dan mengisi kuesioner secara lengkap",
    ],
    "kriteria_eksklusi": [
        "Mahasiswa cuti akademik",
        "Mahasiswa yang belum pernah menggunakan AI sama sekali",
    ],
    "metode_distribusi_kuesioner": [
        "Google Forms / Microsoft Forms (online)",
        "Distribusi melalui grup WhatsApp/Telegram kelas",
        "Koordinasi dengan dosen pengampu mata kuliah",
        "Penyebaran melalui media sosial kampus",
    ],
}


# =============================================================================
# 4. KERANGKA ANALISIS STATISTIK
# =============================================================================

RENCANA_ANALISIS = {
    "tahap_1_uji_instrumen": {
        "nama": "Uji Validitas dan Reliabilitas",
        "metode": [
            {
                "uji": "Uji Validitas",
                "teknik": "Corrected Item-Total Correlation",
                "kriteria": "r hitung > r tabel (α = 0.05)",
                "alternatif": "Confirmatory Factor Analysis (CFA)",
            },
            {
                "uji": "Uji Reliabilitas",
                "teknik": "Cronbach's Alpha",
                "kriteria": "α ≥ 0.70 (acceptable), α ≥ 0.80 (good)",
            },
        ],
        "tools_python": ["pandas", "scipy.stats", "factor_analyzer"],
    },
    "tahap_2_analisis_deskriptif": {
        "nama": "Analisis Deskriptif",
        "metode": [
            "Distribusi frekuensi dan persentase untuk data demografis",
            "Mean, median, modus, standar deviasi untuk variabel penelitian",
            "Kategorisasi tingkat penggunaan AI (rendah, sedang, tinggi)",
            "Visualisasi data (histogram, bar chart, pie chart)",
        ],
        "tools_python": ["pandas", "numpy", "matplotlib", "seaborn"],
    },
    "tahap_3_uji_asumsi": {
        "nama": "Uji Asumsi Klasik",
        "metode": [
            {
                "uji": "Uji Normalitas",
                "teknik": "Kolmogorov-Smirnov / Shapiro-Wilk",
                "kriteria": "p-value > 0.05",
            },
            {
                "uji": "Uji Linearitas",
                "teknik": "Test for Linearity (ANOVA)",
                "kriteria": "Sig. Linearity < 0.05",
            },
            {
                "uji": "Uji Multikolinearitas",
                "teknik": "Variance Inflation Factor (VIF)",
                "kriteria": "VIF < 10 (idealnya < 5)",
            },
            {
                "uji": "Uji Heteroskedastisitas",
                "teknik": "Uji Glejser / Breusch-Pagan",
                "kriteria": "p-value > 0.05",
            },
        ],
        "tools_python": ["scipy.stats", "statsmodels"],
    },
    "tahap_4_uji_hipotesis": {
        "nama": "Uji Hipotesis",
        "metode": [
            {
                "hipotesis": "H1 - Pengaruh penggunaan AI terhadap produktivitas",
                "teknik": "Regresi Linear Berganda",
                "tools": "statsmodels.api.OLS",
            },
            {
                "hipotesis": "H2 & H3 - Efek moderasi literasi AI dan motivasi",
                "teknik": "Moderated Regression Analysis (MRA)",
                "tools": "statsmodels (interaction terms)",
            },
            {
                "hipotesis": "H4 - Perbedaan antar kelompok pengguna",
                "teknik": "One-Way ANOVA + Post Hoc (Tukey HSD)",
                "tools": "scipy.stats.f_oneway, statsmodels.stats.multicomp",
            },
            {
                "hipotesis": "H5 - Hubungan non-linear (kurva U terbalik)",
                "teknik": "Polynomial Regression (kuadratik)",
                "tools": "numpy.polyfit, statsmodels",
            },
        ],
        "tools_python": ["statsmodels", "scipy.stats", "sklearn"],
    },
    "tahap_5_analisis_lanjutan": {
        "nama": "Analisis Lanjutan (Opsional)",
        "metode": [
            {
                "analisis": "Structural Equation Modeling (SEM)",
                "deskripsi": "Untuk menguji model secara simultan",
                "tools": "semopy / lavaan (R)",
            },
            {
                "analisis": "Analisis Klaster",
                "deskripsi": "Mengelompokkan mahasiswa berdasarkan pola penggunaan AI",
                "tools": "sklearn.cluster.KMeans",
            },
            {
                "analisis": "Analisis Tematik",
                "deskripsi": "Untuk data kualitatif dari pertanyaan terbuka",
                "tools": "Manual coding / NVivo",
            },
        ],
    },
}


# =============================================================================
# 5. FUNGSI UTILITAS
# =============================================================================


def cetak_header(judul: str, karakter: str = "=", lebar: int = 70) -> None:
    """Mencetak header dengan format yang rapi."""
    print(f"\n{karakter * lebar}")
    print(f"  {judul}")
    print(f"{karakter * lebar}")


def cetak_variabel_penelitian() -> None:
    """Menampilkan seluruh variabel penelitian beserta indikator dan item kuesioner."""
    cetak_header("VARIABEL PENELITIAN DAN INDIKATOR")

    for tipe, data in VARIABEL_PENELITIAN.items():
        label = tipe.replace("_", " ").upper()
        print(f"\n{'─' * 60}")
        print(f"  {label}: {data['nama']}")
        print(f"{'─' * 60}")

        for indikator in data["indikator"]:
            print(f"\n  [{indikator['kode']}] {indikator['nama']}")
            print(f"  Deskripsi: {indikator['deskripsi']}")
            print(f"  Item Kuesioner:")
            for i, item in enumerate(indikator["item_kuesioner"], 1):
                print(f"    {indikator['kode']}.{i}. {item}")


def cetak_template_kuesioner() -> None:
    """Menampilkan template kuesioner lengkap."""
    cetak_header("TEMPLATE KUESIONER PENELITIAN")

    print("\nJudul: Pengaruh Penggunaan AI terhadap Produktivitas Belajar Mahasiswa")
    print("\nSkala Likert yang digunakan:")
    for nilai, label in SKALA_LIKERT.items():
        print(f"  {nilai} = {label}")

    for bagian in BAGIAN_KUESIONER:
        print(f"\n{'─' * 60}")
        print(f"  BAGIAN {bagian['bagian']}: {bagian['judul']}")
        print(f"{'─' * 60}")

        if bagian["tipe"] == "isian" and "pertanyaan" in bagian:
            for p in bagian["pertanyaan"]:
                tipe_info = f" [{p['tipe']}]"
                print(f"  {p['kode']}. {p['pertanyaan']}{tipe_info}")
                if "opsi" in p:
                    for opsi in p["opsi"]:
                        print(f"       ○ {opsi}")

        elif bagian["tipe"] == "likert":
            print(f"  Catatan: {bagian.get('catatan', '')}")
            if "pertanyaan_tambahan" in bagian:
                for i, item in enumerate(bagian["pertanyaan_tambahan"], 1):
                    print(f"  {bagian['bagian']}{i}. {item}  [1] [2] [3] [4] [5]")

        elif bagian["tipe"] == "terbuka" and "pertanyaan" in bagian:
            for p in bagian["pertanyaan"]:
                print(f"  {p['kode']}. {p['pertanyaan']}")
                print(f"       _______________________________________________")


def cetak_panduan_sampling() -> None:
    """Menampilkan panduan sampling."""
    cetak_header("PANDUAN SAMPLING DAN PENGUMPULAN DATA")

    print(f"\n  Populasi: {PANDUAN_SAMPLING['populasi']}")
    print(f"  Teknik: {PANDUAN_SAMPLING['teknik_sampling']}")

    print(f"\n  Stratifikasi:")
    for s in PANDUAN_SAMPLING["stratifikasi"]:
        print(f"    • {s}")

    ukuran = PANDUAN_SAMPLING["ukuran_sampel"]
    print(f"\n  Ukuran Sampel:")
    print(f"    Metode: {ukuran['metode_perhitungan']}")
    print(f"    Minimum: {ukuran['rekomendasi_minimum']} responden")
    print(f"    Ideal: {ukuran['rekomendasi_ideal']}")
    print(f"    Catatan: {ukuran['catatan']}")

    print(f"\n  Kriteria Inklusi:")
    for k in PANDUAN_SAMPLING["kriteria_inklusi"]:
        print(f"    ✓ {k}")

    print(f"\n  Kriteria Eksklusi:")
    for k in PANDUAN_SAMPLING["kriteria_eksklusi"]:
        print(f"    ✗ {k}")

    print(f"\n  Metode Distribusi Kuesioner:")
    for m in PANDUAN_SAMPLING["metode_distribusi_kuesioner"]:
        print(f"    → {m}")


def cetak_rencana_analisis() -> None:
    """Menampilkan rencana analisis statistik."""
    cetak_header("RENCANA ANALISIS STATISTIK")

    for tahap_key, tahap in RENCANA_ANALISIS.items():
        print(f"\n{'─' * 60}")
        print(f"  {tahap['nama']}")
        print(f"{'─' * 60}")

        for item in tahap["metode"]:
            if isinstance(item, dict):
                for k, v in item.items():
                    print(f"    {k}: {v}")
                print()
            else:
                print(f"    • {item}")

        if "tools_python" in tahap:
            print(f"    Library Python: {', '.join(tahap['tools_python'])}")


def hitung_total_item_kuesioner() -> dict:
    """Menghitung total item kuesioner per variabel."""
    hasil = {}
    total = 0

    for tipe, data in VARIABEL_PENELITIAN.items():
        jumlah = sum(len(ind["item_kuesioner"]) for ind in data["indikator"])
        hasil[data["nama"]] = jumlah
        total += jumlah

    # Tambahkan item dari bagian F (Persepsi Dampak)
    for bagian in BAGIAN_KUESIONER:
        if bagian["bagian"] == "F" and "pertanyaan_tambahan" in bagian:
            jumlah_f = len(bagian["pertanyaan_tambahan"])
            hasil["Persepsi Dampak AI"] = jumlah_f
            total += jumlah_f

    hasil["TOTAL ITEM LIKERT"] = total
    return hasil


def ekspor_ke_json(output_path: str = "kerangka_penelitian_output.json") -> None:
    """Mengekspor seluruh kerangka penelitian ke file JSON."""
    data_ekspor = {
        "judul_penelitian": "Pengaruh Penggunaan Artificial Intelligence (AI) terhadap Produktivitas Belajar Mahasiswa",
        "variabel_penelitian": VARIABEL_PENELITIAN,
        "skala_likert": {str(k): v for k, v in SKALA_LIKERT.items()},
        "bagian_kuesioner": BAGIAN_KUESIONER,
        "panduan_sampling": PANDUAN_SAMPLING,
        "rencana_analisis": RENCANA_ANALISIS,
        "total_item_kuesioner": hitung_total_item_kuesioner(),
    }

    path = Path(output_path)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data_ekspor, f, ensure_ascii=False, indent=2)

    print(f"\n✅ Data berhasil diekspor ke: {path.resolve()}")


# =============================================================================
# 6. MAIN — JALANKAN SEMUA OUTPUT
# =============================================================================

def main():
    """Fungsi utama untuk menampilkan seluruh kerangka penelitian."""

    cetak_header("KERANGKA PENELITIAN", "█", 70)
    print("  Pengaruh Penggunaan AI terhadap Produktivitas Belajar Mahasiswa")
    cetak_header("", "█", 70)

    # Tampilkan variabel penelitian
    cetak_variabel_penelitian()

    # Tampilkan template kuesioner
    cetak_template_kuesioner()

    # Tampilkan panduan sampling
    cetak_panduan_sampling()

    # Tampilkan rencana analisis
    cetak_rencana_analisis()

    # Hitung dan tampilkan total item
    cetak_header("RINGKASAN JUMLAH ITEM KUESIONER")
    total_items = hitung_total_item_kuesioner()
    for nama, jumlah in total_items.items():
        prefix = "  ➤ " if nama != "TOTAL ITEM LIKERT" else "\n  ★ "
        print(f"{prefix}{nama}: {jumlah} item")

    # Ekspor ke JSON
    cetak_header("EKSPOR DATA")
    ekspor_ke_json()

    # Pesan penutup
    cetak_header("CATATAN PENTING", "─", 70)
    print("""
  1. Dokumen ini adalah kerangka awal yang perlu disesuaikan dengan
     arahan dosen pembimbing.
  2. Kuesioner perlu diuji coba (pilot test) pada 30-50 responden
     sebelum distribusi final.
  3. Pastikan mendapatkan izin etik penelitian (ethical clearance)
     dari komite etik universitas.
  4. Untuk analisis SEM, disarankan menggunakan software SmartPLS
     atau AMOS sebagai alternatif selain Python.
  5. Data kualitatif dari pertanyaan terbuka dianalisis menggunakan
     analisis tematik (Braun & Clarke, 2006).
    """)


if __name__ == "__main__":
    main()
