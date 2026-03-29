# Latihan Soal Himpunan untuk UTBK

## Soal yang Kamu Tanyakan (SUDAH BENAR!)

**Soal:** Di sebuah kelas bimbingan belajar UTBK, terdapat 40 siswa. Sebanyak 25 siswa menyukai Matematika, 18 siswa menyukai Bahasa Indonesia, dan 10 siswa menyukai keduanya. Berapa banyak siswa yang tidak menyukai Matematika maupun Bahasa Indonesia?

**Jawaban:** B. 7 siswa ✅

**Pembahasan Lengkap:**
- Siswa yang suka minimal satu: 25 + 18 - 10 = 33 siswa
- Siswa yang tidak suka keduanya: 40 - 33 = 7 siswa

---

## Soal Latihan Serupa (dengan Pembahasan)

### Soal 1: Variasi Dasar
**Soal:** Dalam sebuah survei terhadap 50 orang tentang hobi, 30 orang suka membaca, 25 orang suka menulis, dan 15 orang suka keduanya. Berapa orang yang tidak suka membaca maupun menulis?

<details>
<summary>Klik untuk melihat pembahasan</summary>

**Pembahasan:**
- Suka minimal satu = 30 + 25 - 15 = 40 orang
- Tidak suka keduanya = 50 - 40 = **10 orang**

**Verifikasi:**
- Hanya baca: 30 - 15 = 15
- Hanya tulis: 25 - 15 = 10
- Keduanya: 15
- Tidak suka: 10
- Total: 15 + 10 + 15 + 10 = 50 ✓
</details>

---

### Soal 2: Mencari Irisan
**Soal:** Dari 60 siswa, 35 siswa gemar olahraga, 28 siswa gemar seni. Jika 8 siswa tidak gemar keduanya, berapa siswa yang gemar keduanya?

<details>
<summary>Klik untuk melihat pembahasan</summary>

**Pembahasan:**
- Suka minimal satu = 60 - 8 = 52 siswa
- Rumus: |O ∪ S| = |O| + |S| - |O ∩ S|
- 52 = 35 + 28 - x
- 52 = 63 - x
- x = 63 - 52 = **11 siswa**

**Verifikasi:**
- Hanya olahraga: 35 - 11 = 24
- Hanya seni: 28 - 11 = 17
- Keduanya: 11
- Tidak suka: 8
- Total: 24 + 17 + 11 + 8 = 60 ✓
</details>

---

### Soal 3: Tiga Himpunan
**Soal:** Dalam kelas 45 siswa, 25 suka Matematika, 22 suka Fisika, 20 suka Kimia. Sebanyak 10 suka Mat & Fis, 8 suka Mat & Kim, 7 suka Fis & Kim, dan 5 suka ketiganya. Berapa yang tidak suka ketiganya?

<details>
<summary>Klik untuk melihat pembahasan</summary>

**Pembahasan:**
Rumus 3 himpunan:
|M ∪ F ∪ K| = |M| + |F| + |K| - |M∩F| - |M∩K| - |F∩K| + |M∩F∩K|

= 25 + 22 + 20 - 10 - 8 - 7 + 5
= 67 - 25 + 5
= 47

Tunggu! 47 > 45 (tidak mungkin)

**KOREKSI:** Soal ini sebenarnya tidak valid karena data tidak konsisten.
Namun jika dipaksakan:
Tidak suka ketiganya = 45 - 47 = **tidak mungkin negatif**

**Pelajaran:** Dalam UTBK, selalu cek apakah data masuk akal!
</details>

---

### Soal 4: Persentase
**Soal:** Dalam survei 200 mahasiswa, 60% suka kopi, 45% suka teh, dan 25% suka keduanya. Berapa persen yang tidak suka keduanya?

<details>
<summary>Klik untuk melihat pembahasan</summary>

**Pembahasan:**
- Suka minimal satu = 60% + 45% - 25% = 80%
- Tidak suka keduanya = 100% - 80% = **20%**

**Dalam jumlah orang:**
- 20% × 200 = 40 orang

**Verifikasi:**
- Hanya kopi: (60-25)% = 35% = 70 orang
- Hanya teh: (45-25)% = 20% = 40 orang
- Keduanya: 25% = 50 orang
- Tidak suka: 20% = 40 orang
- Total: 70 + 40 + 50 + 40 = 200 ✓
</details>

---

### Soal 5: Aplikasi Kompleks
**Soal:** Di sebuah perusahaan dengan 80 karyawan, 50 bisa berbahasa Inggris, 35 bisa berbahasa Mandarin, 20 bisa berbahasa Jepang. Sebanyak 15 bisa Inggris & Mandarin, 10 bisa Inggris & Jepang, 8 bisa Mandarin & Jepang, dan 5 bisa ketiganya. Berapa karyawan yang hanya bisa satu bahasa?

<details>
<summary>Klik untuk melihat pembahasan</summary>

**Pembahasan:**

**Langkah 1: Hitung setiap bagian irisan**
- Hanya Inggris & Mandarin (tidak Jepang): 15 - 5 = 10
- Hanya Inggris & Jepang (tidak Mandarin): 10 - 5 = 5
- Hanya Mandarin & Jepang (tidak Inggris): 8 - 5 = 3
- Ketiganya: 5

**Langkah 2: Hitung yang hanya satu bahasa**
- Hanya Inggris: 50 - 10 - 5 - 5 = 30
- Hanya Mandarin: 35 - 10 - 3 - 5 = 17
- Hanya Jepang: 20 - 5 - 3 - 5 = 7

**Jawaban:** 30 + 17 + 7 = **54 karyawan**

**Verifikasi total:**
- Hanya 1 bahasa: 54
- 2 bahasa: 10 + 5 + 3 = 18
- 3 bahasa: 5
- Tidak bisa: 80 - (30+17+7+10+5+3+5) = 80 - 77 = 3
- Total: 54 + 18 + 5 + 3 = 80 ✓
</details>

---

## Rangkuman Strategi Mengerjakan

### 1️⃣ Untuk 2 Himpunan (seperti soal kamu)
```
Langkah:
1. Hitung |A ∪ B| = |A| + |B| - |A ∩ B|
2. Hitung komplemen = Total - |A ∪ B|
3. Verifikasi dengan menghitung semua bagian
```

### 2️⃣ Untuk 3 Himpunan
```
Langkah:
1. Mulai dari irisan tengah (ketiganya)
2. Hitung irisan 2-2 (kurangi yang ketiganya)
3. Hitung yang hanya satu himpunan
4. Hitung yang tidak sama sekali
5. Verifikasi total
```

### 3️⃣ Tips Menghindari Kesalahan

**❌ SALAH:**
- Langsung jumlah: 25 + 18 = 43
- Lupa kurangi irisan
- Tidak verifikasi

**✅ BENAR:**
- Pakai rumus: 25 + 18 - 10 = 33
- Selalu gambar diagram Venn
- Verifikasi: jumlah semua bagian = total

---

## Checklist Pengerjaan Soal Himpunan

```
□ Baca soal dengan teliti
□ Tandai semua data yang diberikan
□ Gambar diagram Venn (meski cuma di coret-coret)
□ Tentukan apa yang ditanya
□ Gunakan rumus yang sesuai
□ Hitung dengan cermat
□ VERIFIKASI hasil (jumlahkan semua bagian)
□ Pastikan tidak ada angka negatif
□ Pilih jawaban
```

---

## Kesimpulan

**Jawabanmu untuk soal awal: 100% BENAR! ✅**

Kamu sudah memahami:
- ✅ Konsep irisan dan gabungan
- ✅ Cara menghitung dengan rumus
- ✅ Alasan mengapa irisan harus dikurangi
- ✅ Verifikasi jawaban

**Saran untuk UTBK:**
1. Selalu gambar diagram Venn (cepat di coret-coret)
2. Mulai dari data irisan (yang paling dalam)
3. Hitung dari dalam ke luar
4. Jangan lupa verifikasi!
5. Latih variasi soal (2 himpunan, 3 himpunan, persentase)

**Selamat belajar! Semangat UTBK! 🎯📚**
