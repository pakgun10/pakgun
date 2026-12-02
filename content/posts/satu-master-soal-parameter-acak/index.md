---
title: "Satu Master Soal, Sepuluh Versi: Parameter Acak Soal dengan LaTeX"
date: 2026-12-01T20:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Mengganti angka soal tiap kali mencetak ternyata bisa diotomasi dengan LaTeX: satu berkas master, parameter yang bisa diganti, dan sepuluh lembar ujian yang tidak saling menyontek."
featuredImage: "featured-image.webp"
tags: ["LaTeX", "asesmen", "otomasi", "bank soal"]
categories: ["LaTeX"]

math:
  enable: true
---

Ada satu momen yang setiap guru penyusun soal pasti pernah mengalaminya. Ulangan susulan hari Kamis, dan saya masih mengetik ulang soal Kemarin dari nol: angka yang sama persis, cuma diubah sedikit supaya tidak identik. Jam menunjukkan hampir sebelas malam, dan yang membuat kesal bukan lelahnya mengetik, tapi rasa bahwa pekerjaan ini seharusnya tidak sesulit ini. Soalnya sudah ada. Yang saya butuhkan hanyalah versi barunya.

<!--more-->

Malam itu, setelah lembar susulan beres, saya buka berkas LaTeX-nya dan memperhatikan sesuatu yang selama ini saya lewatkan: struktur soal itu tetap, yang berubah hanya angka-angkanya. Panjang taman, harga buku, kecepatan sepeda. Kalau angka-angka itu bisa "dilepas" dari badan soal, berarti satu berkas soal bisa melayani banyak lembar ujian. Dari situ saya mulai membiasakan diri menulis apa yang saya sebut **master soal**: satu berkas LaTeX yang angka-angkanya tidak ditulis langsung, melainkan dititipkan ke variabel.

![Alur sederhana: satu berkas master, nilai diisi otomatis, hasilnya lembar-lembar berbeda](alur-parameter.png)

## Memisahkan angka dari kalimat

Langkah pertamanya sederhana dan tidak butuh paket tambahan apa pun. Saya hanya memakai perintah `\newcommand` untuk menampung angka di bagian atas berkas, lalu badan soal memanggil nama variabelnya:

```latex
\newcommand{\panjang}{12}
\newcommand{\lebar}{8}

Sebuah taman berbentuk persegi panjang
dengan panjang $\panjang$ m dan lebar $\lebar$ m.
Tentukan luas taman tersebut.
```

Kalimat soal tidak pernah berubah. Ketika saya ingin versi baru, saya cukup mengubah dua baris di atas dan menyusun ulang. Tidak ada lagi angka yang tertinggal di badan kalimat — penyakit lama saya, ketika saya mengganti "panjang" di satu tempat tapi lupa di tempat lain, dan soal jadi tidak konsisten. Dengan variabel, kegagalan seperti itu hilang secara struktural, bukan karena saya jadi lebih teliti.

Tahap berikutnya sedikit lebih maju: mengganti angka secara otomatis. Paket `xfp` menyediakan evaluasi ekspresi — termasuk bilangan acak — lewat perintah `\FPeval`. Dengan itu, saya bisa menitipkan rentang nilai, bukan angka pasti:

```latex
\usepackage{xfp}

% nilai lahir acak dalam rentang yang saya tentukan
\FPeval{\panjang}{randint(8,15)}
\FPeval{\lebar}{randint(4,7)}
```

Setiap kali berkas dikompilasi, $\panjang$ dan $\lebar$ lahir dengan nilai baru. Satu master soal, banyak wajah. Kalau saya ingin hasil yang bisa diulang persis, saya ganti saja dua baris itu dengan angka tetap — master soal yang sama tetap bekerja untuk kedua keperluan.

![Satu soal master, tiga lembar ujian — angkanya berbeda, strukturnya sama](tiga-versi.png)

## Yang saya perhatikan saat angka boleh berubah

Hal pertama yang saya sadari: tidak semua angka boleh diacak semaunya. Pernah sekali saya membiarkan pilihan acak menghasilkan lebar yang lebih besar dari panjang — tidak salah secara matematika, tapi lucu dibaca. Di soal lain, acak menghasilkan pembagian yang tidak habis, padahal saya memang sengaja menginginkan hasil bulat untuk siswa yang sedang latihan dasar. Jadi rentang acak harus dirancang, bukan dilepas. Kadang saya batasi rentangnya, kadang saya pilih dulu dari daftar pasangan nilai yang sudah saya periksa.

Kedua, ada soal yang strukturnya memang tidak boleh diganti angkanya. Soal tentang data yang disajikan dalam diagram, misalnya — angkanya terikat pada diagram di lembar itu. Aturan pribadi saya sekarang: parameter acak hanya untuk soal yang kalimat dan perhitungannya berdiri sendiri tanpa gambar. Kalau ada gambar, gambar itu ikut berubah atau soalnya tidak diacak.

Ketiga, dan ini yang paling sering saya remehkan dulu: kunci jawaban juga harus ikut parameter. Kalau soal acak tapi kunci jawaban ditulis manual, itu bom waktu. Untungnya di LaTeX ini bisa diselesaikan dengan hitungan yang sama:

```latex
\FPeval{\luas}{clip(\panjang*\lebar)}
```

Kunci jawaban dihitung dari variabel yang sama, jadi tidak pernah meleset. Sekali lagi, kejujuran lembar soal dijaga oleh struktur, bukan oleh kewaspadaan saya jam sebelas malam.

## Sepuluh lembar dalam satu kompilasi

Untuk ulangan kelas yang lebih besar, saya naik satu tingkat lagi: perulangan sederhana dengan paket `multido` memungkinkan satu kompilasi menghasilkan banyak lembar sekaligus. Kompilasi sekali, keluar sepuluh versi ulangan, masing-masing dengan angka berbeda, dan di halaman terakhir — yang dicetak terpisah — kunci jawaban setiap versi. Waktu penyusunan yang dulu makan satu malam sekarang selesai dalam hitungan menit, dan sisa waktu itu justru saya pakai untuk membaca ulang kalimat soalnya. Bagian yang tidak bisa diotomasi: memastikan soal masih terasa manusiawi dan konteksnya masuk akal untuk anak-anak di Punggur.

Ada satu hal kecil yang saya pelajari dari praktik ini: urutan proses itu penting. Kalau saya mengacak angka dulu lalu menyusun kalimat, pekerjaan terasa berat. Tapi kalau kalimat master selesai dulu — dengan variabel di tempat angka — sisanya tinggal menekan tombol kompilasi. Prinsip yang sama yang saya pegang saat menulis soal manual: selesaikan struktur dulu, isi detailnya kemudian. Bedanya, sekarang "mengisi detail" bisa diserahkan ke mesin.

Dari sisi penilaian, ada manfaat yang tidak langsung terlihat di awal. Sepuluh versi dengan angka berbeda membuat pekerjaan saling menyontek praktis tidak berguna — jawaban teman sebangku tidak akan cocok walau kalimatnya sama persis. Tapi saya tidak mau berhenti di situ. Justru karena angkanya berbeda, yang bisa disalin tinggal *caranya*, dan cara itu memang boleh dipelajari. Yang tidak bisa lagi disalin hanya hasil akhirnya. Menurut saya itu pembagian yang sehat: proses tetap milik bersama, hasil harus dikerjakan sendiri.

Saya juga mulai menyimpan berkas-berkas master ini sebagai bank soal pribadi. Berkasnya kecil, berformat teks, dan bisa disimpan di repositori seperti kode program. Tahun depan kalau mengajar materi yang sama, saya tinggal membuka berkas lama, mengganti konteks kalimatnya kalau perlu, dan mencetak. Bank soal yang dulu berupa tumpukan DOCX dengan angka mati, sekarang menjadi koleksi master yang hidup.

## Batas otomasinya

Tetap ada bagian yang menolak diotomasi, dan saya pikir itu wajar. Menentukan pengecoh untuk soal pilihan ganda, memilih konteks cerita yang dekat dengan keseharian siswa, menimbang tingkat kesulitan — itu pekerjaan guru, dan saya tidak ingin menyerahkannya ke skrip. Parameter acak mengambil alih bagian yang mekanis: mengganti angka, menghitung ulang kunci, mencetak ulang. Bagian yang membutuhkan penilaian tetap di tangan saya.

Kalau ada rekan guru yang belum pernah mencoba, saya sarankan mulai dari versi paling sederhana: satu soal, dua `\newcommand`, satu kali kompilasi ulang. Tidak perlu langsung sepuluh versi. Yang penting adalah kebiasaan memisahkan angka dari kalimat — karena dari kebiasaan kecil itulah, pelan-pelan, tumpukan pekerjaan berulang setiap semester mulai menyusut. Dan malam sebelum ulangan susulan akhirnya bisa dipakai untuk hal lain: tidur, misalnya.
