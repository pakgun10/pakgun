---
title: "Penggaris yang Kehilangan Angka Nolnya: Mengajar Mengukur Panjang lewat TikZ"
date: 2026-11-29T15:30:00+07:00
draft: false
authors: ["Gunanto"]
description: "Tepi nol penggaris yang tergerus mengajarkan pelajaran besar tentang mengukur panjang. Bagaimana saya mengangkatnya menjadi diskusi kelas dan menggambarnya dengan TikZ."
featuredImage: "featured-image.webp"
tags: ["pengukuran", "panjang", "TikZ", "media ajar"]
categories: ["Matematika"]
math:
  enable: true
---

Di lemari kelas ada satu kotak berisi penggaris-penggaris cadangan. Sebagian besar masih sehat, tapi hampir semuanya punya kebiasaan yang sama: tepi bagian depannya lusuh, tergerus sedikit, dan angka nolnya sudah tidak terbaca. Anak-anak tidak pernah mempermasalahkan itu. Penggaris dipinjam, dipakai, dikembalikan, dan nol yang pudar itu terus bekerja diam-diam setiap hari.

Kebiasaan itu jadi masalah ketika kami sedang belajar mengukur panjang. Seorang siswa mengukur penghapus di meja dan berteriak bangga: "Tujuh koma dua, Pak!" Saya datangi, dan penghapus itu memang ujungnya menempel di garis angka tujuh... yang kebetulan bukan nol, karena tepi depan penggarisnya sudah tergerus sekitar tujuh milimeter. Jadi yang sebenarnya dia baca adalah 7,8 cm dikurangi 0,7 cm — dan penghapus itu hanya 7,1 cm. Selisihnya kecil, tapi konsepnya besar.

<!--more-->

## Miskonsepsi yang Bersembunyi di Tepi Penggaris

Dari pengalaman bertahun-tahun, miskonsepsi paling awal soal pengukuran bukan soal satuan, bukan juga soal pembacaan skala. Miskonsepsi paling awal itu sederhananya: **pengukuran selalu dimulai dari nol**. Anak-anak terbiasa dengan gambar-gambar di buku yang rapi — objek ditempel persis di angka nol, panah menjulur ke angka hasil. Gambar seperti itu memang mudah dibaca, tapi dia diam-diam menanamkan keyakinan bahwa mengukur itu soal "membaca angka tempat ujung objek berhenti."

Bukti miskonsepsi ini muncul di mana-mana. Ada siswa yang mengukur panjang pensil dan membaca hasilnya di angka tempat ujung pensil berhenti, tanpa memeriksa dari mana pensil itu dimulai. Ada yang menggeser-geser penggaris lama karena merasa hasilnya "tidak cocok", padahal yang tidak cocok adalah titik awalnya. Ada juga yang ketika dijahit soal "garis AB pada gambar diukur dari titik 2 sampai titik 9" langsung menjawab 9, bukan 7.

Angka di penggaris bukan panjang. Angka di penggaris adalah **posisi**. Panjang itu selisih antara dua posisi. Rumusnya cuma satu:

$$\text{panjang} = \text{posisi akhir} - \text{posisi awal}$$

Kalau posisi awalnya nol, rumus itu tampak "hilang" — panjang sama dengan posisi akhir. Di situ letak jebakannya: siswa menghafal kasus khusus (mulai dari nol) sebagai aturan umum. Ketika penggaris rusak, atau objek tidak diletakkan dari nol, aturan hafalan itu runtuh dan tidak ada yang menolong.

## Diskusi yang Saya Panggang dari Penggaris Rusak

Setelah kejadian penghapus tujuh koma dua itu, saya tidak langsung mengoreksi. Saya mengambil penggaris yang tepinya tergerus itu, memperlihatkannya ke kelas, dan bertanya: "Penggaris ini masih bisa dipakai untuk mengukur dengan benar, atau harus dibuang?"

Dugaan pertama mereka: dibuang. Penggaris rusak, tidak ada angka nol, berarti tidak berguna. Tapi ketika saya tantang — "coba ukur penghapus ini, saya sudah ukur sendiri dan dapat 7,1 cm" — diskusi mulai hidup. Kelompok yang gigih menemukan jalannya sendiri: karena ujung penghapus ditempel di tepi tergerus (posisi 0,7), dan ujung satunya berhenti di 7,8, maka panjangnya harus dihitung dengan mengurangkan. $7{,}8 - 0{,}7 = 7{,}1$. Cocok.

Yang membuat saya senang bukan jawabannya, tapi kalimat salah satu murid: "Berarti nolnya cuma nama, yang penting selisihnya sama." Itu inti dari semua yang saya mau ajarkan hari itu, diucapkan seorang anak kelas tujuh dengan bahasanya sendiri.

## Menggambar Penggaris yang Jujur dengan TikZ

Setelah diskusi kelas, saya ingin membawa pengalaman itu ke bahan ajar. Masalahnya: gambar penggaris di lembar kerja biasanya digambar asal — garis dengan tick acak, angka yang tidak proporsional. Kalau saya sedang mengajarkan "posisi vs panjang", gambar yang saya pakai harus jujur: jarak antar tick harus konsisten, angka nol harus benar-benar di tepi, dan versi tergerusnya harus tergerus di posisi yang bisa dihitung. TikZ memberi saya kontrol itu.

Diagram yang saya pakai menampilkan dua penggaris: yang atas utuh dari 0 sampai 10 cm, yang bawah kehilangan tepi depannya dan angka nolnya "berpindah" ke posisi 0,7 cm. Objek yang diukur ditempel dari tepi tergerus itu dan berhenti di angka 5,7:

![Dua penggaris: yang atas utuh, yang bawah kehilangan tepi nolnya sehingga panjang harus dihitung dari selisih skala](penggaris-skala-nol.png)

*Gambar: penggaris tergerus membuat nol "berpindah" — panjang objek tetap dihitung dari selisih dua posisi.*

Bagian kode TikZ yang menarik adalah cara saya menggambar tick-nya. Daripada menggambar satu per satu, saya pakai tiga lapis `\foreach`:

```latex
\foreach \cm in {0.1,0.2,...,10.9} {
  \draw[white!60!black] (\cm,0) -- (\cm,0.3);
}
\foreach \cm in {0.5,1.5,...,10.5} {
  \draw[white] (\cm,0) -- (\cm,0.55);
}
\foreach \cm in {1,2,...,9} {
  \draw[white, thick] (\cm,0) -- (\cm,0.8)
    node[above]{\small \pgfmathprintnumber[fixed,precision=0]{\cm}};
}
```

Lapis pertama menggambar tick milimeter yang pendek, lapis kedua tick setengah sentimeter yang sedikit lebih panjang, lapis ketiga tick sentimeter penuh dengan label angkanya. Pola tiga lapis ini yang membuat penggaris terlihat seperti penggaris sungguhan — dan sekaligus jadi bahan diskusi tambahan: siswa bisa melihat bahwa "angka besar" hanya muncul di tick panjang, dan di antaranya ada struktur yang beraturan.

Untuk penggaris yang tergerus, saya menggambar bagian rusaknya sebagai persegi panjang terpisah, lalu menggeser seluruh skala supaya angka nol jatuh tepat di posisi 0,7. Ujung objek ditandai dengan panah dua arah dan label selisihnya:

$$5{,}7 - 0{,}7 = 5 \text{ cm}$$

## Dari Gambar ke Latihan

Diagram ini langsung saya pakai di lembar kerja dengan tiga tingkat soal. Tingkat pertama: mengukur objek yang ditempel dari nol — untuk memastikan semua bisa. Tingkat kedua: objek ditempel dari posisi 2, berhenti di 6,5 — berapa panjangnya? Tingkat ketiga, yang paling seru: "Penggaris Rara tepinya tergerus 0,4 cm. Dia mengukur spidol dan ujungnya berhenti di 14,2. Berapa panjang spidol sebenarnya?"

Soal tingkat ketiga membuat beberapa anak diam cukup lama. Itu tanda baik. Ketika akhirnya ada yang menjawab $14{,}2 - 0{,}4 = 13{,}8$ dan bisa menjelaskan *kenapa* dikurangkan, saya tahu mereka tidak lagi menghafal "baca angka di ujung" — mereka sudah paham bahwa angka di skala itu posisi, dan panjang itu selisih.

Ada satu hal lagi yang saya suka dari aktivitas ini: dia merobek batas antara "materi pengukuran" dan "materi bilangan". Menghitung $5{,}7-0{,}7$ adalah latihan operasi desimal. Menyadari bahwa garis bilangan dan penggaris itu saudara kandung adalah pemahaman yang kelak menolong mereka di materi banyak lain — dari bilangan negatif sampai koordinat.

## Penutup: Alat Rusak yang Justru Mengajar

Saya pernah hampir membuang penggaris-penggaris lusuh itu saat merapikan lemari. Untung tangan saya berhenti. Sekarang beberapa yang paling tergerus justru saya simpan sengaja, diberi tanda, dan jadi alat peraga andalan setiap kali materi pengukuran datang. Penggaris utuh mengajarkan cara membaca skala. Penggaris rusak mengajarkan makna pengukuran itu sendiri — bahwa panjang bukan angka tunggal yang dibaca, melainkan jarak antara dua posisi yang bisa dihitung.

Kalau Bapak/Ibu punya lembar kerja pengukuran yang gambarnya selalu rapi mulai dari nol, mungkin bisa mencoba variasi ini. Gambar penggarisnya sendiri dengan TikZ, gerus tepinya di posisi yang tidak bulat, dan biarkan siswa menemukan sendiri bahwa selisih tidak pernah bohong — di mana pun nolnya bersembunyi.

> 📎 **Berkas TikZ lengkap:** [tikz-penggaris-skala-nol.tex](tex/tikz-penggaris-skala-nol.tex) — siap kompilasi (butuh paket `tikz`).
