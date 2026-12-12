---
title: "Faktorisasi Kuadrat dengan Algebra Tiles: Persegi yang Hilang di Sudut"
date: 2026-12-02T20:30:00+07:00
draft: false
authors: ["Gunanto"]
description: "Ketika siswa mengalami faktorisasi x² + 5x + 6 sebagai permainan melengkapi persegi panjang, bukan hafalan rumus. Ditambah cara menggambar algebra tiles yang jujur dengan TikZ."
featuredImage: "featured-image.webp"
tags: ["tikz", "aljabar", "faktorisasi", "media-pembelajaran"]
categories: ["Matematika"]
math:
  enable: true
---

Di kelas VIII semester lalu, saya menulis $x^2 + 5x + 6$ di papan dan bertanya: "Kalau ini dipecah jadi perkalian dua bentuk aljabar, isinya apa?" Jawaban yang muncul pertama bukan jawaban matematika, tapi keluhan: "Pak, ini nggak ada rumusnya di buku, ya?" Seolah faktorisasi itu resep yang harus dihafal, bukan sesuatu yang bisa dilihat.

Padahal kalau kita pikirkan, faktorisasi itu sebenarnya soal persegi panjang. $x^2 + 5x + 6$ adalah luas. Pertanyaannya cuma satu: persegi panjang berukuran berapa yang luasnya segitu?

<!--more-->

## Ubin yang Menyusun Persegi Panjang

Alat yang saya pakai namanya algebra tiles — ubin-ubin aljabar. Ada tiga jenis: ubin persegi besar untuk $x^2$, ubin persegi panjang untuk $x$, dan ubin persegi kecil untuk $1$. Ketiganya punya lebar yang cocok: ubin $x$ lebarnya sama dengan sisi ubin $x^2$, dan ubin $1$ sisi lebarnya sama dengan lebar pendek ubin $x$. Konsistensi ukuran inilah yang membuat semuanya bisa disusun jadi satu bangun utuh.

Untuk $x^2 + 5x + 6$, siswa mendapat satu ubin besar, lima ubin $x$, dan enam ubin kecil. Tugasnya: susun jadi persegi panjang tanpa sisa, tanpa bolong.

![Ubin-ubin $x^2 + 5x + 6$ tersusun menjadi persegi panjang berukuran $(x+3)$ kali $(x+2)$](tiles-diagram.png)

Gambar di atas adalah susunan yang biasanya mereka temukan: ubin besar di pojok kiri bawah, ubin-ubin $x$ mengisi sisi kiri dan atas, ubin-ubin kecil menutup pojok kanan atas. Setelah tersusun, tinggal dibaca: panjangnya $x + 3$, lebarnya $x + 2$. Maka

$$x^2 + 5x + 6 = (x+3)(x+2)$$

Tidak ada trik. Tidak ada "cari dua angka yang dikali 6 dan dijumlah 5". Yang ada hanya pertanyaan geometris: dua bilangan itu adalah panjang dan lebar, dan ubin-ubin kecil itu memang harus terbagi $3 \times 2$ supaya pojoknya nutup.

## Persegi yang Hilang di Sudut

Bagian yang paling saya suka justru kesalahan susun. Ada kelompok yang menaruh ubin $x$ di posisi yang salah, dan hasilnya bangun yang tidak bisa ditutup rapi — ada celah berbentuk persegi di pojok. Saya tak menegur; saya hanya bertanya, "Ubin mana yang mau dipindah supaya celahnya hilang?"

Celah itu, ditemukan sendiri oleh siswa, adalah pelajaran yang paling melekat. Kalau lima ubin $x$ dibagi tidak tepat — misalnya $2$ di satu sisi dan $3$ di sisi lain dengan susunan berbeda — pojok kanan atas tak pernah jadi persegi $3 \times 2$ yang utuh. Dari situ mereka menemukan sendiri kenapa angka 6 harus dipecah menjadi 3 dan 2, bukan 6 dan 1. Bukan karena guru bilang begitu, tapi karena gambarnya yang menolak.

Ini juga menjelaskan kasus khusus yang sering membingungkan: $x^2 + 4x + 4$. Susun ubinnya, dan ternyata celahnya tepat satu ubin kecil di pojok. Tambahkan ubin itu, dan bangunnya jadi persegi $(x+2)^2$. Istilah "melengkapi kuadrat sempurna" yang di SMP kelas IX biasanya datang sebagai prosedur, di sini terjadi secara harfiah: kita benar-benar melengkapi persegi yang hilang di sudut.

## Menggambar Ubin dengan TikZ

Media seperti ini kalau hanya dibawa sebagai kertas karton akan cepat hilang di lemari. Saya lebih suka memasangnya di materi digital, dan tentu saja saya gambar dengan TikZ. Prinsipnya sederhana: semua ubin itu persegi panjang, jadi yang dikelola hanyalah koordinat.

Ubin $x^2$ adalah persegi $(0,0)$ sampai $(2,2)$. Ubin $x$ di atasnya adalah persegi panjang selebar $1$, setinggi $2$ — panjang pendeknya menempel pada sisi ubin besar. Ubin $1$ ukurannya $1 \times 1$. Inti kode TikZ-nya kira-kira begini:

```latex
\fill[x2c, draw=white, thick] (0,0) rectangle (2,2);          % ubin x^2
\fill[xc,  draw=white, thick] (2,0) rectangle (3,2);          % ubin x, atas
\fill[uc,  draw=white, thick] (2,2) rectangle (3,3);          % ubin 1, pojok
```

Yang penting dijaga cuma satu hal: konsistensi skala. Kalau ubin $x$ digambar lebih pendek dari dua ubin $1$ yang ia sentuh, gambar itu berbohong — dan siswa yang teliti akan langsung curiga. Saya pernah membuat kesalahan seperti ini di gambar soal lama, dan sejak itu saya selalu cek: jumlah lebar ubin-ubin di atas harus sama persis dengan jumlah lebar ubin-ubin di bawah.

Label dimensi di bawah dan di kiri gambar ($x$, $3$ di bawah; $x$, $2$ di kiri) dibuat dengan panah dua arah, supaya siswa membaca ukuran sekaligus membaca faktornya. Gambar yang sama yang menjelaskan luas juga menjelaskan jawabannya — tidak perlu dua ilustrasi berbeda.

> 📎 **Berkas TikZ lengkap:** [algebra-tiles-faktorisasi.tex](tex/algebra-tiles-faktorisasi.tex) — siap kompilasi (butuh paket `tikz`).

## Dari Ubin ke Kertas Ber garis

Yang menarik, setelah dua kali pertemuan bermain ubin, siswa mulai bisa "melihat" ubin yang tidak ada. Saya tulis $x^2 + 7x + 10$ tanpa gambar, dan beberapa anak langsung berkomentar: "Sepuluhnya dibagi dua kali lima, Pak, soalnya tujuh harus pas." Mereka tidak lagi menyebutnya rumus — mereka menyebutnya celah yang harus ditutup.

Apakah semua siswa sampai ke situ? Tidak. Ada yang tetap lebih nyaman dengan daftar pasangan faktor, dan itu tidak apa-apa. Algebra tiles bukan pengganti prosedur, melainkan jembatan: agar saat prosedur dipakai, siswa tahu bahwa di balik simbol-simbol itu ada persegi panjang yang bisa disusun, dicocokkan, dan kadang punya satu ubin kecil yang hilang di pojok — menunggu ditemukan.

Dan jujur saja, saya sendiri jadi menyukai faktorisasi setelah mengajarnya lewat ubin. Bertahun-tahun saya menganggapnya bagian membosankan di awal bab. Ternyata yang membosankan bukan materinya, melainkan cara saya dulu memperkenalkannya: sebagai resep, bukan sebagai bangun.
