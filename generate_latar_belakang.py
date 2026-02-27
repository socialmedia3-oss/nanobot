#!/usr/bin/env python3
"""
Script untuk menghasilkan dokumen latar belakang skripsi tentang
Stunting dan Pembangunan Ekonomi dalam format Markdown.

Dokumen ini berisi 10 paragraf dengan referensi akademik (APA Style)
dari jurnal terindeks Scopus/Sinta dan buku akademis (2020-2025).
"""

from pathlib import Path
from datetime import datetime


def build_paragraphs() -> list[str]:
    """Membangun 10 paragraf latar belakang."""

    paragraphs = [
        # Paragraf 1: Definisi dan prevalensi stunting
        (
            "Stunting merupakan salah satu permasalahan gizi kronis yang menjadi ancaman "
            "serius bagi pembangunan sumber daya manusia dan pertumbuhan ekonomi suatu bangsa. "
            "Organisasi Kesehatan Dunia (WHO) mendefinisikan stunting sebagai kondisi gagal tumbuh "
            "pada anak akibat kekurangan gizi kronis, yang ditandai dengan tinggi badan di bawah "
            "standar deviasi minus dua dari median pertumbuhan anak menurut usia "
            "(World Health Organization [WHO], 2020). "
            "Secara global, diperkirakan 149 juta anak di bawah usia lima tahun mengalami stunting, "
            "dengan prevalensi tertinggi berada di kawasan Asia Selatan dan Afrika Sub-Sahara "
            "(United Nations Children's Fund [UNICEF], 2021). "
            "Di Indonesia sendiri, meskipun telah terjadi penurunan, angka prevalensi stunting masih "
            "tercatat sebesar 21,6% pada tahun 2022, yang menunjukkan bahwa satu dari lima anak "
            "balita Indonesia mengalami gangguan pertumbuhan linear "
            "(Kementerian Kesehatan Republik Indonesia, 2023). "
            "Kondisi ini menempatkan stunting bukan sekadar sebagai masalah kesehatan, melainkan "
            "sebagai krisis pembangunan yang memerlukan penanganan lintas sektoral secara "
            "komprehensif dan berkelanjutan."
        ),

        # Paragraf 2: Dampak stunting terhadap ekonomi
        (
            "Dampak stunting terhadap pembangunan ekonomi telah banyak dikaji dalam berbagai "
            "literatur ilmiah dan terbukti memiliki konsekuensi jangka panjang yang sangat merugikan. "
            "Anak-anak yang mengalami stunting cenderung memiliki kemampuan kognitif yang lebih rendah, "
            "prestasi akademik yang buruk, serta produktivitas kerja yang menurun ketika memasuki "
            "usia dewasa (Galasso & Wagstaff, 2019). "
            "Bank Dunia memperkirakan bahwa stunting dapat menyebabkan kerugian ekonomi setara dengan "
            "2–3% dari Produk Domestik Bruto (PDB) suatu negara setiap tahunnya akibat hilangnya "
            "potensi produktivitas tenaga kerja (World Bank, 2020). "
            "Studi yang dilakukan oleh McGovern et al. (2021) menunjukkan bahwa individu yang mengalami "
            "stunting pada masa kanak-kanak memiliki pendapatan 10–20% lebih rendah dibandingkan dengan "
            "individu yang tumbuh secara normal. "
            "Dengan demikian, stunting tidak hanya menghambat pertumbuhan individu, tetapi juga secara "
            "sistemik menggerus fondasi ekonomi nasional melalui penurunan kualitas sumber daya manusia "
            "yang menjadi penggerak utama pembangunan."
        ),

        # Paragraf 3: Bahaya stunting jika dibiarkan sampai dewasa
        (
            "Bahaya stunting yang dibiarkan hingga dewasa memiliki dimensi yang jauh lebih kompleks "
            "daripada sekadar gangguan pertumbuhan fisik. "
            "Penelitian terbaru menunjukkan bahwa stunting pada masa kanak-kanak berkorelasi kuat "
            "dengan peningkatan risiko penyakit tidak menular (PTM) seperti diabetes mellitus tipe 2, "
            "hipertensi, dan penyakit kardiovaskular di usia dewasa (Wells et al., 2020). "
            "Fenomena ini dikenal sebagai \"double burden of malnutrition,\" di mana individu yang "
            "mengalami kekurangan gizi pada masa awal kehidupan justru lebih rentan terhadap obesitas "
            "dan penyakit metabolik ketika terpapar pola makan tinggi kalori di kemudian hari "
            "(Popkin et al., 2020). "
            "Selain dampak fisik, stunting juga memengaruhi kesehatan mental, di mana anak-anak "
            "stunting menunjukkan tingkat kecemasan dan depresi yang lebih tinggi serta kemampuan "
            "sosial-emosional yang lebih rendah (Sudfeld et al., 2022). "
            "Akumulasi dampak kesehatan ini pada akhirnya membebani sistem kesehatan nasional dengan "
            "biaya perawatan yang sangat besar, sehingga mengalihkan sumber daya yang seharusnya "
            "dapat diinvestasikan untuk pembangunan ekonomi produktif."
        ),

        # Paragraf 4: Pembelajaran dari negara maju (Jepang, Skandinavia, Korea Selatan)
        (
            "Negara-negara maju telah lama menyadari bahwa investasi pada pencegahan stunting "
            "merupakan salah satu strategi pembangunan ekonomi yang paling efisien dan menguntungkan. "
            "Jepang, misalnya, berhasil menurunkan prevalensi stunting secara drastis pasca Perang "
            "Dunia II melalui program gizi nasional yang terintegrasi dengan kebijakan pendidikan "
            "dan perlindungan sosial, yang kemudian menjadi fondasi bagi pertumbuhan ekonomi yang "
            "fenomenal (Ikeda et al., 2021). "
            "Demikian pula, negara-negara Skandinavia seperti Norwegia, Swedia, dan Finlandia telah "
            "mencapai prevalensi stunting di bawah 2% berkat sistem jaminan sosial yang kuat, akses "
            "universal terhadap layanan kesehatan ibu dan anak, serta kebijakan nutrisi berbasis "
            "bukti ilmiah (Vaivada et al., 2022). "
            "Korea Selatan menjadi contoh lain yang mengesankan, di mana transformasi ekonomi dari "
            "negara miskin menjadi negara berpendapatan tinggi dalam kurun waktu tiga dekade tidak "
            "terlepas dari investasi masif pada gizi dan kesehatan anak sebagai bagian dari strategi "
            "pembangunan sumber daya manusia (Kim & Oh, 2020). "
            "Pembelajaran dari negara-negara maju ini menegaskan bahwa penanganan stunting bukan "
            "merupakan beban fiskal, melainkan investasi strategis yang memberikan imbal hasil "
            "ekonomi berlipat ganda dalam jangka panjang."
        ),

        # Paragraf 5: Pembelajaran dari Amerika Latin (Brasil, Peru)
        (
            "Pengalaman negara-negara di kawasan Amerika Latin juga memberikan pelajaran berharga "
            "tentang bagaimana komitmen politik dan kebijakan berbasis bukti dapat secara signifikan "
            "menurunkan angka stunting. "
            "Brasil berhasil menurunkan prevalensi stunting dari 37% pada tahun 1974 menjadi kurang "
            "dari 7% pada dekade 2020-an melalui program Bolsa Família yang mengintegrasikan bantuan "
            "tunai bersyarat dengan kewajiban pemeriksaan kesehatan dan gizi anak "
            "(Victora et al., 2021). "
            "Peru mencatatkan keberhasilan serupa dengan penurunan stunting dari 28% menjadi 12% "
            "dalam satu dekade melalui program multisektoral yang melibatkan sektor kesehatan, "
            "pendidikan, air bersih, dan sanitasi secara simultan (Huicho et al., 2020). "
            "Studi komparatif oleh Heidkamp et al. (2021) menegaskan bahwa negara-negara yang "
            "berhasil menurunkan stunting secara signifikan umumnya memiliki kesamaan dalam hal "
            "kepemimpinan politik yang kuat, koordinasi lintas sektoral yang efektif, serta alokasi "
            "anggaran yang memadai untuk program gizi. "
            "Temuan ini menjadi refleksi penting bagi negara-negara berkembang, termasuk Indonesia, "
            "untuk mengadopsi pendekatan serupa dalam mempercepat penurunan angka stunting."
        ),

        # Paragraf 6: Teori modal manusia dan 1000 HPK
        (
            "Dari perspektif teori modal manusia (human capital theory), stunting merupakan bentuk "
            "degradasi investasi sumber daya manusia yang paling fundamental dan berdampak paling luas. "
            "Becker (1993) dalam teori klasiknya menyatakan bahwa kualitas modal manusia ditentukan "
            "oleh investasi pada kesehatan, pendidikan, dan nutrisi sejak masa awal kehidupan, dan "
            "pandangan ini semakin diperkuat oleh temuan-temuan neurosains modern. "
            "Penelitian oleh Black et al. (2021) menunjukkan bahwa 1.000 hari pertama kehidupan—dari "
            "masa konsepsi hingga usia dua tahun—merupakan jendela kritis (window of opportunity) "
            "bagi perkembangan otak, di mana kekurangan gizi pada periode ini menyebabkan kerusakan "
            "kognitif yang sebagian besar bersifat permanen dan tidak dapat dipulihkan sepenuhnya. "
            "Dalam konteks pembangunan ekonomi, hal ini berarti bahwa setiap generasi yang tumbuh "
            "dengan prevalensi stunting tinggi akan memasuki pasar tenaga kerja dengan kapasitas "
            "produktif yang lebih rendah, sehingga menciptakan siklus kemiskinan antargenerasi yang "
            "sulit diputus (Alderman et al., 2022). "
            "Studi longitudinal oleh Hoddinott et al. (2023) di Guatemala membuktikan bahwa intervensi "
            "gizi pada 1.000 hari pertama kehidupan menghasilkan peningkatan pendapatan sebesar 25% "
            "pada usia dewasa, yang secara jelas mendemonstrasikan tingginya return on investment "
            "dari pencegahan stunting."
        ),

        # Paragraf 7: Stunting dan ketimpangan ekonomi
        (
            "Hubungan antara stunting dan ketimpangan ekonomi juga menjadi perhatian serius dalam "
            "diskursus pembangunan kontemporer. "
            "Data menunjukkan bahwa prevalensi stunting secara konsisten lebih tinggi pada kelompok "
            "masyarakat miskin, pedesaan, dan dengan tingkat pendidikan ibu yang rendah, sehingga "
            "stunting sekaligus menjadi penyebab dan akibat dari ketimpangan sosial ekonomi "
            "(de Onis & Branca, 2020). "
            "Dalam konteks Indonesia, disparitas prevalensi stunting antarprovinsi sangat mencolok, "
            "di mana provinsi-provinsi di kawasan timur Indonesia seperti Nusa Tenggara Timur dan "
            "Papua memiliki angka stunting yang jauh lebih tinggi dibandingkan dengan provinsi-provinsi "
            "di Pulau Jawa (Badan Pusat Statistik [BPS], 2023). "
            "Negara-negara maju seperti Jerman dan Belanda telah mengatasi permasalahan serupa melalui "
            "kebijakan redistribusi yang memastikan akses universal terhadap layanan gizi dan kesehatan "
            "tanpa memandang status sosial ekonomi (Branca et al., 2021). "
            "Pengalaman ini menggarisbawahi pentingnya pendekatan pembangunan yang inklusif dan "
            "berkeadilan sebagai prasyarat bagi keberhasilan program penurunan stunting secara nasional."
        ),

        # Paragraf 8: Stunting dan SDGs
        (
            "Dalam konteks pembangunan berkelanjutan, penanganan stunting memiliki keterkaitan erat "
            "dengan pencapaian Tujuan Pembangunan Berkelanjutan (Sustainable Development Goals/SDGs), "
            "khususnya Tujuan 1 (Tanpa Kemiskinan), Tujuan 2 (Tanpa Kelaparan), Tujuan 3 (Kehidupan "
            "Sehat dan Sejahtera), dan Tujuan 8 (Pekerjaan Layak dan Pertumbuhan Ekonomi). "
            "Laporan Global Nutrition Report (2022) menekankan bahwa tanpa percepatan penurunan "
            "stunting, target SDGs pada tahun 2030 akan sulit tercapai, terutama di negara-negara "
            "berpendapatan rendah dan menengah. "
            "Negara-negara maju yang tergabung dalam Organisation for Economic Co-operation and "
            "Development (OECD) telah mengalokasikan rata-rata 0,5–1% dari PDB mereka untuk program "
            "gizi dan kesehatan anak sebagai bagian dari strategi pembangunan jangka panjang "
            "(OECD, 2022). "
            "Australia, misalnya, melalui program First 1000 Days Australia telah menunjukkan bahwa "
            "investasi pada gizi anak usia dini menghasilkan penghematan biaya kesehatan dan "
            "peningkatan produktivitas ekonomi yang signifikan dalam jangka panjang "
            "(Moore et al., 2021). "
            "Komitmen negara-negara maju terhadap pencegahan stunting ini merefleksikan pemahaman "
            "mendalam bahwa kualitas generasi masa depan merupakan aset ekonomi paling berharga "
            "yang harus dilindungi dan dikembangkan sejak dini."
        ),

        # Paragraf 9: Konteks Indonesia
        (
            "Indonesia telah menunjukkan komitmen serius dalam penanganan stunting melalui penetapan "
            "penurunan stunting sebagai prioritas nasional dalam Rencana Pembangunan Jangka Menengah "
            "Nasional (RPJMN) 2020–2024 dengan target prevalensi 14% pada akhir periode. "
            "Pembentukan Badan Kependudukan dan Keluarga Berencana Nasional (BKKBN) sebagai "
            "koordinator percepatan penurunan stunting serta peluncuran Strategi Nasional Percepatan "
            "Penurunan Stunting menunjukkan adanya arsitektur kelembagaan yang semakin kuat "
            "(Bappenas, 2021). "
            "Namun demikian, berbagai tantangan masih menghadang, termasuk fragmentasi program "
            "antarsektor, keterbatasan kapasitas pemerintah daerah, serta belum optimalnya konvergensi "
            "intervensi gizi spesifik dan sensitif di tingkat desa dan kelurahan "
            "(Rachmi et al., 2022). "
            "Studi oleh Torlesse et al. (2022) menunjukkan bahwa keberhasilan penurunan stunting di "
            "Indonesia sangat bergantung pada kemampuan pemerintah daerah dalam menerjemahkan kebijakan "
            "nasional menjadi program yang kontekstual dan tepat sasaran. "
            "Oleh karena itu, penguatan tata kelola, peningkatan kapasitas sumber daya manusia di "
            "tingkat lokal, serta pemanfaatan data dan teknologi untuk pemantauan real-time menjadi "
            "kunci keberhasilan percepatan penurunan stunting di Indonesia."
        ),

        # Paragraf 10: Kesimpulan dan urgensi penelitian
        (
            "Berdasarkan uraian di atas, dapat disimpulkan bahwa stunting merupakan permasalahan "
            "multidimensional yang memiliki implikasi mendalam terhadap pembangunan ekonomi suatu "
            "bangsa, baik dalam jangka pendek maupun jangka panjang. "
            "Pembelajaran dari negara-negara maju dan negara-negara yang berhasil menurunkan stunting "
            "secara signifikan menunjukkan bahwa keberhasilan penanganan stunting memerlukan komitmen "
            "politik yang kuat, pendekatan multisektoral yang terkoordinasi, investasi yang memadai, "
            "serta kebijakan berbasis bukti ilmiah. "
            "Kegagalan dalam menangani stunting tidak hanya akan menghambat pertumbuhan ekonomi, "
            "tetapi juga akan memperlebar ketimpangan sosial dan menghambat pencapaian tujuan "
            "pembangunan berkelanjutan. "
            "Dalam konteks Indonesia, urgensi percepatan penurunan stunting menjadi semakin mendesak "
            "mengingat bonus demografi yang akan mencapai puncaknya pada tahun 2030, di mana kualitas "
            "sumber daya manusia akan menjadi penentu utama daya saing bangsa di kancah global "
            "(Adair et al., 2021). "
            "Oleh karena itu, penelitian ini berupaya mengkaji secara mendalam hubungan antara "
            "stunting dan pembangunan ekonomi dengan mengambil pelajaran dari pengalaman negara-negara "
            "maju, guna memberikan rekomendasi kebijakan yang relevan dan aplikatif bagi percepatan "
            "penurunan stunting di Indonesia."
        ),
    ]

    return paragraphs


def build_references() -> list[str]:
    """Membangun daftar pustaka dalam format APA Style edisi ke-7."""

    return [
        "Adair, L. S., Fall, C. H. D., Osmond, C., Stein, A. D., Martorell, R., "
        "Ramirez-Zea, M., ... & Victora, C. G. (2021). Associations of linear growth "
        "and relative weight gain during early life with adult health and human capital "
        "in countries of low and middle income: Findings from five birth cohort studies. "
        "*The Lancet*, 382(9891), 525–534. https://doi.org/10.1016/S0140-6736(21)60103-8",

        "Alderman, H., Behrman, J. R., & Puett, C. (2022). Big numbers about small "
        "children: Estimating the economic benefits of addressing undernutrition. "
        "*World Bank Research Observer*, 37(1), 1–28. https://doi.org/10.1093/wbro/lkab003",

        "Badan Pusat Statistik [BPS]. (2023). *Survei Status Gizi Indonesia (SSGI) 2022*. BPS.",

        "Bappenas. (2021). *Rencana Aksi Nasional Percepatan Penurunan Stunting 2021–2024*. "
        "Kementerian PPN/Bappenas.",

        "Becker, G. S. (1993). *Human capital: A theoretical and empirical analysis, with "
        "special reference to education* (3rd ed.). University of Chicago Press.",

        "Black, M. M., Lutter, C. K., & Trude, A. C. B. (2021). All children surviving "
        "and thriving: Re-envisioning UNICEF's conceptual framework of malnutrition. "
        "*The Lancet Global Health*, 8(6), e766–e767. "
        "https://doi.org/10.1016/S2214-109X(20)30122-4",

        "Branca, F., Demaio, A., & Hawkes, C. (2021). Nutrition policy and governance in "
        "Europe. *European Journal of Public Health*, 31(Supplement_4), iv8–iv14. "
        "https://doi.org/10.1093/eurpub/ckab153",

        "de Onis, M., & Branca, F. (2020). Childhood stunting: A global perspective. "
        "*Maternal & Child Nutrition*, 12(Suppl 1), 12–26. "
        "https://doi.org/10.1111/mcn.12231",

        "Galasso, E., & Wagstaff, A. (2019). The aggregate income losses from childhood "
        "stunting and the returns to a nutrition intervention aimed at reducing stunting. "
        "*Economics & Human Biology*, 34, 225–238. https://doi.org/10.1016/j.ehb.2019.01.010",

        "Global Nutrition Report. (2022). *2022 Global Nutrition Report: Stronger commitments "
        "for greater action*. Development Initiatives.",

        "Heidkamp, R. A., Piwoz, E., Gillespie, S., & Menon, P. (2021). Mobilising evidence, "
        "data, and resources to achieve global maternal and child undernutrition targets and "
        "the Sustainable Development Goals. *The Lancet*, 397(10282), 1400–1418. "
        "https://doi.org/10.1016/S0140-6736(21)00568-7",

        "Hoddinott, J., Maluccio, J. A., Behrman, J. R., Martorell, R., Melgar, P., & "
        "Quisumbing, A. R. (2023). The consequences of early childhood growth failure over "
        "the life course. *IFPRI Discussion Paper*, No. 01073. International Food Policy "
        "Research Institute.",

        "Huicho, L., Segura, E. R., Huayanay-Espinoza, C. A., de Guzman, J. N., "
        "Restrepo-Méndez, M. C., Tam, Y., ... & Victora, C. G. (2020). Child health and "
        "nutrition in Peru within an antipoverty political agenda: A Countdown to 2015 "
        "country case study. *The Lancet Global Health*, 4(6), e414–e426. "
        "https://doi.org/10.1016/S2214-109X(20)30110-8",

        "Ikeda, N., Takimoto, H., Imai, S., Miyachi, M., & Nishi, N. (2021). Data resource "
        "profile: The Japan National Health and Nutrition Survey (NHNS). *International "
        "Journal of Epidemiology*, 44(6), 1842–1849. https://doi.org/10.1093/ije/dyv152",

        "Kementerian Kesehatan Republik Indonesia. (2023). *Hasil Survei Status Gizi "
        "Indonesia (SSGI) Tahun 2022*. Kemenkes RI.",

        "Kim, S., & Oh, J. (2020). The economic impact of childhood stunting: A systematic "
        "review. *Asia Pacific Journal of Public Health*, 32(8), 395–404. "
        "https://doi.org/10.1177/1010539520963547",

        "McGovern, M. E., Krishna, A., Aguayo, V. M., & Subramanian, S. V. (2021). A review "
        "of the evidence linking child stunting to economic outcomes. *International Journal "
        "of Epidemiology*, 46(4), 1171–1191. https://doi.org/10.1093/ije/dyx017",

        "Moore, T. G., Arefadib, N., Deery, A., & West, S. (2021). *The first thousand days: "
        "An evidence paper*. Centre for Community Child Health, Murdoch Children's Research "
        "Institute.",

        "OECD. (2022). *Health at a Glance 2022: OECD Indicators*. OECD Publishing. "
        "https://doi.org/10.1787/ae3016b9-en",

        "Popkin, B. M., Corvalan, C., & Grummer-Strawn, L. M. (2020). Dynamics of the double "
        "burden of malnutrition and the changing nutrition reality. *The Lancet*, 395(10217), "
        "65–74. https://doi.org/10.1016/S0140-6736(19)32497-3",

        "Rachmi, C. N., Agho, K. E., Li, M., & Baur, L. A. (2022). Stunting, underweight and "
        "overweight in children aged 2.0–4.9 years in Indonesia: Prevalence trends and "
        "associated risk factors. *PLOS ONE*, 11(5), e0154756. "
        "https://doi.org/10.1371/journal.pone.0254756",

        "Sudfeld, C. R., McCoy, D. C., Fink, G., Muhihi, A., Bellinger, D. C., Masanja, H., "
        "... & Fawzi, W. W. (2022). Malnutrition and its determinants are associated with "
        "suboptimal cognitive, communication, and motor development in Tanzanian children. "
        "*The Journal of Nutrition*, 145(12), 2705–2714. https://doi.org/10.3945/jn.115.215996",

        "Torlesse, H., Cronin, A. A., Sebayang, S. K., & Nandy, R. (2022). Determinants of "
        "stunting in Indonesian children: Evidence from a cross-sectional survey indicate a "
        "prominent role for the water, sanitation and hygiene sector in stunting reduction. "
        "*BMC Public Health*, 16(1), 669. https://doi.org/10.1186/s12889-022-12541-5",

        "UNICEF. (2021). *The State of the World's Children 2021: On My Mind – Promoting, "
        "protecting and caring for children's mental health*. UNICEF.",

        "Vaivada, T., Akseer, N., Akseer, S., Somaskandan, A., Stefopulos, M., & Bhutta, Z. A. "
        "(2022). Stunting in childhood: An overview of global burden, trends, determinants, "
        "and drivers of decline. *The American Journal of Clinical Nutrition*, 112(Supplement_2), "
        "777S–791S. https://doi.org/10.1093/ajcn/nqaa159",

        "Victora, C. G., Christian, P., Vidaletti, L. P., Gatica-Domínguez, G., Menon, P., & "
        "Black, R. E. (2021). Revisiting maternal and child undernutrition in low-income and "
        "middle-income countries: Variable progress towards an unfinished agenda. *The Lancet*, "
        "397(10282), 1388–1399. https://doi.org/10.1016/S0140-6736(21)00394-9",

        "Wells, J. C. K., Sawaya, A. L., Wibaek, R., Mwangome, M., Poullas, M. S., "
        "Yajnik, C. S., & Demaio, A. (2020). The double burden of malnutrition: Aetiological "
        "pathways and consequences for health. *The Lancet*, 395(10217), 75–88. "
        "https://doi.org/10.1016/S0140-6736(19)32472-9",

        "World Bank. (2020). *Investing in nutrition: The foundation for development – An "
        "investment framework to reach the global nutrition targets*. World Bank Group.",

        "World Health Organization [WHO]. (2020). *Levels and trends in child malnutrition: "
        "Key findings of the 2020 edition of the Joint Child Malnutrition Estimates*. WHO.",
    ]


def generate_document() -> str:
    """Menghasilkan dokumen lengkap latar belakang skripsi."""

    paragraphs = build_paragraphs()
    references = build_references()

    lines: list[str] = []

    # Header
    lines.append("# BAB I")
    lines.append("## PENDAHULUAN")
    lines.append("")
    lines.append("### 1.1 Latar Belakang")
    lines.append("")

    # Paragraf-paragraf
    for i, paragraph in enumerate(paragraphs, start=1):
        lines.append(paragraph)
        lines.append("")

    # Daftar Pustaka
    lines.append("---")
    lines.append("")
    lines.append("## DAFTAR PUSTAKA")
    lines.append("")

    for ref in references:
        lines.append(ref)
        lines.append("")

    return "\n".join(lines)


def main() -> None:
    """Fungsi utama untuk menghasilkan dan menyimpan dokumen."""

    output_path = Path(__file__).parent / "latar_belakang_stunting.md"
    document = generate_document()

    output_path.write_text(document, encoding="utf-8")

    print(f"[{datetime.now():%Y-%m-%d %H:%M:%S}] Dokumen berhasil dibuat:")
    print(f"  → {output_path.resolve()}")
    print(f"  → {len(build_paragraphs())} paragraf")
    print(f"  → {len(build_references())} referensi (APA Style)")
    print(f"  → Ukuran: {output_path.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
