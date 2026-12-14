---
weight: 1
title: "Selisihnya Juga Punya Selisih: Mengenali Fungsi Kuadrat dari Tabel"
date: 2026-12-15T05:40:00+07:00
draft: false
authors: ["Gunanto"]
description: "Dua tabel bisa terlihat sama-sama naik, tetapi cara naiknya berbeda. Jika selisih antarbaris selalu tetap, fungsinya linear. Jika selisihnya sendiri membesar dengan pola tetap, kita sedang berhadapan dengan fungsi kuadrat — dan rumusnya bisa ditemukan dari tabel itu sendiri."
featuredImage: "featured-image.webp"
tags: ["Aljabar dan Fungsi", "Fungsi Kuadrat", "Fungsi Nonlinear", "Generalisasi Pola", "Kelas VIII", "Kelas IX"]
categories: ["Matematika"]

math:
  enable: true
---

"Pak, ini naiknya kok tidak sama?" Pertanyaan itu muncul ketika kami menyusun ubin persegi di meja kelas: satu ubin, lalu persegi $2 \times 2$, lalu $3 \times 3$, dan seterusnya. Seorang murid mencatat jumlah ubinnya di buku, lalu berhenti. Baris pertama naik sedikit, baris berikutnya naik lebih banyak, dan kenaikannya terus membesar. Ia mengira catatannya salah. Padahal catatannya justru sedang menunjukkan sesuatu yang penting: tidak semua pertumbuhan berjalan lurus, dan tabel bisa memberi tahu kita jenis pertumbuhannya sebelum kita menggambar grafiknya.

Kuncinya bukan melihat angkanya, melainkan melihat *selisihnya*. Dan kalau selisihnya pun masih berubah, jangan berhenti — hitung selisih dari selisih itu.

<!--more-->

## Dua tabel yang sama-sama naik

Perhatikan dua tabel berikut. Keduanya naik setiap kali $x$ bertambah satu.

| $x$ | 0 | 1 | 2 | 3 | 4 | 5 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Tabel A | 2 | 5 | 8 | 11 | 14 | 17 |
| Tabel B | 1 | 2 | 5 | 10 | 17 | 26 |

Sekilas keduanya mirip: mulai dari angka kecil, berakhir di belasan dan dua puluhan. Perbedaannya baru terlihat ketika kita menghitung selisih antarbaris yang berurutan.

Pada Tabel A, selisihnya adalah $5-2=3$, $8-5=3$, $11-8=3$, dan seterusnya selalu 3. Kenaikannya tetap. Inilah ciri fungsi linear: setiap langkah $x$ menambah $y$ dengan jumlah yang sama. Rumusnya pun mudah dibaca, yaitu $y = 3x + 2$. Angka 3 adalah selisih tetapnya, angka 2 adalah nilai awal ketika $x = 0$. Grafiknya garis lurus, karena langkahnya tidak pernah berubah.

Pada Tabel B, selisihnya adalah $2-1=1$, $5-2=3$, $10-5=5$, $17-10=7$, dan $26-17=9$. Kenaikannya tidak tetap; ia sendiri ikut membesar. Karena kenaikannya membesar, grafiknya tidak mungkin lurus — ia melengkung ke atas, makin lama makin curam. Tabel B adalah jejak sebuah fungsi kuadrat, tepatnya $y = x^2 + 1$.

![Dua panel grafik dari titik-titik tabel: panel kiri titik-titik y sama dengan 3x tambah 2 membentuk garis lurus karena selisihnya tetap 3, panel kanan titik-titik y sama dengan x kuadrat tambah 1 membentuk lengkungan yang makin curam karena selisihnya membesar 1, 3, 5, 7, 9](diagram-selisih-linear-kuadrat.png)

Perhatikan gambar di atas. Titik-titik merah adalah isi kedua tabel. Di panel kiri titik-titik itu segaris; di panel kanan titik-titik itu menaiki lengkungan. Tabel dan grafik bercerita hal yang sama, hanya dengan bahasa yang berbeda.

## Selisih kedua: sidik jari fungsi kuadrat

Kalau selisih pertama pada Tabel B adalah 1, 3, 5, 7, 9, berapa selisih dari selisih itu? $3-1=2$, $5-3=2$, $7-5=2$, $9-7=2$. Tetap! Inilah yang disebut **selisih kedua**, dan selisih kedua yang tetap adalah sidik jari fungsi kuadrat.

Alasannya bisa dilihat dari ubin persegi tadi. Persegi $1 \times 1$ berisi 1 ubin, $2 \times 2$ berisi 4, $3 \times 3$ berisi 9, $4 \times 4$ berisi 16. Selisihnya 3, 5, 7 — bilangan ganjil yang membesar. Mengapa? Karena untuk memperbesar persegi, kita menambahkan satu baris baru dan satu kolom baru sekaligus, dan baris serta kolom itu makin panjang setiap kali persegi membesar. Tambahannya ikut membesar, tetapi membesarnya teratur: selalu bertambah 2. Di situlah selisih kedua yang tetap berasal.

Jadi ada tangga cara membaca tabel. Selisih pertama tetap berarti linear. Selisih pertama berubah tetapi selisih kedua tetap berarti kuadrat. Satu tingkat kerumitan pada tabel berkorespondensi dengan satu tingkat pangkat pada rumus.

## Menemukan rumusnya dari tabel

Sidik jari saja belum cukup; kita juga ingin rumusnya. Misalkan sebuah tabel berbunyi:

| $x$ | 0 | 1 | 2 | 3 | 4 |
| ---: | ---: | ---: | ---: | ---: | ---: |
| $y$ | 3 | 6 | 11 | 18 | 27 |

Selisih pertamanya 3, 5, 7, 9 dan selisih keduanya selalu 2, jadi ini fungsi kuadrat. Karena selisih keduanya 2, suku kuadratnya adalah $x^2$ — untuk $y = x^2$, selisih keduanya juga tepat 2, seperti terlihat pada Tabel B. Sekarang kurangkan $x^2$ dari setiap nilai $y$:

| $x$ | 0 | 1 | 2 | 3 | 4 |
| ---: | ---: | ---: | ---: | ---: | ---: |
| $y - x^2$ | 3 | 5 | 7 | 9 | 11 |

Sisanya membentuk pola linear yang akrab: naik 2 setiap langkah, mulai dari 3, jadi sisanya adalah $2x + 3$. Gabungkan kembali, diperoleh

$$y = x^2 + 2x + 3.$$

Uji rumus ini pada baris terakhir: untuk $x = 4$, hasilnya $16 + 8 + 3 = 27$, cocok dengan tabel. Dan kita bahkan bisa meramalkan baris berikutnya: untuk $x = 5$, $y = 25 + 10 + 3 = 38$. Selisihnya dari 27 adalah 11, melanjutkan pola selisih ganjil 3, 5, 7, 9, 11. Semua konsisten.

Cara ini — tebak suku kuadratnya dari selisih kedua, kurangkan, lalu baca sisa linearnya — adalah bentuk awal dari generalisasi pola: dari beberapa baris tabel, kita menyusun rumus yang berlaku untuk baris berapa pun.

## Satu peringatan jujur

Ada batas yang perlu diucapkan di kelas. Tabel yang pendek tidak pernah *membuktikan* bahwa polanya akan berlanjut selamanya. Lima baris pertama bisa saja cocok dengan banyak rumus lain yang berpisah di baris keenam. Selisih kedua yang tetap pada baris-baris yang kita punya adalah petunjuk kuat, tetapi kepastiannya datang dari konteksnya: ubin persegi memang harus mengikuti $x^2$, luas memang membesar secara kuadrat, dan seterusnya. Tabel memberi dugaan; cerita di balik tabel yang memberi alasan.

Itu sebabnya di kelas kami urutannya selalu sama: susun bendanya, catat tabelnya, hitung selisihnya, baru tulis rumusnya. Rumus yang lahir dari benda dan tabel tidak terasa seperti hafalan, karena murid melihat sendiri dari mana angka-angkanya datang.

## Coba sendiri

Sebuah pola ubin menghasilkan tabel berikut, dengan $x$ nomor gambar mulai dari 1.

| $x$ | 1 | 2 | 3 | 4 | 5 |
| ---: | ---: | ---: | ---: | ---: | ---: |
| $y$ | 2 | 5 | 10 | 17 | 26 |

Hitung selisih pertama dan selisih keduanya, lalu temukan rumusnya dan ramalkan nilai untuk gambar ke-6.

Selisih pertamanya 3, 5, 7, 9 dan selisih keduanya selalu 2, jadi ini fungsi kuadrat dengan suku $x^2$. Mengurangkan $x^2$ dari $y$ menyisakan 1, 1, 1, 1, 1 — tetap. Jadi rumusnya $y = x^2 + 1$, dan gambar ke-6 berisi $36 + 1 = 37$ ubin.

Lain kali bertemu tabel yang naiknya tidak sama, jangan buru-buru mengira catatannya salah. Mungkin selisihnya sedang bercerita, dan selisih dari selisihnya adalah akhir ceritanya.
