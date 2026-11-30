---
title: "Lembar Ujian yang Tidak Pernah Bergeser: Mengatur Kertas Soal dengan LaTeX"
date: 2026-11-27T20:30:00+07:00
draft: false
authors: ["Gunanto"]
description: "Cerita dari ruang guru: kenapa penyusunan lembar soal ujian akhirnya pindah ke LaTeX — dua kolom yang rapi, nomor yang tidak melompat, dan kertas yang bisa dipercaya."
featuredImage: "featured-image.webp"
tags: ["LaTeX", "Lembar Soal", "Asesmen", "Ujian"]
categories: ["LaTeX"]

math:
  enable: true
---

Setiap kali ujian tengah semester, di ruang guru pasti ada satu meja yang paling sibuk: meja tempat lembar soal disusun ulang. Kartu soal dipotong, ditempel ke lembar baru, lalu difotokopi. Hasilnya sering menghibur — bukan dalam arti baik. Ada nomor soal yang berpindah tempat, gambar segitiga yang tumpang tindih dengan teks, dan spasi baris yang berubah-ubah di satu lembar yang sama.

<!--more-->

Saya mengalami sendiri. Tahun lalu, satu lembar soal saya susun dari empat potongan kartu. Waktu difotokopi, gambar lingkaran di soal nomor tujuh ikut "bergeser" beberapa milimeter, sampai juringnya menutupi pilihan jawaban C. Para siswa bingung, dan saya hanya bisa tertawa geli sambil memperbaiki lembar itu di malam hari. Sejak kejadian itu saya mulai serius berpindah ke LaTeX untuk menyusun lembar soal.

## Kenapa Bukan Sekadar Word Processor?

Bukan berarti aplikasi pengolah kata buruk. Untuk dokumen harian, saya masih memakainya. Tetapi lembar soal punya tuntutan yang khusus: penomoran soal harus konsisten, pilihan ganda harus rata dengan rapi, dan gambar geometri harus tinggal di tempatnya. Ketika dokumen diperbaiki di komputer lain, semua yang kita atur manual dengan menekan spasi dan enter bisa runtuh.

LaTeX bekerja dengan prinsip lain: kita menulis *struktur*, bukan menata *tampilan*. Kita tidak menyuruh dokumen "ke sini turun dua baris", melainkan "ini sebuah soal, ini pilihannya". Sisanya dibereskan oleh mesin penyusunan. Jadi kalau saya menyisipkan satu soal baru di tengah, nomor-nomor soal setelahnya menyesuaikan sendiri. Tidak ada lagi nomor lima yang tiba-tiba jadi nomor enam tanpa saya sadari.

![Perbandingan cara lama menempel kartu soal dan templat LaTeX satu berkas](ilustrasi-templat.png)

*Kiri: cara lama yang rapuh — kartu soal tempelan yang mudah bergeser. Kanan: templat LaTeX yang strukturnya tetap, berapa kali pun disunting.*

## Paket yang Saya Andalkan

Untuk lembar soal di SMP, saya memakai beberapa paket yang saling melengkapi. Fondasinya sederhana:

```latex
\documentclass[12pt,a4paper]{article}
\usepackage[margin=2cm]{geometry}
\usepackage{multicol}
\usepackage{amsmath}
\usepackage{enumitem}
\usepackage{graphicx}
\usepackage{xcolor}
```

Dua hal yang paling banyak menyelamatkan saya: `multicol` dan `enumitem`. Dengan `multicol`, bagian soal pilihan ganda bisa dibagi dua kolom dengan lebar kolom yang tetap, dan teks mengalir antar kolom secara otomatis. Dengan `enumitem`, daftar pilihan A sampai E bisa saya atur labelnya persis seperti di lembar ujian sekolah, lengkap dengan jarak antar pilihan yang konsisten.

```latex
\begin{enumerate}[label=\textbf{\Alph*.}, itemsep=6pt]
  \item $24$
  \item $26$
  \item $28$
  \item $30$
  \item $32$
\end{enumerate}
```

Nomor soal utama saya beri lingkaran lewat `enumitem` juga:

```latex
\begin{enumerate}[label=\protect\circleddash{\arabic*}]
```

Tapi cara yang paling awet di banyak fotokopian sebenarnya sederhana: label tebal biasa, `label=\textbf{\arabic*.}`. Tinta lingkaran kecil sering hilang saat fotokopi kurang pekat, sedangkan angka tebal hampir selamat di semua mesin.

## Kuncinya: Menyatukan Tampilan dan Materi

Yang saya suka dari LaTeX bukan cuma kerapian hasilnya, tapi soal dan tampilannya hidup di satu berkas. Kalau saya ingin mengubah kertas dari A4 ke F4 (kertas ujian favorit banyak sekolah di sini), saya cukup mengganti satu baris opsi geometri, dan seluruh lembar menyesuaikan diri. Kalau sekolah meminta kop surat, saya menambahkan satu blok di bagian atas tanpa menyentuh isi soal.

Gambar geometri pun jadi bagian dari berkas yang sama. Karena saya sudah terbiasa dengan TikZ dari tulisan-tulisan sebelumnya, gambar bangun datar langsung saya tulis di dalam soalnya:

```latex
\begin{tikzpicture}[scale=0.8]
  \draw (0,0) rectangle (4,3);
  \draw (0,0) -- (4,3);
\end{tikzpicture}
```

Gambar seperti ini tidak bisa bergeser, karena dia memang bagian dari teks. Ini jawaban atas persoalan lingkaran yang menutup pilihan C dulu.

## Draf, Suntingan, dan Rasa "Sudah Beres"

Ada satu perubahan kecil yang saya rasakan paling besar: rasa aman ketika lembar sudah selesai. Dulu, setiap kali lembar difotokopi, saya selalu ikut ke kantor menunggu hasil cetakan pertama dengan sedikit waswas. Sekarang, kalau berkas LaTeX berhasil dikompilasi dan PDF-nya terlihat benar di layar, kecil kemungkinan hasil cetaknya berbeda.

Untuk soal yang butuh perhitungan numerik, saya juga bisa menuliskan langkah kunci di komentar:

```latex
% Kunci: keliling = 2(8+5) = 26 cm
```

Komen tidak ikut tercetak, tetapi menyimpan jejak bagi saya tahun depan — atau bagi rekan sejawat yang mengambil alih lembar soal ini.

## Belajar Memakai Template Sekali, Dipakai Berulang

## Persiapan Satu Sore Menjelang Ujian

Sebentar lagi masuk akhir semester, dan persiapan lembar soal biasanya saya mulai sore hari, setelah pulang sekolah. Buka laptop, salin templat, lalu mulai mengetik soal satu per satu. Yang dulu saya kerjakan sambil berdesir kesal — potong-tempel, geser-geser — sekarang terasa seperti menulis biasa. Kalau ada waktu sisa, saya malah sempat membaca ulang soal nomor tiga dan berpikir, "redaksinya bisa lebih jelas." Itu kemewahan yang dulu tidak pernah saya miliki.

Sekarang saya punya satu templat lembar soal yang menjadi pintu masuk semua ujian: header sekolah, kotak identitas siswa, bagian pilihan ganda dua kolom, dan bagian esai satu kolom. Setiap kali ada ujian, saya tidak lagi menyusun dari nol; saya menyalin templat, mengganti isi soalnya, dan mengompilasi.

Konsekuensinya menarik: pekerjaan yang tadinya terasa seperti "menata dokumen" berubah menjadi "menulis materi". Waktu yang tadinya habis untuk menyamakan spasi kini habis untuk memperbaiki redaksi soal. Bagi saya, itulah yang paling berharga dari perpindahan ke LaTeX — bukan tampilan yang lebih cantik, tapi perhatian yang kembali ke hal yang benar-benar penting: kualitas soalnya.

Masih ada lembar ujian rekan guru yang disusun dengan menempel kartu soal, dan saya tidak pernah menertawakan itu. Tapi kalau ada yang bertanya kenapa lembar soal saya tampak "terlalu rapi" untuk ukuran sekolah, jawabannya sederhana: saya pernah mengalami soal nomor tujuh yang mencuri tempat pilihan C. Sekali cukup.

> 📎 **Berkas LaTeX lengkap:** [tex/mengatur-lembar-soal-ujian-dengan-latex.tex](tex/mengatur-lembar-soal-ujian-dengan-latex.tex) — siap kompilasi (butuh paket `geometry`, `multicol`, `enumitem`, `tikz`).