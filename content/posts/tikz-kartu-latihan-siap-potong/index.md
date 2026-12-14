---
weight: 1
title: "Delapan Kartu dalam Satu Lembar: Membuat Kartu Latihan Siap Potong dengan TikZ"
date: 2026-12-14T08:01:00+07:00
draft: false
authors: ["Gunanto"]
description: "Kartu latihan kecil membuat kelas bergerak: satu murid satu soal, lalu bertukar dengan teman. Dengan TikZ, delapan kartu rapi muat dalam satu lembar A4, lengkap dengan garis potong dan jawaban di baliknya."
featuredImage: "featured-image.webp"
tags: ["TikZ", "LaTeX", "Kartu Latihan", "Media Ajar", "Latihan Soal"]
categories: ["Matematika"]
math:
  enable: true
---

Ada latihan yang suasananya langsung berbeda hanya karena soalnya tidak ditulis di papan, melainkan dibagikan sebagai kartu kecil. Setiap murid memegang satu kartu, mengerjakan soalnya di buku, lalu berdiri mencari teman untuk bertukar kartu. Lima belas menit, satu kelas bergerak, dan tanpa terasa setiap anak sudah mengerjakan lima sampai enam soal.

<!--more-->

Masalahnya selalu di persiapan. Membuat kartu dengan tangan berarti menggunting kertas satu per satu dan menulis soal yang sama berulang kali. Membuatnya di pengolah kata juga tidak kalah melelahkan: tabelnya bergeser, ukuran kartu tidak sama, dan garis potongnya hilang entah ke mana. Di sinilah TikZ membantu saya. Satu lembar A4 saya bagi menjadi delapan kartu yang sama besar, dua kolom dan empat baris, lengkap dengan garis putus-putus sebagai panduan gunting. Saya cukup menulis soalnya sekali dalam daftar, dan TikZ yang mengulanginya ke posisi yang tepat.

## Idenya: Satu Daftar Soal, Delapan Kotak

Kunci dari cara ini adalah perintah `\foreach`. Saya menulis daftar soal beserta nomornya, lalu TikZ menempatkan setiap soal ke kotak berikutnya. Posisi kotak dihitung dari nomor kartu: kartu ganjil di kolom kiri, kartu genap di kolom kanan, dan setiap dua kartu turun satu baris. Rumus kecilnya memakai pembagian dan sisa bagi, tetapi sekali ditulis, pola ini bisa dipakai untuk topik apa pun.

Contohnya untuk pemanasan bilangan bulat dan pecahan di kelas VII. Delapan soal singkat seperti $-7 + 12$, $\frac{3}{4} + \frac{1}{2}$, dan $\sqrt{144}$ cukup untuk membuka pelajaran tanpa membuat kelas tegang. Setiap kartu hanya memuat satu soal dan nomor kecil di pojok, supaya murid yang bertukar kartu bisa mencatat nomor soal yang sudah ia kerjakan.

```latex
\newcommand{\kartusoal}[2]{% #1 nomor, #2 soal
  \pgfmathtruncatemacro{\kolom}{mod(#1-1,2)}
  \pgfmathtruncatemacro{\baris}{int((#1-1)/2)}
  \begin{scope}[shift={(\kolom*8.5,-\baris*6)}]
    \draw[dashed, gray] (0,0) rectangle (8,5.5);
    \node[anchor=north west] at (0.3,5.2) {\small #1};
    \node at (4,2.75) {\Large $#2$};
  \end{scope}
}
```

Perhatikan garis kotaknya: `dashed` dan berwarna abu-abu. Garis putus-putus memberi tahu tangan yang memegang gunting bahwa di situlah ia memotong, tanpa meninggalkan garis tebal yang mengganggu di kartu yang sudah jadi. Ukuran kartu $8 \times 5{,}5$ cm terasa pas di tangan murid, cukup besar untuk soal dan coretan kecil, cukup kecil untuk ditukar sambil berdiri.

## Menulis Delapan Soal Sekaligus

Sesudah perintah kartunya jadi, mengisi satu lembar tinggal memanggilnya delapan kali. Inilah bagian yang paling saya sukai: mengganti topik berarti mengganti delapan baris ini saja, rangkanya tidak perlu disentuh lagi.

```latex
\begin{tikzpicture}
  \kartusoal{1}{-7 + 12}
  \kartusoal{2}{\frac{3}{4} + \frac{1}{2}}
  \kartusoal{3}{\sqrt{144}}
  \kartusoal{4}{15\% \text{ dari } 200.000}
  \kartusoal{5}{(-3) \times (-8)}
  \kartusoal{6}{2^3 + 3^2}
  \kartusoal{7}{\frac{5}{6} - \frac{1}{3}}
  \kartusoal{8}{48 : (-6)}
\end{tikzpicture}
```

Jawaban kedelapan soal itu berturut-turut adalah $5$, $\frac{5}{4}$, $12$, Rp30.000, $24$, $17$, $\frac{1}{2}$, dan $-8$. Saya sengaja memilih soal yang jawabannya bisa dicek dalam hitungan detik, karena kartu ini dipakai untuk pemanasan dan pertukaran cepat, bukan untuk soal cerita yang panjang. Soal cerita tetap saya simpan untuk lembar kerja, tempat murid punya ruang menulis yang lega.

## Jawaban di Balik Kartu, dan Jebakan Cerminnya

Kartu yang baik menurut saya punya jawaban di baliknya, supaya murid bisa memeriksa pekerjaannya sendiri sebelum bertukar. Caranya: cetak halaman soal, balik kertasnya, lalu cetak halaman jawaban pada kertas yang sama. Di sinilah jebakan yang pernah membuat saya mencetak ulang satu bendel kartu. Saat kertas dibalik dari sisi panjangnya, kolom kiri dan kanan bertukar tempat. Jawaban kartu nomor 1 yang di halaman depan berada di kiri atas, di halaman belakang harus dicetak di kanan atas, kalau tidak ia akan menempel di balik kartu nomor 2.

Untungnya perbaikannya sederhana. Untuk halaman jawaban, kolomnya saya cerminkan: kartu ganjil justru diletakkan di kolom kanan dan kartu genap di kolom kiri. Barisnya tetap sama. Satu baris rumus yang diubah, dan kedelapan jawaban mendarat tepat di balik soalnya masing-masing. Sebelum mencetak banyak, saya selalu mencetak satu lembar dulu, memotongnya, dan membalik satu kartu untuk memastikan jawabannya cocok. Satu menit pemeriksaan menghemat satu bendel kertas.

## Dipakai di Kelas, Bukan Disimpan di Laci

Di kelas, aturan mainnya saya buat sederhana. Setiap murid mengambil satu kartu, mengerjakan di buku, memeriksa jawaban di balik kartu, lalu mencari teman yang sudah selesai untuk bertukar. Nomor kartu yang sudah dikerjakan dicatat di pojok buku, supaya tidak ada yang mengerjakan soal yang sama dua kali. Yang cepat tidak menunggu, yang lambat tidak ditinggal, karena setiap orang bergerak dengan temponya sendiri.

Kartu yang sama bisa dipakai berulang kali untuk kelas yang berbeda, jadi saya mencetaknya di kertas yang agak tebal dan menyimpannya dalam amplop per topik. Amplop bilangan bulat, amplop pecahan, amplop pangkat. Ketika suatu pagi saya butuh pemanasan lima belas menit, saya tinggal mengambil amplopnya. Persiapan yang dulu memakan waktu kini selesai sebelum bel berbunyi, dan kelas mendapat latihan yang terasa seperti permainan, padahal isinya tetap matematika yang sama.

> 📎 **Berkas TikZ lengkap:** [kartu-latihan-siap-potong.tex](tex/kartu-latihan-siap-potong.tex) — dokumen siap kompilasi (butuh paket `tikz`). Silakan ganti angka-angkanya untuk dokumen Anda sendiri.
