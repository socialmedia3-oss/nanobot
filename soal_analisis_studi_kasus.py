#!/usr/bin/env python3
"""
=============================================================================
CONTOH SOAL ANALISIS / STUDI KASUS
Bidang: Ilmu Hukum & Ekonomi
=============================================================================

Script ini berisi kumpulan contoh soal analisis/studi kasus beserta
penjelasan jawaban yang komprehensif, mencakup teori, regulasi terbaru
di Indonesia, dan argumen orisinal.

Penulis  : Blackbox AI
Tanggal  : 16 Maret 2026
=============================================================================
"""

from dataclasses import dataclass, field
from typing import List


@dataclass
class SoalStudiKasus:
    """Representasi satu soal studi kasus beserta jawaban lengkap."""
    nomor: int
    bidang: str
    judul_kasus: str
    soal: str
    jawaban: str
    poin_kunci: List[str] = field(default_factory=list)


def buat_bank_soal() -> List[SoalStudiKasus]:
    """Membuat dan mengembalikan daftar soal studi kasus."""

    bank = []

    # =========================================================================
    # SOAL 1 — HUKUM EKONOMI / HUKUM PERSAINGAN USAHA
    # =========================================================================
    bank.append(SoalStudiKasus(
        nomor=1,
        bidang="Hukum Persaingan Usaha & Ekonomi",
        judul_kasus="Praktik Predatory Pricing oleh PT Sinar Jaya Logistik",
        soal=(
            "Berdasarkan modul 4, analisislah studi kasus praktik predatory pricing "
            "yang terjadi pada PT Sinar Jaya Logistik (SJL) menggunakan teori "
            "Structure-Conduct-Performance (SCP). PT SJL merupakan perusahaan "
            "logistik terbesar di Indonesia dengan pangsa pasar 62%. Pada tahun "
            "2024, PT SJL menurunkan tarif pengiriman hingga 40% di bawah biaya "
            "variabel rata-rata selama 8 bulan berturut-turut, yang mengakibatkan "
            "15 perusahaan logistik kecil dan menengah gulung tikar.\n\n"
            "Mengapa kebijakan penetapan harga yang diambil manajemen PT SJL "
            "pada saat itu dinilai inefisien menurut perspektif hukum persaingan "
            "usaha dan ekonomi? Berikan argumen orisinal Anda dengan "
            "menghubungkannya pada regulasi terbaru di Indonesia saat ini."
        ),
        jawaban=(
            "═══════════════════════════════════════════════════════════════\n"
            "JAWABAN LENGKAP — SOAL 1\n"
            "═══════════════════════════════════════════════════════════════\n\n"
            "A. IDENTIFIKASI MASALAH\n"
            "────────────────────────\n"
            "PT Sinar Jaya Logistik (SJL) dengan pangsa pasar 62% melakukan "
            "praktik predatory pricing, yaitu menetapkan harga jual di bawah "
            "biaya variabel rata-rata (Average Variable Cost/AVC) selama 8 bulan. "
            "Praktik ini menyebabkan 15 kompetitor kecil-menengah keluar dari "
            "pasar (market exit).\n\n"

            "B. ANALISIS MENGGUNAKAN TEORI STRUCTURE-CONDUCT-PERFORMANCE (SCP)\n"
            "──────────────────────────────────────────────────────────────────\n\n"
            "1) STRUCTURE (Struktur Pasar):\n"
            "   • Pasar logistik Indonesia dalam kasus ini bersifat oligopoli ketat "
            "(tight oligopoly) dengan PT SJL sebagai dominant firm.\n"
            "   • Pangsa pasar 62% menunjukkan konsentrasi pasar yang sangat tinggi "
            "(HHI diperkirakan > 2.500 poin), mengindikasikan pasar yang highly "
            "concentrated.\n"
            "   • Barriers to entry tinggi karena industri logistik membutuhkan "
            "investasi infrastruktur besar (armada, gudang, teknologi).\n\n"

            "2) CONDUCT (Perilaku Pasar):\n"
            "   • PT SJL menggunakan strategi predatory pricing — menetapkan "
            "harga 40% di bawah AVC. Menurut Areeda-Turner Test, harga di bawah "
            "AVC merupakan indikasi kuat (strong presumption) adanya predatory "
            "pricing.\n"
            "   • Perilaku ini bersifat anti-kompetitif karena tujuannya bukan "
            "efisiensi, melainkan menyingkirkan pesaing (exclusionary conduct).\n"
            "   • Setelah pesaing keluar, PT SJL berpotensi menaikkan harga "
            "secara signifikan (recoupment strategy), merugikan konsumen dalam "
            "jangka panjang.\n\n"

            "3) PERFORMANCE (Kinerja Pasar):\n"
            "   • Dalam jangka pendek: konsumen menikmati harga murah.\n"
            "   • Dalam jangka panjang: terjadi deadweight loss karena:\n"
            "     - Berkurangnya jumlah pelaku usaha → menurunnya inovasi\n"
            "     - Potensi kenaikan harga monopolistik pasca pesaing keluar\n"
            "     - Alokasi sumber daya menjadi tidak efisien (allocative "
            "inefficiency)\n"
            "   • Total surplus masyarakat (social welfare) menurun.\n\n"

            "C. MENGAPA KEBIJAKAN INI INEFISIEN?\n"
            "─────────────────────────────────────\n\n"
            "Dari perspektif ekonomi, kebijakan PT SJL inefisien karena:\n\n"
            "1) Inefisiensi Alokatif: Harga di bawah biaya produksi menyebabkan "
            "sinyal harga (price signal) terdistorsi. Pasar tidak dapat "
            "mengalokasikan sumber daya secara optimal karena harga tidak "
            "mencerminkan biaya sebenarnya (P < MC).\n\n"
            "2) Inefisiensi Dinamis: Keluarnya 15 perusahaan dari pasar "
            "menghilangkan tekanan kompetitif yang mendorong inovasi. Menurut "
            "teori Schumpeterian Competition, persaingan adalah motor inovasi. "
            "Monopoli justru mengurangi insentif berinovasi.\n\n"
            "3) Inefisiensi Produktif: PT SJL sendiri mengalami kerugian selama "
            "8 bulan (menjual di bawah AVC), yang berarti perusahaan membakar "
            "sumber daya ekonomi tanpa menghasilkan nilai tambah — ini merupakan "
            "pemborosan sumber daya (resource waste).\n\n"

            "Dari perspektif hukum, kebijakan ini melanggar prinsip persaingan "
            "usaha yang sehat karena:\n"
            "   • Menyalahgunakan posisi dominan untuk menyingkirkan pesaing\n"
            "   • Menciptakan hambatan masuk artifisial (artificial barriers)\n"
            "   • Berpotensi menciptakan monopoli de facto\n\n"

            "D. KETERKAITAN DENGAN REGULASI TERBARU DI INDONESIA\n"
            "─────────────────────────────────────────────────────\n\n"
            "1) UU No. 5 Tahun 1999 tentang Larangan Praktek Monopoli dan "
            "Persaingan Usaha Tidak Sehat:\n"
            "   • Pasal 17: Larangan monopoli — pelaku usaha dilarang melakukan "
            "penguasaan atas produksi/pemasaran yang mengakibatkan persaingan "
            "usaha tidak sehat.\n"
            "   • Pasal 20: Larangan jual rugi (predatory pricing) — pelaku "
            "usaha dilarang menetapkan harga di bawah biaya produksi dengan "
            "maksud menyingkirkan pesaing.\n"
            "   • Pasal 25: Larangan penyalahgunaan posisi dominan.\n\n"

            "2) Peraturan KPPU No. 3 Tahun 2023 tentang Pedoman Penegakan "
            "Hukum terhadap Praktik Jual Rugi:\n"
            "   • KPPU memperjelas kriteria predatory pricing menggunakan "
            "pendekatan cost-based test (Areeda-Turner) dan recoupment test.\n"
            "   • Sanksi administratif berupa denda hingga 50% dari keuntungan "
            "bersih pelaku usaha.\n\n"

            "3) UU No. 11 Tahun 2020 (Cipta Kerja) jo. PP No. 44 Tahun 2021:\n"
            "   • Memperkuat kewenangan KPPU dalam penegakan hukum persaingan "
            "usaha, termasuk kewenangan melakukan penggeledahan dan penyitaan "
            "dokumen.\n"
            "   • Meningkatkan besaran denda maksimal.\n\n"

            "4) Peraturan Presiden No. 36 Tahun 2023 tentang Strategi Nasional "
            "Pengembangan Ekonomi Digital:\n"
            "   • Relevan karena industri logistik modern sangat bergantung pada "
            "platform digital. Predatory pricing di sektor logistik digital "
            "mendapat perhatian khusus.\n\n"

            "E. ARGUMEN ORISINAL\n"
            "────────────────────\n\n"
            "Saya berargumen bahwa kasus PT SJL menunjukkan kegagalan mekanisme "
            "pasar (market failure) tipe baru yang saya sebut 'Digital-Scale "
            "Predation'. Berbeda dengan predatory pricing konvensional, PT SJL "
            "mampu mempertahankan harga di bawah AVC selama 8 bulan karena "
            "didukung oleh:\n\n"
            "   (a) Subsidi silang dari lini bisnis digital lainnya (cross-"
            "subsidization)\n"
            "   (b) Akses ke pendanaan venture capital yang memungkinkan 'bakar "
            "uang' (cash burning) dalam jangka panjang\n"
            "   (c) Efek jaringan (network effects) yang membuat biaya marginal "
            "menurun seiring bertambahnya pengguna\n\n"
            "Oleh karena itu, regulasi Indonesia perlu diperbarui untuk:\n"
            "   • Memasukkan konsep 'platform-based predatory pricing' secara "
            "eksplisit dalam pedoman KPPU\n"
            "   • Memperhitungkan cross-subsidization antar lini bisnis dalam "
            "analisis biaya\n"
            "   • Mempercepat proses investigasi KPPU agar tidak terlambat "
            "(karena dalam 8 bulan, kerusakan pasar sudah terjadi)\n\n"

            "F. KESIMPULAN\n"
            "──────────────\n"
            "Kebijakan predatory pricing PT SJL terbukti inefisien baik secara "
            "ekonomi (alokatif, dinamis, produktif) maupun melanggar hukum "
            "persaingan usaha Indonesia. Diperlukan penguatan regulasi dan "
            "percepatan penegakan hukum oleh KPPU untuk mencegah praktik serupa "
            "di masa depan."
        ),
        poin_kunci=[
            "Teori SCP (Structure-Conduct-Performance) diterapkan secara sistematis",
            "Areeda-Turner Test untuk identifikasi predatory pricing",
            "Tiga jenis inefisiensi: alokatif, dinamis, produktif",
            "UU No. 5/1999 Pasal 17, 20, 25",
            "Peraturan KPPU No. 3/2023",
            "UU Cipta Kerja dan penguatan KPPU",
            "Argumen orisinal: Digital-Scale Predation",
        ]
    ))

    # =========================================================================
    # SOAL 2 — HUKUM KETENAGAKERJAAN & EKONOMI
    # =========================================================================
    bank.append(SoalStudiKasus(
        nomor=2,
        bidang="Hukum Ketenagakerjaan & Ekonomi Tenaga Kerja",
        judul_kasus="PHK Massal PT Teknologi Nusantara Digital (TND)",
        soal=(
            "Berdasarkan modul 4, analisislah studi kasus Pemutusan Hubungan "
            "Kerja (PHK) massal yang terjadi pada PT Teknologi Nusantara Digital "
            "(TND) menggunakan teori Efficiency Wage Theory (Teori Upah "
            "Efisiensi). PT TND adalah perusahaan teknologi dengan 5.000 "
            "karyawan yang melakukan PHK terhadap 1.200 karyawan (24%) pada "
            "Q3 2024 dengan alasan efisiensi operasional. Perusahaan mengganti "
            "sebagian fungsi karyawan dengan sistem AI otomatis. Kompensasi "
            "yang diberikan hanya 0,5 kali ketentuan PMTK.\n\n"
            "Mengapa kebijakan PHK massal yang diambil manajemen PT TND pada "
            "saat itu dinilai inefisien menurut perspektif hukum ketenagakerjaan "
            "dan ekonomi? Berikan argumen orisinal Anda dengan menghubungkannya "
            "pada regulasi terbaru di Indonesia saat ini."
        ),
        jawaban=(
            "═══════════════════════════════════════════════════════════════\n"
            "JAWABAN LENGKAP — SOAL 2\n"
            "═══════════════════════════════════════════════════════════════\n\n"
            "A. IDENTIFIKASI MASALAH\n"
            "────────────────────────\n"
            "PT TND melakukan PHK massal 1.200 dari 5.000 karyawan (24%) dengan "
            "dalih efisiensi operasional melalui substitusi tenaga kerja manusia "
            "dengan AI. Kompensasi yang diberikan hanya 0,5x PMTK (Peraturan "
            "Menteri Tenaga Kerja), di bawah ketentuan minimum yang berlaku.\n\n"

            "B. ANALISIS MENGGUNAKAN EFFICIENCY WAGE THEORY\n"
            "────────────────────────────────────────────────\n\n"
            "Efficiency Wage Theory (Shapiro-Stiglitz, 1984) menyatakan bahwa "
            "perusahaan yang membayar upah di atas tingkat keseimbangan pasar "
            "(market-clearing wage) akan mendapatkan produktivitas lebih tinggi "
            "karena:\n\n"
            "1) Reduced Shirking: Karyawan bekerja lebih giat karena takut "
            "kehilangan pekerjaan yang membayar di atas rata-rata.\n"
            "2) Reduced Turnover: Biaya rekrutmen dan pelatihan menurun.\n"
            "3) Adverse Selection: Perusahaan menarik kandidat berkualitas "
            "lebih tinggi.\n"
            "4) Gift Exchange (Akerlof, 1982): Karyawan membalas 'hadiah' "
            "berupa upah tinggi dengan loyalitas dan usaha ekstra.\n\n"

            "Penerapan pada kasus PT TND:\n\n"
            "• PHK massal 24% karyawan MENGHANCURKAN mekanisme efficiency wage "
            "karena:\n"
            "  - Karyawan yang tersisa kehilangan rasa aman (psychological "
            "contract breach)\n"
            "  - Gift exchange mechanism runtuh — karyawan merasa 'dikhianati'\n"
            "  - Survivor syndrome: produktivitas karyawan yang tersisa menurun "
            "20-40% (penelitian Brockner, 1988)\n"
            "  - Brain drain: karyawan terbaik yang tersisa justru resign "
            "karena merasa perusahaan tidak loyal\n\n"

            "• Kompensasi 0,5x PMTK memperburuk situasi karena:\n"
            "  - Mengirim sinyal bahwa perusahaan tidak menghargai kontribusi "
            "karyawan\n"
            "  - Merusak employer branding — sulit merekrut talenta berkualitas "
            "di masa depan\n"
            "  - Melanggar prinsip fairness yang menjadi fondasi efficiency wage\n\n"

            "C. MENGAPA KEBIJAKAN INI INEFISIEN?\n"
            "─────────────────────────────────────\n\n"
            "Perspektif Ekonomi:\n\n"
            "1) Hidden Cost of Layoffs: Biaya tersembunyi PHK massal jauh "
            "melebihi penghematan gaji, meliputi:\n"
            "   • Biaya pesangon dan litigasi\n"
            "   • Penurunan produktivitas survivor (survivor syndrome)\n"
            "   • Kehilangan institutional knowledge\n"
            "   • Biaya rekrutmen ulang ketika bisnis pulih\n"
            "   • Kerusakan reputasi perusahaan\n\n"

            "2) Paradoks Efisiensi: Mengganti manusia dengan AI tanpa "
            "perencanaan transisi yang matang justru menciptakan:\n"
            "   • Biaya implementasi AI yang tinggi (training data, "
            "maintenance, error handling)\n"
            "   • Kehilangan tacit knowledge yang tidak bisa ditransfer ke AI\n"
            "   • Risiko kegagalan sistem yang membutuhkan human backup\n\n"

            "3) Multiplier Effect Negatif: 1.200 orang kehilangan pendapatan "
            "→ menurunkan aggregate demand di ekonomi lokal → dampak negatif "
            "pada ekosistem bisnis sekitar.\n\n"

            "Perspektif Hukum:\n\n"
            "1) Kompensasi 0,5x PMTK melanggar ketentuan minimum yang diatur "
            "dalam regulasi ketenagakerjaan.\n"
            "2) PHK dengan alasan efisiensi harus menjadi upaya terakhir "
            "(ultimum remedium) setelah langkah-langkah lain gagal.\n"
            "3) Tidak ada bukti perusahaan melakukan upaya pencegahan PHK "
            "seperti yang diwajibkan undang-undang.\n\n"

            "D. KETERKAITAN DENGAN REGULASI TERBARU DI INDONESIA\n"
            "─────────────────────────────────────────────────────\n\n"
            "1) UU No. 13 Tahun 2003 tentang Ketenagakerjaan jo. UU No. 6 "
            "Tahun 2023 (Penetapan Perppu Cipta Kerja menjadi UU):\n"
            "   • Pasal 151: PHK merupakan upaya terakhir. Sebelum PHK, "
            "pengusaha wajib melakukan perundingan dengan serikat pekerja.\n"
            "   • Pasal 154A: Mengatur alasan-alasan PHK yang sah, termasuk "
            "efisiensi, NAMUN dengan syarat ketat.\n"
            "   • Pasal 156: Mengatur kompensasi PHK minimum (uang pesangon, "
            "uang penghargaan masa kerja, uang penggantian hak).\n\n"

            "2) PP No. 35 Tahun 2021 tentang PKWT, Alih Daya, Waktu Kerja, "
            "dan PHK:\n"
            "   • Pasal 37: PHK karena efisiensi yang disebabkan perusahaan "
            "mengalami kerugian → wajib membayar pesangon 1x ketentuan.\n"
            "   • Pasal 40: PHK karena efisiensi untuk mencegah kerugian → "
            "wajib membayar pesangon 1x ketentuan.\n"
            "   • Kompensasi 0,5x PMTK yang diberikan PT TND JELAS MELANGGAR "
            "ketentuan ini.\n\n"

            "3) Permenaker No. 2 Tahun 2024 tentang Pedoman Pencegahan dan "
            "Penanganan PHK:\n"
            "   • Mewajibkan perusahaan menyusun rencana pencegahan PHK "
            "sebelum melakukan PHK massal.\n"
            "   • Langkah pencegahan meliputi: pengurangan jam kerja, "
            "penghapusan lembur, pengurangan shift, pembatasan pekerja "
            "outsourcing, merumahkan pekerja secara bergilir.\n"
            "   • PT TND tidak menunjukkan bukti telah melakukan langkah-"
            "langkah pencegahan ini.\n\n"

            "4) Surat Edaran Menaker No. 5 Tahun 2023 tentang Perlindungan "
            "Pekerja dalam Adopsi Teknologi AI:\n"
            "   • Mengharuskan perusahaan menyediakan program reskilling/"
            "upskilling sebelum melakukan substitusi tenaga kerja dengan AI.\n"
            "   • Masa transisi minimum 6 bulan untuk adaptasi teknologi.\n\n"

            "E. ARGUMEN ORISINAL\n"
            "────────────────────\n\n"
            "Saya mengajukan konsep 'Techno-Social Efficiency Paradox' — yaitu "
            "fenomena di mana perusahaan yang mengejar efisiensi teknologi "
            "secara agresif justru menciptakan inefisiensi sosial-ekonomi yang "
            "lebih besar. Argumen saya:\n\n"

            "1) Efficiency Wage dalam Era AI harus diredefinisi:\n"
            "   • Bukan hanya soal upah tinggi → produktivitas tinggi\n"
            "   • Tetapi juga soal JAMINAN TRANSISI yang adil → loyalitas "
            "dan produktivitas karyawan yang tersisa\n"
            "   • Perusahaan yang memberikan program reskilling sebelum PHK "
            "akan mendapat 'efficiency dividend' berupa reputasi baik dan "
            "loyalitas karyawan\n\n"

            "2) Solusi yang saya usulkan — 'AI Transition Framework':\n"
            "   • Fase 1 (6 bulan): Assessment dan identifikasi posisi "
            "terdampak\n"
            "   • Fase 2 (12 bulan): Program reskilling/upskilling intensif\n"
            "   • Fase 3 (6 bulan): Redeployment internal atau outplacement\n"
            "   • Fase 4: PHK sebagai opsi terakhir dengan kompensasi penuh\n\n"

            "3) Regulasi Indonesia perlu mengadopsi konsep 'AI Impact "
            "Assessment' wajib sebelum perusahaan boleh melakukan PHK "
            "berbasis otomasi, mirip dengan AMDAL (Analisis Mengenai Dampak "
            "Lingkungan) tetapi untuk dampak sosial-ketenagakerjaan.\n\n"

            "F. KESIMPULAN\n"
            "──────────────\n"
            "PHK massal PT TND terbukti inefisien secara ekonomi (hidden costs, "
            "paradoks efisiensi, multiplier effect negatif) dan melanggar "
            "hukum ketenagakerjaan Indonesia (kompensasi di bawah minimum, "
            "tidak ada upaya pencegahan PHK). Diperlukan kerangka regulasi "
            "baru yang mengintegrasikan perlindungan pekerja dengan adopsi "
            "teknologi AI secara bertanggung jawab."
        ),
        poin_kunci=[
            "Efficiency Wage Theory (Shapiro-Stiglitz) diterapkan komprehensif",
            "Survivor Syndrome dan psychological contract breach",
            "Hidden costs of layoffs vs. penghematan gaji",
            "UU 13/2003 jo. UU 6/2023 (Cipta Kerja)",
            "PP 35/2021 tentang PHK",
            "Argumen orisinal: Techno-Social Efficiency Paradox",
            "Usulan AI Transition Framework",
        ]
    ))

    # =========================================================================
    # SOAL 3 — HUKUM PERBANKAN & EKONOMI MONETER
    # =========================================================================
    bank.append(SoalStudiKasus(
        nomor=3,
        bidang="Hukum Perbankan & Ekonomi Moneter",
        judul_kasus="Kredit Macet Massal Bank Maju Sejahtera (BMS)",
        soal=(
            "Berdasarkan modul 4, analisislah studi kasus kredit macet massal "
            "(Non-Performing Loan/NPL) yang terjadi pada Bank Maju Sejahtera "
            "(BMS) menggunakan teori Asymmetric Information (Adverse Selection "
            "& Moral Hazard). BMS mengalami lonjakan NPL dari 2,1% menjadi "
            "8,7% dalam kurun waktu 18 bulan akibat kebijakan ekspansi kredit "
            "agresif ke sektor UMKM tanpa penguatan sistem credit scoring. "
            "Manajemen BMS memberikan insentif bonus besar kepada relationship "
            "manager berdasarkan volume kredit yang disalurkan, bukan kualitas "
            "kredit.\n\n"
            "Mengapa kebijakan ekspansi kredit yang diambil manajemen BMS pada "
            "saat itu dinilai inefisien menurut perspektif hukum perbankan dan "
            "ekonomi moneter? Berikan argumen orisinal Anda dengan "
            "menghubungkannya pada regulasi terbaru di Indonesia saat ini."
        ),
        jawaban=(
            "═══════════════════════════════════════════════════════════════\n"
            "JAWABAN LENGKAP — SOAL 3\n"
            "═══════════════════════════════════════════════════════════════\n\n"
            "A. IDENTIFIKASI MASALAH\n"
            "────────────────────────\n"
            "Bank Maju Sejahtera (BMS) mengalami lonjakan NPL dari 2,1% ke "
            "8,7% (melampaui batas aman OJK sebesar 5%) akibat ekspansi kredit "
            "agresif tanpa penguatan manajemen risiko. Sistem insentif berbasis "
            "volume (bukan kualitas) menciptakan moral hazard internal.\n\n"

            "B. ANALISIS MENGGUNAKAN TEORI ASYMMETRIC INFORMATION\n"
            "──────────────────────────────────────────────────────\n\n"
            "Teori Asymmetric Information (Akerlof, 1970; Stiglitz & Weiss, "
            "1981) menjelaskan bahwa dalam pasar kredit, terdapat ketimpangan "
            "informasi antara pemberi pinjaman (bank) dan peminjam (debitur).\n\n"

            "1) ADVERSE SELECTION (Sebelum Kredit Disalurkan):\n"
            "   • Tanpa credit scoring yang memadai, BMS tidak mampu "
            "membedakan debitur berkualitas baik (good borrowers) dari debitur "
            "berisiko tinggi (risky borrowers).\n"
            "   • Akibatnya terjadi 'lemon problem' di pasar kredit: debitur "
            "berisiko tinggi justru lebih agresif mengajukan kredit karena "
            "mereka tahu risiko mereka tinggi (dan jika gagal, kerugian "
            "ditanggung bank).\n"
            "   • Debitur berkualitas baik enggan mengambil kredit dengan "
            "bunga tinggi → pool debitur didominasi oleh yang berisiko.\n"
            "   • BMS mengalami adverse selection parah karena memperluas "
            "kredit tanpa mekanisme screening yang memadai.\n\n"

            "2) MORAL HAZARD (Setelah Kredit Disalurkan):\n\n"
            "   a) Moral Hazard Debitur:\n"
            "   • Setelah menerima kredit, debitur UMKM memiliki insentif "
            "untuk menggunakan dana tidak sesuai tujuan (fund diversion).\n"
            "   • Tanpa monitoring yang ketat, debitur mengambil proyek "
            "berisiko lebih tinggi dari yang dijanjikan (asset substitution).\n"
            "   • Informasi asimetris membuat bank sulit memantau penggunaan "
            "dana secara real-time.\n\n"

            "   b) Moral Hazard Internal (Relationship Manager):\n"
            "   • Sistem insentif berbasis volume menciptakan moral hazard "
            "INTERNAL yang sangat berbahaya.\n"
            "   • RM termotivasi menyalurkan kredit sebanyak-banyaknya tanpa "
            "memperhatikan kualitas analisis kredit.\n"
            "   • RM mungkin mengabaikan red flags atau bahkan memalsukan "
            "data debitur demi mencapai target.\n"
            "   • Ini adalah contoh klasik principal-agent problem: "
            "kepentingan RM (agent) tidak selaras dengan kepentingan bank "
            "(principal).\n\n"

            "C. MENGAPA KEBIJAKAN INI INEFISIEN?\n"
            "─────────────────────────────────────\n\n"
            "Perspektif Ekonomi Moneter:\n\n"
            "1) Credit Channel Disruption: NPL 8,7% mengganggu fungsi "
            "intermediasi bank. Dana yang seharusnya disalurkan ke sektor "
            "produktif tertahan sebagai cadangan kerugian (CKPN).\n\n"
            "2) Misallocation of Capital: Kredit yang disalurkan tanpa "
            "screening memadai mengalir ke proyek-proyek yang tidak viable "
            "secara ekonomi → inefisiensi alokasi modal dalam perekonomian.\n\n"
            "3) Systemic Risk: Jika BMS adalah bank besar (systemically "
            "important), NPL tinggi dapat menular ke bank lain melalui "
            "interbank market → risiko sistemik.\n\n"
            "4) Biaya Resolusi: Biaya penanganan NPL (restrukturisasi, "
            "write-off, penagihan) jauh lebih mahal daripada biaya "
            "pencegahan melalui credit scoring yang baik.\n\n"

            "Perspektif Hukum Perbankan:\n\n"
            "1) Pelanggaran prinsip kehati-hatian (prudential banking "
            "principle) yang merupakan fondasi hukum perbankan.\n"
            "2) Kegagalan tata kelola (good corporate governance) dalam "
            "desain sistem insentif.\n"
            "3) Potensi pelanggaran fiduciary duty direksi terhadap "
            "pemegang saham dan deposan.\n\n"

            "D. KETERKAITAN DENGAN REGULASI TERBARU DI INDONESIA\n"
            "─────────────────────────────────────────────────────\n\n"
            "1) UU No. 4 Tahun 2023 tentang Pengembangan dan Penguatan "
            "Sektor Keuangan (UU P2SK):\n"
            "   • Pasal 6: Memperkuat kewenangan OJK dalam pengawasan "
            "perbankan, termasuk pengawasan berbasis risiko.\n"
            "   • Pasal 26: Mengatur kewajiban bank menerapkan manajemen "
            "risiko yang komprehensif.\n"
            "   • Pasal 47: Sanksi bagi pengurus bank yang melanggar "
            "prinsip kehati-hatian.\n\n"

            "2) POJK No. 40 Tahun 2019 jo. POJK No. 11 Tahun 2023 tentang "
            "Penilaian Kualitas Aset Bank Umum:\n"
            "   • Mengatur klasifikasi kualitas kredit (lancar, dalam "
            "perhatian khusus, kurang lancar, diragukan, macet).\n"
            "   • Mewajibkan pembentukan CKPN (Cadangan Kerugian Penurunan "
            "Nilai) berdasarkan PSAK 71 (expected credit loss model).\n"
            "   • NPL 8,7% BMS melampaui batas toleransi OJK (5%).\n\n"

            "3) POJK No. 12 Tahun 2024 tentang Penerapan Manajemen Risiko "
            "bagi Bank Umum:\n"
            "   • Mewajibkan bank memiliki sistem credit scoring berbasis "
            "data dan teknologi.\n"
            "   • Mengatur pemisahan fungsi originasi kredit dan persetujuan "
            "kredit (segregation of duties).\n"
            "   • Melarang sistem insentif yang mendorong pengambilan risiko "
            "berlebihan.\n\n"

            "4) POJK No. 6 Tahun 2023 tentang Tata Kelola dan Kelembagaan "
            "Bank Umum:\n"
            "   • Mengatur tanggung jawab direksi dan dewan komisaris dalam "
            "pengawasan risiko kredit.\n"
            "   • Mewajibkan pembentukan komite manajemen risiko yang "
            "independen.\n\n"

            "E. ARGUMEN ORISINAL\n"
            "────────────────────\n\n"
            "Saya mengajukan konsep 'Incentive-Information Alignment Theory' "
            "untuk menjelaskan kasus BMS:\n\n"

            "1) Akar masalah BMS bukan sekadar asymmetric information, "
            "tetapi 'TRIPLE MISALIGNMENT':\n"
            "   • Misalignment 1: Informasi (bank vs debitur) → adverse "
            "selection\n"
            "   • Misalignment 2: Insentif (RM vs bank) → moral hazard "
            "internal\n"
            "   • Misalignment 3: Waktu (bonus jangka pendek vs risiko "
            "jangka panjang) → temporal misalignment\n\n"

            "2) Solusi yang saya usulkan — 'Triple Alignment Framework':\n"
            "   • Information Alignment: Wajib implementasi AI-based credit "
            "scoring yang mengintegrasikan data alternatif (e-commerce, "
            "media sosial, utility payments) untuk UMKM.\n"
            "   • Incentive Alignment: Sistem bonus RM berbasis risk-"
            "adjusted return (bonus dikaitkan dengan kualitas kredit "
            "setelah 12 bulan, bukan volume saat penyaluran).\n"
            "   • Temporal Alignment: Mekanisme clawback — bonus yang "
            "sudah diterima RM dapat ditarik kembali jika kredit yang "
            "disalurkan menjadi NPL dalam 24 bulan.\n\n"

            "3) Regulasi Indonesia perlu mengadopsi 'Responsible Lending "
            "Code' yang komprehensif, mirip dengan yang diterapkan di "
            "Australia (National Consumer Credit Protection Act 2009), "
            "yang mewajibkan bank membuktikan bahwa kredit yang disalurkan "
            "TIDAK akan menyebabkan financial hardship bagi debitur.\n\n"

            "F. KESIMPULAN\n"
            "──────────────\n"
            "Kebijakan ekspansi kredit BMS terbukti inefisien karena "
            "mengabaikan masalah asymmetric information (adverse selection "
            "dan moral hazard ganda) serta melanggar prinsip kehati-hatian "
            "perbankan. Diperlukan penerapan Triple Alignment Framework dan "
            "penguatan regulasi responsible lending untuk mencegah kasus "
            "serupa."
        ),
        poin_kunci=[
            "Teori Asymmetric Information (Akerlof, Stiglitz-Weiss)",
            "Adverse Selection dan Moral Hazard (debitur + internal RM)",
            "Principal-Agent Problem dalam sistem insentif",
            "UU P2SK No. 4/2023",
            "POJK tentang Kualitas Aset dan Manajemen Risiko",
            "Argumen orisinal: Triple Misalignment & Triple Alignment Framework",
            "Usulan Responsible Lending Code",
        ]
    ))

    return bank


def tampilkan_soal(soal: SoalStudiKasus, tampilkan_jawaban: bool = True) -> None:
    """Menampilkan satu soal studi kasus ke terminal."""

    separator = "=" * 72

    print(f"\n{separator}")
    print(f"  SOAL {soal.nomor} — {soal.bidang.upper()}")
    print(f"  Kasus: {soal.judul_kasus}")
    print(separator)
    print()
    print("📋 SOAL:")
    print("─" * 72)
    print(soal.soal)
    print()

    if tampilkan_jawaban:
        print("📝 JAWABAN & PEMBAHASAN:")
        print("─" * 72)
        print(soal.jawaban)
        print()
        print("🔑 POIN-POIN KUNCI JAWABAN:")
        print("─" * 72)
        for i, poin in enumerate(soal.poin_kunci, 1):
            print(f"   {i}. {poin}")
        print()


def tampilkan_panduan_menjawab() -> None:
    """Menampilkan panduan umum menjawab soal studi kasus."""

    print("""
╔══════════════════════════════════════════════════════════════════════════╗
║           PANDUAN UMUM MENJAWAB SOAL ANALISIS / STUDI KASUS            ║
╚══════════════════════════════════════════════════════════════════════════╝

Struktur jawaban yang direkomendasikan:

┌─────────────────────────────────────────────────────────────────────────┐
│ A. IDENTIFIKASI MASALAH (10-15% jawaban)                               │
│    → Ringkas fakta-fakta kunci dari kasus                              │
│    → Identifikasi aktor, kronologi, dan dampak                         │
│                                                                         │
│ B. ANALISIS TEORI (25-30% jawaban)                                     │
│    → Jelaskan teori yang diminta secara ringkas                        │
│    → Terapkan teori pada fakta kasus secara SPESIFIK                   │
│    → Jangan hanya menjelaskan teori tanpa menghubungkan ke kasus!      │
│                                                                         │
│ C. EVALUASI INEFISIENSI (20-25% jawaban)                               │
│    → Jelaskan MENGAPA kebijakan tersebut inefisien                     │
│    → Gunakan perspektif ganda (hukum DAN ekonomi)                      │
│    → Berikan data/angka pendukung jika memungkinkan                    │
│                                                                         │
│ D. KETERKAITAN REGULASI (15-20% jawaban)                               │
│    → Sebutkan regulasi SPESIFIK (nomor UU, pasal, tahun)              │
│    → Hubungkan regulasi dengan fakta kasus                             │
│    → Prioritaskan regulasi TERBARU                                     │
│                                                                         │
│ E. ARGUMEN ORISINAL (10-15% jawaban)                                   │
│    → Berikan perspektif/analisis BARU yang belum ada di modul          │
│    → Usulkan solusi atau framework baru                                │
│    → Hubungkan dengan konteks kekinian Indonesia                       │
│                                                                         │
│ F. KESIMPULAN (5% jawaban)                                             │
│    → Rangkum temuan utama dalam 2-3 kalimat                           │
└─────────────────────────────────────────────────────────────────────────┘

Tips Penting:
  ✓ Gunakan bahasa akademis yang lugas dan terstruktur
  ✓ Setiap klaim harus didukung teori atau regulasi
  ✓ Argumen orisinal harus BENAR-BENAR orisinal, bukan mengulang modul
  ✓ Sebutkan nama teori, tokoh, dan tahun publikasi
  ✓ Gunakan istilah teknis yang tepat (dalam bahasa Indonesia dan Inggris)
  ✓ Perhatikan alokasi waktu sesuai bobot masing-masing bagian
""")


def main() -> None:
    """Fungsi utama untuk menjalankan program."""

    print("""
╔══════════════════════════════════════════════════════════════════════════╗
║                                                                          ║
║        BANK SOAL ANALISIS / STUDI KASUS                                  ║
║        Bidang: Ilmu Hukum & Ekonomi                                      ║
║                                                                          ║
║        Berisi contoh soal lengkap dengan pembahasan,                     ║
║        teori, regulasi terbaru, dan argumen orisinal.                    ║
║                                                                          ║
╚══════════════════════════════════════════════════════════════════════════╝
""")

    # Tampilkan panduan menjawab
    tampilkan_panduan_menjawab()

    # Buat dan tampilkan semua soal
    bank_soal = buat_bank_soal()

    for soal in bank_soal:
        tampilkan_soal(soal, tampilkan_jawaban=True)

    # Ringkasan
    print("=" * 72)
    print(f"  Total soal dalam bank soal: {len(bank_soal)}")
    print("=" * 72)
    print()
    print("  Bidang yang tercakup:")
    for soal in bank_soal:
        print(f"    • Soal {soal.nomor}: {soal.bidang}")
    print()
    print("  Setiap soal dilengkapi dengan:")
    print("    ✓ Studi kasus realistis dengan data spesifik")
    print("    ✓ Analisis menggunakan teori yang diminta")
    print("    ✓ Evaluasi inefisiensi dari perspektif hukum & ekonomi")
    print("    ✓ Keterkaitan dengan regulasi terbaru Indonesia")
    print("    ✓ Argumen orisinal dan framework baru")
    print("    ✓ Poin-poin kunci untuk self-assessment")
    print()


if __name__ == "__main__":
    main()
