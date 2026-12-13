---
title: "Menggambar Limas Segitiga dengan TikZ: Tiga Segitiga yang Bertemu di Satu Puncak"
date: 2026-12-13T20:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Limas segitiga sering digambar asal jadi: puncak melayang, tinggi miring, dan sisi tersembunyi hilang. Catatan bagaimana saya menggambar limas segitiga dengan TikZ yang jujur pada geometrinya."
featuredImage: "featured-image.png"
tags: ["tikz", "geometri-ruang", "bangun-ruang"]
categories: ["Matematika"]
math:
  enable: true
---

Bapak/Ibu guru matematika pasti hafal momen ini. Saya sedang menjelaskan volume limas, papan sudah berisi rumus $V = \frac{1}{3} \times \text{Luas alas} \times \text{tinggi}$, lalu saya menggambar limas dengan cepat. Segitiga alas digambar, titik puncak ditancapkan di atas — dan begitulah, selesai dalam sepuluh detik. Masalahnya, sepuluh detik itu meninggalkan gambar yang setengah bener: tinggi limas yang saya tarik turun tidak jatuh di "tengah" alas, dan salah satu sisi segitiga alas yang seharusnya tersembunyi malah digambar seperti sisi depan.

Siswa kelas VIII saya, yang baik hati, menangkapnya. "Bu, kok garis tingginya menempel di sisi? Kalau begitu tingginya bukan tinggi limas, tapi rusuk yang miring," katanya sambil mengoreksi papan tulis saya. Saya tertawa dan bilang dia benar. Tapi malamnya, catatan refleksi di jurnal mengajar saya berisi keluhan pada diri sendiri: kalau gambar limas di papan saja bisa keliru, bagaimana dengan gambar di lembar soal yang dicetak seratus eksemplar dan dipakai lintas tahun?

Dari sanalah latihan TikZ untuk limas segitiga ini dimulai. Seperti artikel-artikel TikZ sebelumnya di blog ini, tujuannya bukan pamer teknis, tapi memaksa gambar menjadi jujur: apa yang saya klaim di soal, benar-benar tampak di gambar.

<!--more-->

## Kenapa limas segitiga lebih "licik" daripada limas segiempat

Saya pernah menulis tentang menggambar limas segiempat. Untuk limas segiempat, alas persegi memberi banyak jangkar: keempat titiknya mudah diletakkan pada koordinat yang rapi, dan proyeksi puncak jatuh di tengah dengan jelas.

Limas segitiga justru lebih sulit menipu. Alasnya hanya tiga titik, tapi justru karena itu tidak ada sisi yang "dua kali sejajar" untuk dijadikan pegangan visual. Kalau alasnya digambar terlalu simetris, limasnya terlihat seperti piramida dari depan dan siswa mengira semua rusuk tegak. Kalau alasnya digambar miring asal-asalan, sulit menunjukkan sisi mana yang tersembunyi.

Dua aturan yang saya pegang saat menggambar limas segitiga:

1. **Puncak harus punya "kaki" di alas.** Saya selalu gambar proyeksi titik puncak ke bidang alas — titik $K$ — beserta garis tinggi $TK$. Tanpa titik ini, konsep tinggi limas menjadi kabur; siswa akan mengira salah satu rusuk tegak adalah tingginya.
2. **Sisi tersembunyi digambar putus-putus.** Segitiga alas punya satu sisi yang "berada di belakang" dari sudut pandang gambar, begitu juga satu rusuk sisi. Menggambar semuanya sebagai garis penuh sama dengan mengajarkan siswa membaca gambar bangun ruang secara salah.

## Kode TikZ yang saya pakai

Ini versi ringkas dari kode yang saya gunakan; berkas lengkapnya ada di tautan bagian akhir artikel:

```latex
\coordinate (A) at (0,0);
\coordinate (B) at (5,0);
\coordinate (C) at (3.4,-1.6);
\coordinate (T) at (2.2,4.2); % titik puncak
\coordinate (K) at (2.2,0);   % proyeksi puncak di alas

% sisi tampak
\draw[aksen,thick] (A) -- (B) -- (T) -- cycle;
% sisi tersembunyi
\draw[abu,dashed,thick] (A) -- (C) -- (T);
\draw[abu,dashed,thick] (B) -- (C);
% tinggi limas
\draw[teks,thick] (T) -- (K);
\draw[teks,fill=teks] (K) circle (1.6pt);
% penanda siku-siku tinggi vs alas
\draw[teks,thin] (1.7,0) -- (1.7,0.5) -- (2.2,0.5);
```

Ada tiga keputusan kecil di kode ini yang menurut saya penting.

**Pertama, koordinat puncak dan proyeksinya dibikin konsisten.** Titik $T$ di $(2.2, 4.2)$ dan titik $K$ di $(2.2, 0)$ memiliki $x$ yang sama. Artinya garis $TK$ benar-benar vertikal di layar — persis seperti tinggi limas yang ditarik tegak lurus bidang alas. Kalau $x$-nya tidak saya samakan, garis tinggi akan miring sedikit dan tanda siku-siku jadi bohong. Ini detail yang tidak terlihat mata yang terburu-buru, tapi mata siswa yang sedang memeriksa selalu menemukannya.

**Kedua, tanda siku-siku digambar manual.** TikZ tidak punya perintah otomatis "gambar siku di sini" untuk kasus seperti ini, jadi saya gambar kotak kecil dengan tiga perintah garis: `\draw (1.7,0) -- (1.7,0.5) -- (2.2,0.5)`. Kecil, tapi kotak kecil inilah yang membuat siswa percaya bahwa garis $TK$ memang tegak lurus alas, bukan sekadar kelihatan tegak.

**Ketiga, dua warna untuk dua kelompok garis.** Rusuk yang tampak saya beri warna aksen, rusuk tersembunyi abu-abu putus-putus. Di lembar soal hitam-putih kontras ini tetap terbaca karena beda pola garis (penuh vs putus-putus), bukan hanya beda warna. Pelajaran ini saya dapat waktu pertama kali mencetak soal bangun ruang dan printer sekolah memakan semua kerlap-kerlip warnanya.

## Memakai gambar ini di kelas

Gambar jadi di atas tidak berhenti sebagai ilustrasi artikel. Saya pakai dalam dua kesempatan.

Pertama, saat memperkenalkan konsep tinggi limas. Saya tunjukkan gambar yang sengaja tanpa garis tinggi dulu, lalu tanya: "Kalau saya mau menghitung volumenya, dari titik mana garis tinggi harus saya tarik?" Diskusi singkat ini jauh lebih hidup daripada langsung menunjukkan gambar yang sudah lengkap. Anak-anak akhirnya sendiri yang menyimpulkan bahwa tinggi limas adalah jarak tegak lurus dari puncak ke bidang alas, bukan panjang rusuk terpanjang.

Kedua, sebagai soal "gambar mana yang bohong". Saya buat dua gambar limas: satu benar, satu dengan garis tinggi yang sebenarnya adalah rusuk sisi. Siswa diminta memilih yang benar dan menjelaskan alasannya. Menariknya, lebih dari setengah kelas awalnya memilih yang salah — karena gambar yang salah itu kelihatan "lebih rapi". Di situ kami bicara bahwa kerapian gambar bukan jaminan kebenarannya, dan justru tanda siku-siku serta titik proyeksinya yang menyimpan informasi penting.

## Catatan teknis kecil yang saya pelajari

Kalau Bapak/Ibu mau mengadaptasi kode ini, ada beberapa hal yang saya alami langsung:

- Ketebalan garis `\thick` yang sama untuk semua rusuk membuat gambar terlihat datar. Rusuk tampak saya buat sedikit lebih tebal daripada label, dan garis putus-putus sedikit lebih tipis. Perbedaan kecil ini memberi kesan kedalaman tanpa perlu shading 3D.
- Ukuran kanvas pada `standalone` mengikuti isi gambar, jadi saya tidak perlu mengatur margin kertas. Tapi label yang keluar sedikit dari gambar akan memotong sendiri batasnya — karena itu saya selalu menaruh label titik dengan jarak `above=2pt` atau `below=3pt`, bukan menumpuknya persis di koordinat titik.
- Untuk soal yang butuh limas dengan alas berbeda-beda, saya tinggal mengubah koordinat $C$. Selama puncak $T$ dan proyeksi $K$ tetap konsisten $x$-nya, garis tinggi tetap jujur. Ini keuntungan parametrik yang tidak pernah saya dapat dari gambar hasil salin-tempel di pengolah kata.

## Menutup: gambar sebagai janji

Setiap kali saya menyematkan gambar bangun ruang di lembar soal, sebenarnya saya sedang membuat janji: bahwa garis yang saya sebut "tinggi" memang tinggi, dan garis yang saya gambar putus-putus memang tidak terlihat dari sudut pandang itu. TikZ memaksa saya menepati janji itu lewat koordinat yang bisa dipertanggungjawabkan.

Dan seperti cerita kelas di awal artikel: koreksi dari siswa tentang garis tinggi yang miring itu justru jadi pemicu terbaik. Anak-anak kita selalu membaca gambar lebih teliti daripada yang kita kira. Kalau gambar kita jujur, mereka yang akan belajar jujur membaca. Kalau gambar kita asal, mereka belajar bahwa matematika boleh asal-asalan — dan itu satu pesan yang tidak pernah saya berniat mengajarkan.

Berikut berkas lengkapnya untuk Bapak/Ibu yang ingin langsung memakai atau mengubahnya.

> 📎 **Berkas TikZ lengkap:** [limas-segitiga.tex](tex/limas-segitiga.tex) — siap kompilasi (butuh paket `tikz`).

![Sketsa limas segitiga dengan puncak T, proyeksi K pada alas segitiga ABC, garis tinggi t, dan sisi tersembunyi bergaris putus-putus](limas-segitiga-diagram.png)
