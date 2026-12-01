---
title: "Papan Perkalian yang Digambar Jujur: Melihat Pola Ganjil-Genap dengan TikZ"
date: 2026-11-30T19:30:00+07:00
draft: false
authors: ["Gunanto"]
description: "Papan perkalian 10x10 bukan sekadar tabel hafalan. Digambar dengan TikZ, sel hasil ganjil diarsir dan pola simetrinya langsung terlihat."
featuredImage: "featured-image.webp"
tags: ["TikZ", "perkalian", "pola bilangan", "media pembelajaran"]
categories: ["Matematika"]
math:
  enable: true
---
<!--more-->

Rabu lalu saya mengulas perkalian di kelas VII. Sebagian besar anak sudah lancar sampai perkalian 9, tetapi ketika saya tanya, "Coba perhatikan, ada pola menarik di tabel perkalian ini?" jawaban mereka berhenti di "kalau dikali satu, hasilnya sama dengan angkanya, Pak."

Itu benar, tentu saja. Tetapi itu pola yang paling dangkal, dan mereka berhenti di situ karena selama ini papan perkalian yang mereka kenal hanya alat hafalan: baris demi baris, dihafal sampai lancar. Padahal kalau tabel itu diperlakukan sebagai *benda yang dilihat*, bukan hanya dihafal, dia menyimpan banyak pola yang justru menjadi pintu masuk ke konsep-konsep penting: bilangan ganjil dan genap, bilangan prima, simetri perkalian, bahkan kuadrat.

Masalahnya, papan perkalian yang dicetak di buku paket biasanya kecil, seragam, dan tidak mengizinkan kita menandai apa pun. Anak tidak bisa mewarnai sel tertentu di buku paket. Maka saya membuat versi sendiri dengan TikZ: papan 10x10 dengan latar gelap seperti layar, dan semua sel hasil ganjil diarsir kuning.

## Merancang papan yang bisa menunjukkan polanya sendiri

Ide arsirannya sederhana: sebuah bilangan ganjil hanya muncul sebagai hasil perkalian jika *kedua* faktornya ganjil. Kalau salah satu faktor genap, hasilnya pasti genap. Konsekuensinya, di papan perkalian, sel-sel yang diarsir (hasil ganjil) hanya menumpuk di perpotongan baris ganjil dan kolom ganjil.

Kalau kita lihat papan hasil arsirannya, pola itu langsung terlihat seperti papan catur yang tidak rata: kuning muncul berkelompok di perpotongan baris dan kolom ganjil, dan sisanya gelap. Anak bisa *melihat* pernyataan "ganjil kali genap = genap" tanpa saya perlu membuktikannya dulu dengan kata-kata.

Kode TikZ-nya intinya seperti ini:

```latex
\foreach \i in {1,...,10}
  \foreach \j in {1,...,10} {
    \pgfmathtruncatemacro{\hasil}{\i*\j}
    \pgfmathtruncatemacro{\sisa}{mod(\hasil,2)}
    \ifnum\sisa=1
      \fill[Aksen!85] (\j-1,-\i) rectangle ++(0.9,0.9);
      \node[TeksGelap] at (\j-0.5,-\i+0.45) {\hasil};
    \else
      \node[TeksPutih] at (\j-0.5,-\i+0.45) {\hasil};
    \fi
    \draw[Tepi] (\j-1,-\i) rectangle ++(0.9,0.9);
  }
```

Ada tiga hal yang menurut saya penting di kode ini.

*Pertama*, hasil perkalian dihitung dengan `\pgfmathtruncatemacro`, bukan ditulis manual. Kalau angka di papan diketik tangan satu per satu, cepat atau lambat ada yang salah ketik, dan satu angka yang salah di papan perkalian justru menjadi sumber kebingungan baru di kelas. Dengan perhitungan otomatis, papan itu *jujur*: angkanya dijamin benar karena dihitung, bukan ditiru.

*Kedua*, saya memakai `mod(\hasil,2)` untuk memeriksa ganjil-genap. Ini juga bahan diskusi tersendiri di kelas: sisanya pembagian dua itu sendiri adalah definisi ganjil-genap yang lebih dalam daripada "angka belakangnya 1, 3, 5, 7, atau 9".

*Ketiga*, warna teks saya bedakan. Di sel kuning, angka digambar gelap supaya kontras; di sel gelap, angkanya putih. Ini detail kecil, tetapi saya pernah membuat versi awal di mana angka putih duduk di atas arsir kuning muda — hasilnya sebagian angka ganjil nyaris tidak terbaca. Gambar yang tidak terbaca sama saja tidak ada.

![Papan perkalian 10x10 hasil arsiran: sel hasil ganjil berwarna kuning, hasil genap tetap gelap](papan-perkalian.png)

## Apa saja yang bisa dilihat dari papan ini

Di kelas, saya tidak langsung memberi tahu polanya. Saya tampilkannya lewat proyektor, lalu cuma bertanya: "Coba cari sesuatu."

Beberapa hal yang biasanya ditemukan siswa, kurang lebih dalam urutan ini:

Yang paling cepat ketemu adalah simetri. Anak melihat bahwa $3 \times 7$ dan $7 \times 3$ menempati dua sel yang saling mencerminkan terhadap diagonal utama. Ini bisa saya manfaatkan untuk menanamkan sifat komutatif secara visual: berapa pun yang dihitung, baris 3 kolom 7 dan baris 7 kolom 3 pasti berisi angka yang sama. Anak yang selama ini menganggap $3 \times 7$ dan $7 \times 3$ dua hal berbeda yang harus dihafal dua kali melihat sendiri bahwa itu satu kebenaran yang sama, duduk di dua tempat.

Yang kedua adalah jalur kelipatan. Baris 5 semuanya berakhiran 5 atau 0. Baris 9 punya pola angka kembar: 9, 18, 27, 36, 45 — jumlah digitnya selalu 9. Ketika anak menemukan ini sendiri, dia bukan lagi menghafal perkalian 9; dia memegang alat cek mandiri yang membuat hafalannya lebih aman.

Yang ketiga, dan ini favorit saya, adalah diagonal utama: 1, 4, 9, 16, 25, 36, 49, 64, 81, 100. Kuadrat sempurna. Kalau papan ini dihubungkan dengan artikel saya tentang pola bilangan segitiga sebelumnya, diagonal lain-lain di papan ini juga berbisik sesuatu — dan siswa kelas VIII yang sudah belajar barisan bisa mencoba menemukannya sendiri.

Yang paling lambat ketemu tapi paling "wah" adalah pola arsirannya sendiri: sel kuning hanya ada di perpotongan baris ganjil dan kolom ganjil. Dari sini kita bisa lanjut bertanya: dari 100 sel, berapa yang berisi bilangan ganjil? Jawabannya $5 \times 5 = 25$. Pertanyaan sederhana ini sebenarnya sudah menyentuh gagasan menghitung banyaknya kemungkinan berpasangan — fondasi dari materi peluang di kelas VIII.

## Kenapa tidak sekadar cetak dari internet

Sejujurnya, papan perkalian siap cetak beredar banyak di internet. Kenapa repot menulis kode TikZ?

Alasan pertama sudah saya sebut: kejujuran angka. Yang dihitung komputer tidak salah ketik. Alasan kedua adalah *kendali atas penekanan*. Versi internet tidak tahu materi apa yang sedang saya ajarkan. Versi saya sendiri bisa diarahkan: hari ini saya mau soroti ganjil-genap, maka arsirannya mengikuti itu. Minggu depan kalau mau soroti kelipatan 3, saya tinggal mengganti satu baris kondisi: `mod(\hasil,3)` alih-alih `mod(\hasil,2)`. Satu perubahan kecil, papan baru dengan penekanan yang berbeda.

Alasan ketiga lebih personal: setiap kali saya membuat media sendiri, saya terpaksa berpikir lebih dalam tentang materi itu sendiri. Ketika menulis kondisi arsiran ganjil-genap, saya diharuskan memastikan sendiri bahwa "ganjil muncul hanya jika kedua faktor ganjil" memang benar — dan kenapa. Media yang saya buat selalu mengajari saya dulu, sebelum mengajar siswa saya.

## Penutup: papan yang diam tapi bertanya

Ketika papan perkalian ini akhirnya saya tampilkan di kelas, yang paling menggembirakan bukanlah siswa yang paling pintar menemukan semua polanya, melainkan siswa yang biasanya paling diam di bangku belakang. Dia mendongak dan berkata, "Pak, kok yang kuning cuma sedikit?"

Pertanyaan itu adalah pertanyaan matematika yang sah. Dan jawabannya — bahwa bilangan ganjil sebenarnya "langka" di dunia perkalian, karena cukup satu faktor genap untuk membuat semuanya genap — adalah gagasan yang tidak akan sampai ke siswa mana pun lewat tabel hafalan kosong.

Kalau Bapak/Ibu ingin mencobanya di kelas, berkas TikZ lengkapnya siap kompilasi di bawah ini. Silakan ubah kondisi arsirannya sesuai materi yang sedang diajarkan — papan ini memang dibuat untuk diubah.

> 📎 **Berkas TikZ lengkap:** [papan-perkalian.tex](tex/papan-perkalian.tex) — siap kompilasi (butuh paket `tikz`).
