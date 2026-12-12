---
title: "Labirin yang Digambar dengan TikZ: Setiap Lorong Lahir dari Satu Perintah"
date: 2026-12-07T20:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Membuat labirin di kelas ternyata bisa jadi pintu masuk ke konsep koordinat, aturan, dan algoritma. Menggambar labirin dengan TikZ memaksa saya jujur pada setiap dinding."
featuredImage: "featured-image.png"
tags: ["tikz", "koordinat", "algoritma", "media-ajar"]
categories: ["Matematika"]
math:
  enable: true
---

Ada satu jenis lembar kerja yang selalu menghilang dari lemari kelas saya lebih cepat daripada yang lain: lembar labirin. Anak-anak bisa mengabaikan latihan operasi hitung berbentuk tabel, tapi begitu ada labirin di lembar itu, mereka mengerjakan semuanya. Waktu itu saya penasaran. Apa bedanya? Jawabannya sederhana: labirin punya tujuan. Anak itu tidak sedang "menghitung", dia sedang keluar dari labirin, dan hitungannya hanya jadi kunci pintu.

Ide itu lama mengendap di kepala saya sampai suatu sore, ketika saya mencoba hal lain: bagaimana kalau labirinnya tidak saya cari di internet, tapi saya gambar sendiri dengan TikZ? Bukan sekadar meniru labirin dari buku, tapi benar-benar membuatnya dari koordinat. Ternyata gambar yang terlihat sederhana itu menyimpan soal matematika yang jauh lebih menarik daripada yang saya kira.

<!--more-->

## Labirin itu Kisi-Kisi yang Disamarkan

Saya mulai dari pengalaman kelas. Di kelas VII, materi koordinat Cartesius sering terasa hambar: gambar sumbu, plot titik, selesai. Anak-anak bisa melakukannya, tapi tidak ada yang tergugah. Bandingkan dengan saat saya memberi lembar labirin sederhana, di mana setiap lorong hanya terbuka kalau jawaban soalnya benar. Anak yang biasanya menyerah setelah dua soal, malah mengulang pengerjaannya sendiri ketika ternyata dia salah masuk lorong. Kesalahan tidak terasa hukuman; dia terasa teka-teki.

Nah, di sinilah TikZ masuk. Kalau saya bisa menggambar labirin sendiri, saya bisa menyesuaikan isinya persis dengan materi yang sedang diajarkan. Labirin penjumlahan pecahan untuk kelas VII, labirin Pythagoras untuk kelas VIII, labirin peluang untuk kelas IX. Labirin dari internet tidak bisa saya sulap seperti itu; labirin yang saya gambar sendiri bisa.

## Aturan Labirin yang Bisa Dibaca Komputer

Sebelum menyentuh TikZ, saya harus menyerah pada satu hal: labirin yang baik punya aturan yang tegas. Labirin yang saya gambar asal di papan tulis dulu sering bocor — ada dinding yang sengaja saya buat tapi ternyata bisa ditembus dari celah yang tidak saya sadari. Siswa saya yang jeli langsung menemukan jalan pintas. Itu memalukan, tapi juga mengajarkan saya sesuatu: labirin itu objek matematika, bukan coretan.

Cara paling rapi membuat labirin adalah menaruhnya di atas kisi. Bayangkan papan berukuran $8 \times 6$ sel. Setiap sel adalah kotak, dan antar sel yang bertetangga bisa ada dinding atau tidak. Labirin yang baik punya dua sifat:

1. Semua sel bisa dicapai dari sel mana pun (tidak ada daerah terisolasi).
2. Tidak ada lingkaran jalan yang bisa berputar-putar selamanya.

Sifat-sifat ini punya nama di dunia matematika: labirin semacam itu disebut *maze sempurna*, dan strukturnya sama dengan pohon — satu bentuk yang kita kenal dari diagram bagan. Menariknya, jumlah dinding yang harus ada bisa dihitung persis. Untuk papan $8 \times 6$ ada 48 sel, sehingga labirin sempurna harus punya $48 - 1 = 47$ lorong terbuka. Total dinding potensial antar sel ada 82, jadi dinding yang tetap berdiri ada $82 - 47 = 35$ dinding, ditambah dinding keliling di tepi papan.

Angka-angka ini yang membuat saya terenyuh waktu pertama menghitungnya: labirin yang terlihat "asal-usalan" ternyata tunduk pada satu persamaan sederhana, yaitu jumlah lorong selalu sama dengan jumlah sel dikurangi satu. Itu langsung bisa saya jadikan bahan diskusi kelas: kalau ada anak menemukan labirin dengan lorong lebih banyak dari itu, pasti ada bagian yang terputus atau ada lingkaran.

## Mewakili Dinding dengan Koordinat

Di TikZ, saya menyimpan semua dinding sebagai garis di antara koordinat kisi. Setiap dinding vertikal antara dua sel ditulis sebagai garis dari satu titik kisi ke titik kisi di bawahnya, dan dinding horizontal sama, hanya dibalik arahnya. Tidak ada rumus rahasia; cuma koordinat dan garis.

Kuncinya satu: saya tidak menggambar dinding satu per satu dengan menebak. Saya buat dulu daftar dinding di luar kepala — atau jujur saja, dengan bantuan sketsa kasar di kertas buram — lalu menuliskannya sebagai barisan perintah `\draw`. Dinding luar cuma empat sisi, dengan dua celah: satu di kiri bawah sebagai pintu masuk, satu di kanan atas sebagai pintu keluar.

Potongan inti gambarnya kelihatan seperti ini:

```latex
\begin{tikzpicture}[line width=4pt,line cap=rect]
% dinding luar, dengan celah masuk dan keluar
\draw[white] (0,1) -- (0,6);
\draw[white] (0,6) -- (8,6);
\draw[white] (8,0) -- (8,6);
\draw[white] (0,0) -- (8,0);
% dinding dalam vertikal (contoh)
\draw[white] (1,0) -- (1,4);
\draw[white] (2,1) -- (2,6);
% dinding dalam horizontal (contoh)
\draw[white] (0,1) -- (2,1);
\draw[white] (1,2) -- (3,2);
\end{tikzpicture}
```

Sederhana, kan? Tapi di balik kesederhanaan itu ada pekerjaan yang tidak terlihat: memastikan setiap dinding memang harus ada. Kalau satu dinding salah tempat, seluruh labirin bisa jadi punya daerah yang mustahil dimasuki, atau malah bocor.

![Labirin yang digambar dengan TikZ: dinding putih di atas kisi, jalur solusi kuning dari Masuk ke Keluar](labirin-solusi.png)

*Gambar: labirin $8 \times 6$ yang saya gambar dengan TikZ — dinding putih, jalur solusi kuning dari Masuk (kiri bawah) ke Keluar (kanan atas).*

## Satu Pelajaran yang Tidak Dikira Siswa

Ketika saya pertama kali memperlihatkan labirin versi TikZ saya ke kelas, reaksi pertama adalah kekaguman biasa: "Wah, Pak bisa bikin game?" Reaksi kedua lebih menarik: seorang anak bertanya, "Pak, dari mana tahu jalur kuningnya itu jalan yang benar?"

Pertanyaan itu membuka diskusi yang tidak saya rencanakan. Kami berdiskusi soal perbedaan antara *jalan yang tersedia* dan *jalan terpendek*. Di labirin sempurna, hanya ada satu jalan antara dua titik — itu sifat pohon. Jadi kalau jalur kuning saya menghubungkan pintu masuk dan pintu keluar, jalur itu pasti satu-satunya. Anak itu puas, dan saya ikut puas, karena satu gambar labirin jadi pintu masuk ke konsep yang biasanya hanya muncul di bab teori graf.

Untuk kelas yang lebih maju, saya suka menantang mereka dengan pertanyaan kecil: kalau labirinnya tidak sempurna — misalnya saya hapus satu dinding di tengah — apa yang berubah? Jawabannya: muncul lingkaran, artinya sekarang ada lebih dari satu jalan, dan jalur terpendek tidak lagi otomatis sama dengan jalur satu-satunya. Siswa kelas IX yang sudah kenal sistem persamaan biasanya teringat sesuatu: soal yang punya banyak solusi vs soal yang solusinya tunggal. Labirin jadi analogi yang bisa dipegang.

## Rahasia di Balik Gambar yang Rapi

Ada satu hal yang saya pelajari cara yang sulit: gambar labirin yang baik tidak bisa diimprovisasi di layar. Percobaan pertama saya, saya menulis dinding-dinding dengan tebakan dan hasilnya berantakan — ada dinding yang menutup lorong yang seharusnya jalan, ada jalur kuning yang tampak menembus dinding. Sejak itu saya terpaksa lebih disiplin: mendata dinding dulu, memverifikasi bahwa setiap sel terhubung, baru menulis perintah TikZ.

Prosesnya mirip menulis soal. Soal yang baik tidak lahir dari mengetik asal; lahir dari kisi-kisi, draf, dan pemeriksaan. Labirin pun sama. Kalau kita sebagai guru terbiasa menuntut keteraturan dari siswa, kita juga harus bisa mempertanggungjawabkan keteraturan gambar yang kita berikan. TikZ tidak membuat proses ini jadi otomatis, tapi membuat proses ini jadi *terlihat*: setiap dinding punya koordinat, setiap koordinat bisa diperiksa, dan kalau ada yang salah, letak salahnya persis bisa dilacak.

Itu pelajaran yang saya bawa pulang dari sore itu: menggambar labirin dengan TikZ ternyata bukan soal membuat gambar cantik, tapi soal membuat perjanjian yang jujur — antara saya, kisi koordinat, dan anak-anak yang akan menelusuri lorongnya.

> 📎 **Berkas TikZ lengkap:** [labirin-maze-tikz.tex](tex/labirin-maze-tikz.tex) — siap kompilasi (butuh paket `tikz`).
