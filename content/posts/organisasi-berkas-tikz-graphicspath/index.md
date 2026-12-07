---
title: "Satu Folder Gambar untuk Banyak Dokumen: Mengatur Berkas TikZ yang Dipakai Ulang"
date: 2026-12-05T15:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Ketika gambar TikZ dipakai di modul ajar, kisi-kisi, dan slide sekaligus, berkas yang tercecer jadi masalah. Catatan tentang cara saya akhirnya menata folder gambar dengan graphicspath."
featuredImage: "featured-image.webp"
tags: ["LaTeX", "TikZ", "organisasi berkas"]
categories: ["LaTeX"]
math:
  enable: true
---

Minggu lalu saya membuka folder dokumen di laptop dan menemukan sesuatu yang memalukan: ada tiga berkas bernama hampir sama — `jaring-kubus.png`, `jaring-kubus-final.png`, dan `jaring-kubus-fix2.png`. Ketiganya gambar jaring-jaring kubus untuk lembar kerja, dan saya sama sekali tidak ingat mana yang versi benar. Yang lebih buruk, gambar yang sama ternyata saya salin ke tiga folder dokumen yang berbeda: folder modul ajar, folder kisi-kisi ulangan, dan folder slide pembelajaran.

Kalau besok saya menemukan kesalahan pada gambar itu — misalnya label sisi yang tertukar — saya harus memperbaikinya di tiga tempat. Dan berdasarkan pengalaman, saya pasti lupa satu.

Masalah ini bukan soal kemampuan menggambar TikZ. Saya sudah cukup lama menggambar dengan TikZ dan merasa nyaman dengan sintaksnya. Masalahnya murni soal kebersihan rumah: di mana gambar saya *tinggal*, dan bagaimana dokumen menemukannya.

## Salin-tempel adalah utang yang menunggu jatuh tempo

Awalnya semua berjalan sederhana. Satu dokumen, satu gambar, satu berkas. Saya buat gambar dengan berkas `.tex` terpisah, kompilasi jadi PDF, konversi ke PNG, lalu salin ke folder dokumen yang memakainya. Selesai.

Lalu jumlah dokumen bertambah. Modul ajar menyalin gambar dari lembar kerja. Slide menyalin gambar dari modul ajar. Rencana pengayaan menyalin dari slide. Enam bulan kemudian, gambar yang sama ada di lima tempat, dan setiap salinan punya umur penyimpanan sendiri. Yang saya salin-tempel bukan cuma berkas, tapi utang: setiap perbaikan pada gambar asli harus dibayar di semua salinannya.

Ada juga jebakan yang lebih halus. Kadang saya mengedit versi salinan — misalnya mengubah ukuran label supaya terbaca di proyektor — tanpa mencatatnya. Beberapa bulan kemudian dua versi gambar "sama" ternyata berbeda isinya, dan saya tidak bisa menjelaskan kenapa.

## Satu folder gambar, semua dokumen menunjuk ke sana

Solusi yang saya pakai sekarang sederhana: semua gambar TikZ yang siap pakai tinggal di **satu folder tunggal**, misalnya `gambar/`, di luar folder dokumen mana pun. Dokumen-dokumen tidak menyimpan salinan gambar — mereka hanya *menunjuk* ke folder itu.

LaTeX punya perintah untuk ini:

```latex
\graphicspath{{/home/gunanto/dokumen/gambar/}}
```

Setelah baris itu ada di preamble, saya bisa menulis `\includegraphics{jaring-kubus}` tanpa path panjang, dari dokumen mana saja. Gambar ditemukan di folder pusatnya.

Untuk modul ajar yang dijakukan ke orang lain — rekan sejawat, peserta KKG — folder pusat tidak ikut terkirim. Untuk kasus ini saya menyalin folder `gambar/` ke dalam paket zip saat berkas dikirim, tetapi **salinan kerja** tetap satu. Jadi ada satu versi kebenaran di laptop, dan paket yang dikirim hanya potret pada hari itu.

## Konvensi penamaan yang menyelamatkan

Folder tunggal cepat berubah menjadi kamar berantakan kalau penamaannya asal. Sepuluh gambar pertama masih hafal di kepala. Setelah delapan puluh, `jaring-kubus-fix2.png` dan `jaring-kubus-final.png` jadi bencana.

Konvensi yang akhirnya saya pegang:

- Nama berkas mendeskripsikan *isi matematika*, bukan status revisi. `jaring-kubus-tikz.png`, bukan `final.png`.
- Tidak ada kata `final`, `fix`, atau `baru` dalam nama. Versi bukan urusan nama berkas — versi urusan kontrol sumber, dan TikZ yang disimpan sebagai teks sangat ramah untuk di-*versioning*.
- Sumber `.tex` setiap gambar disimpan bersama PNG-nya. Kalau suatu hari gambar perlu diubah, saya mengubah sumbernya dan mengompilasi ulang — bukan menyunting piksel.

Poin ketiga itu yang paling penting dan paling sering diabaikan saya dulu. PNG adalah hasil; TikZ adalah sumbernya. Menyimpan PNG tanpa sumbernya sama seperti menyimpan lembar ulangan tanpa kunci jawabannya: masih bisa dipakai, tapi tidak bisa diperiksa ulang.

## Struktur berkas seperti sekarang

Folder gambar pusat saya kini berbentuk begini:

```
gambar/
├── tikz/
│   ├── jaring-kubus.tex
│   ├── jaring-kubus.png
│   ├── garis-bilangan-bulat.tex
│   ├── garis-bilangan-bulat.png
│   └── ...
└── foto-kelas/
```

Semua berkas `.tex` gambar memakai `standalone` dengan preamble yang sama persis:

```latex
\documentclass[tikz,border=8pt]{standalone}
\definecolor{aksen}{HTML}{F7B538}
\begin{document}
\begin{tikzpicture}
  % isi gambar
\end{tikzpicture}
\end{document}
```

Karena preamblenya seragam, mengompilasi ulang semua gambar sekaligus bisa dilakukan dengan satu perintah shell. Ketika saya mengubah warna aksen di seluruh koleksi, saya tidak mengedit lima puluh PNG — saya mengedit satu definisi warna dan mengompilasi ulang.

![Ilustrasi struktur: dokumen-dokumen menunjuk ke satu folder gambar pusat](struktur-folder-gambar.png)

## Konflik yang dulu saya takutkan, ternyata jarang

Satu keraguan yang membuat saya lama beralih: bagaimana kalau dokumen A butuh gambar versi berbeda dari dokumen B? Rupanya kasus ini jauh lebih jarang daripada yang saya bayangkan. Hampir selalu, "versi berbeda" itu hanya masalah *ukuran render* — dan itu diatur di `\includegraphics[width=...]`, bukan di gambar aslinya. Gambar vektor dari PDF TikZ bisa dikecilkan dibesarkan tanpa rusak, jadi satu sumber cukup untuk slide dan untuk lembar kerja.

Kasus yang benar-benar beda isi, saya beri nama berkas berbeda secara jujur: `jaring-kubus-berlabel-dimensi.tex` misalnya. Dua berkas, dua nama deskriptif, tanpa kata final.

## Refleksi kecil di akhir

Saya sadar topik ini tidak sekilas-sekilas itu terkait matematika. Tapi guru yang membuat bahan ajarnya sendiri akhirnya pasti bertemu masalah yang sama: bukan "bagaimana menggambar", melainkan "bagaimana menjaga gambar yang sudah digambar". Kebanyakan dari kita belajar menggambar dulu, dan menjaga rumah baru dipikirkan setelah rumah berantakan — persis seperti siswa saya yang pandai menghitung tapi lemarinya yang catatan latihannya tidak pernah rapi.

Perbaikan kecil seperti ini tidak terlihat dari luar. Tidak ada siswa yang tahu folder gambar saya sekarang tertata. Tapi setiap kali saya menyiapkan lembar kerja dan gambar langsung ketemu tanpa mencari, ada rasa tenang yang kecil dan nyata. Untuk pekerjaan yang kita lakukan bertahun-tahun, rasa tenang macam itu menumpuk menjadi sesuatu yang besar.

> 📎 **Contoh berkas gambar lengkap:** [gambar-contoh.tex](tex/gambar-contoh.tex) — contoh berkas standalone siap kompilasi (butuh paket `tikz` dan `xcolor`).
