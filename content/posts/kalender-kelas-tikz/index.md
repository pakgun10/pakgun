---
title: "Kalender Kelas yang Digambar dengan TikZ: Grid Tanggal yang Tidak Membolong"
date: 2026-12-04T20:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Menggambar kalender bulan di kelas dengan TikZ: mod aritmetika yang bekerja diam-diam, satu lingkaran aksen untuk hari penting, dan kalender yang tidak pernah salah hitung."
featuredImage: "featured-image.png"
tags: ["TikZ", "Kalender", "Modulo", "Aritmetika", "Kelas VII"]
categories: ["Matematika"]

math:
  enable: true
---

Di dinding kelas saya ada kalender belanjaan yang hangatnya luntur di pojok-pojoknya. Tiap awal bulan, biasanya saya meminta siswa piket untuk menuliskan ulang tanggalnya di papan. Tahun lalu, saat mengajar operasi hitung campuran di kelas VII, saya mencoba hal yang berbeda: kalau kita bisa menggambar garis bilangan, diagram batang, sampai jaring-jaring kubus dengan TikZ, kenapa kalender tidak?

Rupanya kalender adalah soal aritmetika yang menyamar jadi benda sehari-hari. Di balik gridnya yang tampak sederhana ada satu operasi yang sering saya ajarkan tapi jarang saya perlihatkan bekerja: **modulo**, sisa pembagian.

## Kalender Sebenarnya Soal Sisa Pembagian

Pertanyaan pertama yang saya lempar ke kelas sederhana saja: "Kalau tanggal 1 Desember jatuh hari Selasa, tanggal 8 jatuh hari apa?" Semua murid bisa menjawab. "Tanggal 15?" Masih bisa. "Tanggal 25?" Di sini mulai ada yang menghitung dengan jarinya, dan ada yang menjawab dengan tergesa.

Jawabannya sebenarnya satu rumus yang sama. Kalau hari Senin saya beri nomor kolom 0, Selasa 1, Rabu 2, sampai Ahad 6, maka tanggal $n$ masuk kolom:

$$\text{kolom} = n \bmod 7$$

Tanggal 8, 15, dan 25: $8 \bmod 7 = 1$ (Selasa), $15 \bmod 7 = 1$ (Selasa), $25 \bmod 7 = 4$ (Jumat). Murid-murid yang sudah hafal tabel perkalian sebenarnya sudah punya bekal penuh untuk ini, karena modulo hanya bertanya "sewaktu dibagi tujuh, sisanya berapa?".

Yang membuat kelas ramai adalah mengeceknya ke kalender sungguhan. Kalender Desember 2026 memang menempatkan tanggal 1 di Selasa, dan murid bisa memverifikasi sendiri bahwa tanggal 8 benar-benar berbaris di bawahnya. Ada kepuasan tersendiri saat rumus di papan cocok dengan kertas di dinding.

## Menuliskan Aturan Itu dalam Bahasa TikZ

Bagian yang saya sukai dari TikZ: aturan itu ditulis apa adanya. Satu perintah `\foreach` menggambar 31 kotak sekaligus, dan posisi setiap kotak dihitung, bukan ditunjuk satu per satu:

```latex
\foreach \n in {2,...,31}{
  \pgfmathtruncatemacro{\col}{mod(\n,7)}
  \pgfmathtruncatemacro{\row}{int((\n-1)/7)}
  \node[draw=BoxLine] at (\col+0.5, 5-\row) {\n};
}
```

Dua baris di tengah adalah seluruh matematikanya. `mod(\n,7)` menentukan kolom hari. `int((\n-1)/7)` menentukan baris minggu: tanggal 1 sampai 7 di baris pertama, 8 sampai 14 di baris kedua, dan seterusnya. Hanya saja Desember 2026 tidak mulai hari Senin, jadi tanggal 1 harus dipindah ke kolom Selasa dan sisanya mengikuti. Di file lengkapnya saya gambar tanggal 2 sampai 31 dengan rumus di atas, lalu kotak tanggal 1 diletakkan terpisah di kolom Selasa supaya isinya tidak tertutup kotak minggu pertama penuh.

Kesalahan pertama saya saat menyusun gambar ini justru pelajaran bagus untuk kelas: saya mula-mula menulis `mod(\n+5,7)` untuk menggeser semua tanggal karena 1 jatuh di Selasa, lalu lupa bahwa baris minggu juga harus ikut dihitung dari posisi awal yang sama. Hasilnya kalender yang cantik tapi tanggalnya semrawut: 31 muncul di Sabtu, padahal Desember 2026 selesai di Kamis. Saya perbaiki dengan menghitung ulang dari tanggal 1 saja, dan menggeser hanya di tempat yang perlu. Persis seperti memperbaiki urutan pengerjaan soal cerita: kerjakan yang diketahui dulu, baru geser sisanya.

## Satu Lingkaran untuk Hari yang Penting

Kalender kelas bukan sekadar penanggal; ia jadwal. Ulangan harian, pengumpulan tugas, hari praktikum ke lab. Di gambar saya, tanggal 17 diberi lingkaran aksen:

```latex
\node[circle,draw=Accent,very thick,minimum width=1.1cm] at (3.5,3) {};
```

Koordinat $(3.5, 3)$ itu sendiri hasil hitung: kolom 17 adalah $17 \bmod 7 = 3$, jadi $x = 3 + 0.5$; barisnya $\text{int}(16/7) = 2$, jadi $y = 5 - 2 = 3$. Lingkaran itu diletakkan oleh aritmetika, bukan oleh kira-kira. Ini poin yang selalu saya tekankan ke murid saat mereka menggambar apa pun dengan bantuan komputer: yang digambar benar bukan karena kebetulan, tapi karena perhitungannya bisa ditunjukkan.

![Kalender Desember 2026 yang dihasilkan dari kompilasi TikZ: tanggal 1 di Selasa, lingkaran aksen menandai ulangan harian tanggal 17.](kalender-desember.png)

Setelah gambar jadi, murid saya diminta "mengaudit" kalender buatannya: cocokkan tiga tanggal acak dengan kalender dinding. Tanggal 7 harus di Senin, 31 harus di Kamis, 24 harus di Kamis. Kalau ada satu saja yang meleset, rumusnya yang diperiksa ulang, bukan gambar yang diutak-atik asal.

## Kalender di Kelas, Bukan Hanya di Layar

Karena gambar TikZ-nya bisa saya cetak berukuran A3, kalender itu akhirnya benar-benar menempel di dinding kelas, menggantikan kalender belanjaan yang luntur itu. Bedanya sekarang: di pojok kalender saya tempel potongan kodenya. Anak-anak yang lewat bisa berhenti, membaca dua baris `mod` dan `int` yang mengatur seluruh susunan tanggal, dan sesekali ada yang bertanya apa artinya. Jawaban saya selalu sama: itu aturan yang membuat kalender ini tidak pernah salah hitung.

Saya juga mulai meminta siswa piket memverifikasi awal bulan. Tugasnya bukan menyalin tanggal lagi, tapi menguji: apakah tanggal 1 bulan baru benar jatuh di kolom yang dijanjikan rumus? Kalau ya, artinya aturan di pojok kertas itu masih setia. Kalau tidak, ada yang menarik untuk dibicarakan bersama, misalnya tahun yang bergeser satu hari setelah kabisat. Kelas yang memeriksa aturannya sendiri ternyata lebih mengingat aturan itu daripada kelas yang hanya menerimanya jadi.

## Yang Siswa Dapat di Luar Tanggalnya

Dari satu gambar kalender, beberapa hal ikut terbawa. Murid berlatih modulo tanpa merasa belajar operasi asing; bagi banyak anak, "sisa pembagian" terdengar abstrak sampai mereka melihat ia menentukan hari Kamis. Murid juga melihat perulangan sebagai alat: 31 kotak digambar satu perintah, bukan tiga puluh satu salin-tempel. Dan yang paling saya hargai, mereka melihat gambar yang bisa diverifikasi sendiri. Tidak ada yang perlu dipercaya buta; semuanya bisa dicek ke kalender di dinding.

Di pertemuan berikutnya ada yang bertanya, "Pak, kalau Februari kabisat gimana?" Pertanyaan itu sebenarnya undangan ke diskusi berikutnya: 366 mod 7, tahun kabisat, dan kenapa hari di tahun yang sama bisa bergeser. Kalender kelas ternyata bukan hanya alat piket. Ia soal aritmetika yang bekerja diam-diam sepanjang tahun, dan kali ini murid-murid saya bisa melihat mesinnya jalan.

> 📎 **Berkas TikZ lengkap:** [kalender-kelas-tikz.tex](tex/kalender-kelas-tikz.tex) — siap kompilasi (butuh paket `tikz`).
