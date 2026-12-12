---
title: "Sempoa di Layar: Menggambar Nilai Tempat dengan TikZ"
date: 2026-12-09T02:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Sempoa yang sudah langka di kelas justru menjadi cara terbaik untuk menjelaskan nilai tempat. Bagaimana saya menggambarnya dengan TikZ agar jujur pada manik dan tiangnya."
featuredImage: "featured-image.png"
tags: ["TikZ", "Nilai Tempat", "Media Pembelajaran"]
categories: ["Matematika"]

math:
  enable: true
---

Minggu lalu saya membawa sempoa ke kelas VII. Bukan sempoa asli — jujur saja, di sekolah kami sempoa itu sudah masuk kategori barang antik. Yang saya bawa adalah gambarnya, digambar di proyektor, hasil kerja TikZ yang saya selesaikan malam sebelumnya. Ada empat tiang, manik-manik putih, dan empat digit: $3075$.

Saat gambar itu muncul di layar, ada satu suara dari belakang: "Pak, itu mainan apa?" Pertanyaan itu sebenarnya jawaban. Sempoa memang bukan lagi mainan yang mereka kenal. Tapi justru karena asing itulah ia bekerja: anak-anak menatapnya dengan perhatian yang tidak pernah saya dapat kalau saya hanya menulis tabel nilai tempat di papan tulis.

<!--more-->

## Masalah Lama yang Saya Panggil Kembali

Nilai tempat adalah salah satu konsep yang paling sering saya anggap "sudah selesai" padahal belum. Di kelas VII, ketika kita mulai bermain dengan bilangan besar, ordo, dan pembulatan, saya selalu menemukan anak-anak yang masih goyah di fondasi ini. Tanda yang paling khas: ketika ditanya berapa nilai angka 7 dalam $3745$, mereka menjawab "tujuh" — atau kadang "tujuh puluh" — padahal seharusnya tujuh ratus.

Masalahnya bukan mereka tidak bisa menghafal urutan satuan-ratusan-puluhan. Mereka hafal. Yang gagal adalah koneksi antara posisi dan nilai. Di tabel nilai tempat, angka $7$ tinggal di kolom "ratusan", tapi kolom itu hanyalah label. Tidak ada yang bergerak. Tidak ada yang menunjukkan bahwa pindah kolom berarti pindah kelipatan.

Sempoa menyelesaikan masalah itu dengan cara yang tidak bisa ditiru tabel. Di sempoa, nilai tempat bukan label — ia adalah tiang. Angka $7$ di tiang ketiga bukan karena kebetulan menempel di sana, tapi karena ada tujuh manik yang benar-benar menggantung di tiang itu, dan tiang itu sendiri punya makna: setiap manik di tiang ini bernilai seratus. Posisi dan nilai menyatu dalam benda yang bisa dilihat, bahkan (kalau sempoa aslinya ada) disentuh.

Karena itu saya ingin menggambar sempoa yang jujur: jumlah manik di tiang harus persis sama dengan digitnya. Kalau saya menulis $3075$, maka tiang ribuan harus berisi tiga manik, tiang ratusan kosong, tiang puluhan berisi tujuh, dan tiang satuan berisi lima. Gambar yang maniknya tidak cocok dengan digitnya adalah gambar yang mengajarkan hal salah — dan sayangnya, banyak ilustrasi sempoa di internet memang begitu, digambar asal penuh supaya terlihat "ramai".

## Menerjemahkan Sempoa ke Bahasa TikZ

Yang saya butuhkan di TikZ sebenarnya sederhana: tiang adalah garis vertikal, manik adalah persegi panjang membulat yang saya tumpuk pada koordinat yang berjarak sama. Kuncinya ada pada perulangan — saya tidak menggambar satu per satu manik, tapi menyuruh TikZ mengulang sesuai digit:

```latex
% tiang ribuan, digit 3
\foreach \y in {0.3,1.0,1.7}
  \fill[manik] (-0.45,\y-0.24) rectangle (0.45,\y+0.24);
```

Daftar `\y` itulah "digit" dalam versi geometri: tiga nilai berarti tiga manik. Ketika saya mengganti bilangan, yang saya ubah hanya daftar posisi manik di tiang yang berubah — satu tiang, satu baris, tanpa menyentuh bagian lain. Struktur ini sehat: kalau ada kesalahan, ia terlokalisasi.

Untuk label nilai tempat, saya taruh di bawah tiang, bukan di atas, supaya tidak berebut ruang dengan digit. Dan di sini TikZ memaksa saya jujur sekali lagi: jarak antartiang harus seragam, karena di sempoa asli tiang-tiang itu memang berjarak sama. Gambar yang tiangnya mepet-mepetan diam-diam mengajarkan bahwa kelipatan itu tidak beraturan.

Hasil lengkapnya ada di gambar ini:

![Bilangan 3075 pada sempoa empat tiang, dan hasil penjumlahannya 4355](pendukung.png)

Sengaja saya buat dua panel. Panel kiri adalah bilangan $3075$ apa adanya. Panel kanan adalah pertanyaan yang saya lempar ke kelas: kalau $3075$ dijumlah $1280$, sempoa ini jadi seperti apa?

## Manik yang Harus "Pindah Tiang"

Bagian inilah yang paling saya nantikan setiap mengajar dengan gambar ini. Menjumlah di tabel nilai tempat terlihat seperti menjumlah kolom: $5+0=5$, $7+8=15$ — dan di sinilah anak-anak menulis "15" di kolom puluhan tanpa merasa ada yang janggal. Tabel menerima apa pun yang ditulisnya.

Sempoa tidak. Di sempoa, lima belas manik di satu tiang itu mustahil — tiang cuma muat sepuluh, bahkan secara semangat saja sudah kacau. Satu-satunya jalan: sepuluh manik di tiang puluhan diganti satu manik di tiang ratusan. Manik benar-benar pindah tiang. Proses menyangga (carry) yang di kertas cuma jadi angka kecil di pojok, di sempoa adalah peristiwa yang terlihat: manik bergerak dari satu tiang ke tiang di sebelahnya.

Di panel kanan gambar, saya menggambar hasilnya: $4355$. Empat manik di ribuan — termasuk satu yang "pindah" dari penjumlahan ratusan. Saya juga menandai panah kecil berlabel "pindah 1" supaya saat menjelaskan saya bisa menunjuk sesuatu, bukan hanya berkata "ingat, ada menyimpannya".

Ketika saya memutar gambar ini di kelas, saya minta murid membaca panel kiri dulu: "berapa manik di tiang kedua?" Nol. "Kalau tiang kedua kosong, bolehkah kita bilang bilangannya tiga ribu tujuh lima?" Mereka tertawa, "tidak, Pak, nolnya hilang!" Dan di titik itu, miskonsepsi klasik — bilangan dengan digit nol di tengah yang sering ditulis $375$ padahal $3075$ — sudah dikalahkan tanpa saya perlu menuliskan satu pun catatan "hati-hati" di papan.

## Kenapa Tidak Langsung Aplikasi Interaktif?

Adil juga kalau pertanyaan ini muncul: saya punya media interaktif, kenapa masih capek-capek menggambar dengan TikZ? Jawaban saya bukan karena saya antiteknologi, tapi karena keduanya bekerja di tempat yang berbeda.

Gambar TikZ itu milik lembar soal dan bahan cetak. Ia ikut ke tempat yang tidak punya proyektor: dicetak di LKPD, ditempel di mading kelas, diphotokopi seadanya dan tetap terbaca jelas. Ia juga masuk ke arsip soal saya, dan tiga tahun lagi kalau saya mengajar materi yang sama, gambarnya tinggal saya panggil tanpa menggambar ulang.

Sempoa asli — kalau suatu hari saya berhasil membelinya — tetap lebih baik dari gambar untuk tahap awal, karena maniknya bisa digeser tangan siswa sendiri. Tapi sempoa asli tidak bisa dijadikan berkas, tidak bisa dijadikan soal, dan tidak bisa dijadikan bahan diskusi di rumah. Gambar TikZ mengambil satu hal penting dari sempoa asli — kesetiaan pada jumlah manik — lalu menambahkan hal yang tidak dimiliki sempoa asli: ia bisa disimpan, dikirim, dan dipakai ulang.

## Yang Saya Catat dari Jam Itu

Pelajaran terbesar dari jam itu sebenarnya bukan tentang sempoa. Ia tentang media yang jujur. Saya semakin yakin bahwa kualitas media matematika tidak diukur dari warnanya yang cerah atau animasinya, tapi dari seberapa setia ia pada struktur matematika yang diwakilinya. Sempoa yang maniknya tidak cocok dengan digitnya, garis bilangan yang jaraknya tidak seragam, diagram lingkaran yang sudutnya tidak sesuai persentase — semuanya adalah media yang tampak membantu padahal diam-diam menggurui dengan salah.

TikZ memaksa saya menggambar dengan benar karena setiap elemen punya koordinat yang harus saya pertanggungjawabkan. Tidak ada ruang untuk "yang penting ada gambarnya". Dan setiap kali saya membayar harga disiplin itu — biasanya dengan malam yang lebih panjang — kelasnya yang menerima hasilnya.

Sempoa mungkin sudah jarang di kelas. Tapi prinsip yang ia ajarkan — bahwa nilai itu tinggal di posisi, dan posisi harus terlihat — tidak pernah usang. Kalau Bapak/Ibu juga kerap menemukan murid yang masih bingung nilai tempat di kelas VII, mungkin patut dicoba: bukan dengan sempoa asli dulu, tapi dengan gambarnya yang jujur. Maniknya boleh di layar, asal hitungannya benar.

> 📎 **Berkas TikZ lengkap:** [sempoa-bilangan-tikz.tex](tex/sempoa-bilangan-tikz.tex) — siap kompilasi (butuh paket `tikz`).
