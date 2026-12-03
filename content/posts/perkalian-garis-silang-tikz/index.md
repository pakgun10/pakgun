---
title: "Menggambar Perkalian Garis Silang dengan TikZ: Titik Potong yang Dihitung, Bukan Ditebak"
date: 2026-12-02T19:30:00+07:00
draft: false
authors: ["Gunanto"]
description: "Metode perkalian garis silang sering saya tunjukkan sekilas di papan tulis, dan gambarnya hampir selalu berantakan. Kemarin saya akhirnya duduk dan menggambarnya dengan TikZ — dan ternyata justru di titik perpotongan itulah TikZ paling membantu saya jujur."
featuredImage: "featured-image.webp"
tags: ["TikZ", "perkalian", "metode alternatif", "media pembelajaran"]
categories: ["Matematika"]

math:
  enable: true
---

Ada satu metode perkalian yang setiap kali saya perlihatkan di kelas pasti membuat suasana berubah: perkalian garis silang, yang kadang disebut metode Jepang atau line multiplication. Ketika anak-anak biasanya menghitung dengan cara bersusun yang berulang tahun mereka hafal, tiba-tiba mereka melihat perkalian sebagai gambar — garis-garis yang berpotongan, lalu titik-titiknya dihitung. "Pak, kok bisa?" adalah kalimat yang hampir pasti muncul, dan saya selalu senang mendengarnya, karena pertanyaan itu adalah tanda bahwa mereka benar-benar bertanya, bukan hanya menyalin.

<!--more-->

Tapi jujur saja, menggambar metode ini di papan tulis adalah pekerjaan yang menantang. Untuk $21 \times 23$, saya harus menggambar dua garis miring untuk angka 2 dan satu garis untuk angka 1 (semuanya miring ke kanan atas), lalu dua garis untuk angka 2 dan tiga garis untuk angka 3 dari faktor kedua, semuanya miring ke kanan bawah. Lima garis biru, lima garis merah, dan mereka harus saling berpotongan rapi. Di papan tulis, tangan saya hampir selalu membuat jarak antargaris tidak konsisten — dan akibatnya, di daerah tengah yang penuh perpotongan, titik-titiknya menumpuk dan sulit dihitung. Anak-anak di barisan belakang pasti kehilangan jejak.

Kemarin malam saya memutuskan menggambar ulang metode ini dengan TikZ, untuk dijadikan gambar di lembar kerja. Saya kira pekerjaannya akan cepat selesai. Ternyata justru bagian yang paling saya takuti di papan tulis — titik-titik perpotongan — menjadi bagian yang paling menarik di TikZ, karena TikZ tidak meminta saya menandai titik itu dengan perasaan. Ia menghitungnya.

## Aturan mainnya dulu

Sekadar menyamakan persepsi, ini cara kerja metode garis silang untuk $21 \times 23$. Faktor pertama, 21, digambar sebagai garis-garis miring ke kanan atas: dua garis untuk digit puluhan (2), satu garis untuk digit satuan (1). Faktor kedua, 23, digambar sebagai garis-garis miring ke kanan bawah: dua garis untuk puluhan, tiga garis untuk satuan. Setiap perpotongan garis biru dan garis merah adalah satu titik yang harus dihitung.

Titik-titik itu kemudian dikelompokkan per "pita" diagonal, dari kanan bawah ke kiri atas. Pita paling kanan bawah adalah perpotongan garis satuan dengan garis satuan: di sini hanya $1 \times 3 = 3$ titik. Pita di atasnya mencampur garis puluhan 21 dengan garis satuan 23 dan sebaliknya: $2 \times 3 + 1 \times 2 = 8$ titik. Pita teratas: $2 \times 2 = 4$ titik. Dibaca dari kiri ke kanan sebagai digit: 4, 8, 3. Sehingga $21 \times 23 = 483$.

Kalau pita tertentu berisi sepuluh titik atau lebih, kita menyimpannya — seperti menyimpan pada penjumlahan bersusun. Untuk contoh dua digit kali dua digit, biasanya tidak sampai ke sana, tapi begitu saya mencoba $47 \times 68$ di kelas, pita tengahnya langsung melebihi sepuluh dan anak-anak menyadari sendiri kenapa metode bersusun juga punya langkah "menyimpan". Kedua metode itu sebenarnya satu keluarga.

## Titik potong yang dihitung TikZ, bukan yang saya tebak

Di papan tulis, saya menandai perpotongan dengan menaruh kapur di tempat yang kira-kira benar. Di TikZ, saya bisa berhenti menebak. Setiap garis biru adalah garis dengan persamaan yang saya tahu: kalau garis biru ke-$b$ mulai dari $(b, 0)$ dan naik enam satuan ke kanan, persamaannya $y = x - b$. Setiap garis merah ke-$r$ mulai dari $(r, 6)$ dan turun, persamaannya $y = 8 - x + r$... dan seterusnya — yang penting, setiap garis punya persamaan. Perpotongan dua garis berarti penyelesaian sistem dua persamaan linear, dan itu bisa saya hitung dulu di luar TikZ, lalu masukkan sebagai koordinat:

```latex
\fill[aksen] (2.450,2.450) circle (3.4pt);
\fill[aksen] (2.900,2.900) circle (3.4pt);
```

Angka-angka desimal di koordinat itu bukan hasil visual, melainkan hasil hitung. Ini bagi saya kejujuran yang sama seperti yang sudah berkali-kali saya tulis di blog ini: kalau gambar soal matematika memuat klaim — titik ini di perpotongan garis itu, segmen ini sama panjang dengan segmen itu — klaim itu harus benar, bukan sekadar terlihat benar.

Salah satu kejutan kecil saat menggambar: komposisi garis yang saya pilih membuat pita tengah berisi delapan titik yang letaknya tersebar di empat perpotongan berbeda, dan tanpa hitungan koordinat, saya hampir pasti akan melewatkan satu. Dengan koordinat, jumlah titik pita tengah bisa saya verifikasi lewat mesin — bahkan cukup dihitung dari jumlah kombinasi garis: $2 \times 3 + 1 \times 2 = 8$. Kalau jumlah titik kuning di gambar tidak sama dengan jumlah itu, berarti ada yang salah, dan salah itu terdeteksi sebelum gambar dijatuhkan ke lembar kerja siswa.

## Label pita: bagian yang harus jeli

Setelah titik-titiknya beres, sisa pekerjaannya adalah memberi tanda 4, 8, dan 3 di tiga pita diagonal. Ini terdengar sepele, tapi justru di sinilah draft pertama saya gagal: label angka 8 saya letakkan tepat di jalur salah satu garis, dan ia tertimpa titik kuning. Saya harus menggesernya dua kali sampai jelas. Pelajaran yang sudah biasa: dalam TikZ, posisi label juga bagian dari desain, dan yang kelihatan baik di layar saya belum tentu kelihatan baik ketika gambar dikecilkan jadi setengah halaman.

![Diagram perkalian garis silang untuk 21 x 23 = 483: lima garis biru dan lima garis merah berpotongan, titik kuning dihitung per pita diagonal.](diagram-garis-silang.png)

Hal yang saya sukai dari gambar hasil akhir ini: murid bisa membaca metodenya hanya dari gambar, tanpa saya di sampingnya. Garis biru berlabel 21 di ujung kiri bawah, garis merah berlabel 23 di ujung kanan atas, tiga angka hasil di tiga pita, dan jawabannya tertulis merah kuning di pojok: $= 483$. Ketika lembar kerja ini saya pakai di kelas besok, saya tinggal bertanya: "hitung titik di setiap pita, lalu katakan padaku kenapa pita tengah berisi delapan."

## Kenapa saya tetap menggambar metode "tambahan" ini

Metode garis silang bukan materi wajib di buku kita, dan saya sadar ia tidak menggantikan penjumlahan bersusun. Ada pula kritik yang jujur dan perlu saya akui: untuk bilangan besar, metode ini lambat dan rawan salah hitung titik. Saya tidak mengajarkannya sebagai metode yang lebih baik — saya mengajarkannya sebagai bukti bahwa perkalian bukan satu ritus yang dihafal, melainkan struktur yang bisa dilihat.

Dan justru karena itu saya rela menggambar ulang dengan TikZ sesulit apapun. Banyak metode alternatif matang di video pendek di internet, tapi versi gambar di sana sering tidak konsisten: jarak garis berubah, titik potong menggantung di luar jalur garis, atau pita diagonalnya ambigu. Murid yang menonton tidak tahu itu luka gambar — mereka mengira matematikanya yang tidak jelas. Gambar yang dihitung dengan koordinat tidak punya masalah itu, dan untuk itu saja sudah sepadan dengan malam kerja saya.

> 📎 **Berkas TikZ lengkap:** [perkalian-garis-silang.tex](tex/perkalian-garis-silang.tex) — siap kompilasi (butuh paket `tikz`).
