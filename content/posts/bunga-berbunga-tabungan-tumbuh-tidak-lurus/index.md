---
weight: 1
title: "Bunga yang Berbunga: Mengapa Tabungan Tumbuh Tidak Lurus"
date: 2026-12-14T05:40:00+07:00
draft: false
authors: ["Gunanto"]
description: "Dua tabungan dengan modal dan persen bunga yang sama ternyata berakhir berbeda. Perbedaannya terletak pada satu pertanyaan sederhana: bunga tahun ini dihitung dari modal awal saja, atau dari saldo terakhir? Dari situlah lahir garis lurus bunga tunggal dan lengkungan bunga majemuk."
featuredImage: "featured-image.webp"
tags: ["Bilangan", "Literasi Finansial", "Bunga Tunggal", "Bunga Majemuk", "Aritmetika Sosial", "Kelas VII"]
categories: ["Matematika"]

math:
  enable: true
---

"Pak, kalau bunganya sama-sama sepuluh persen, hasilnya pasti sama, kan?" Pertanyaan itu muncul ketika kami membicarakan tabungan di kelas VII. Kedengarannya masuk akal. Modalnya sama, persennya sama, lamanya sama. Apalagi yang bisa berbeda?

Ternyata ada satu hal kecil yang sering luput dibaca: sepuluh persen *dari apa*? Dari modal awal yang tidak pernah berubah, atau dari saldo terakhir yang sudah ikut membesar? Dua jawaban itu melahirkan dua cara tumbuh yang sangat berbeda. Yang satu berjalan lurus seperti langkah kaki yang tetap. Yang lain melengkung ke atas, makin lama makin curam, karena bunganya ikut berbunga.

<!--more-->

## Dua toples, dua aturan

Supaya angkanya mudah diikuti, kita pakai contoh ilustrasi. Anggap ada modal Rp2.000.000 yang ditabung dengan bunga 10% per tahun. Angka 10% ini sengaja dipilih besar supaya polanya terlihat jelas di papan tulis; bunga tabungan sungguhan umumnya jauh lebih kecil, jadi jangan jadikan contoh ini patokan tawaran bank.

Toples pertama memakai **bunga tunggal**. Setiap tahun, bunga dihitung selalu dari modal awal:

$$10\% \times \text{Rp}2.000.000 = \text{Rp}200.000.$$

Tidak peduli saldo sudah sebesar apa, tambahan tiap tahun tetap Rp200.000. Setelah satu tahun saldonya Rp2.200.000, setelah dua tahun Rp2.400.000, setelah tiga tahun Rp2.600.000. Tambahannya tetap, seperti menaiki tangga dengan anak tangga yang sama tinggi.

Toples kedua memakai **bunga majemuk**. Di sini bunga tahun ini tidak diambil, melainkan ditambahkan ke saldo, lalu tahun berikutnya bunga dihitung dari saldo yang sudah membesar itu.

Tahun pertama sama persis: bunga Rp200.000, saldo menjadi Rp2.200.000. Perbedaan baru muncul di tahun kedua. Bunga tunggal tetap memberi Rp200.000, tetapi bunga majemuk memberi

$$10\% \times \text{Rp}2.200.000 = \text{Rp}220.000,$$

sehingga saldonya menjadi Rp2.420.000. Selisihnya baru Rp20.000. Kecil, nyaris tidak terasa. Di sinilah banyak murid mengira perbedaan kedua cara ini tidak penting. Padahal selisih kecil itulah yang kemudian ikut menghasilkan bunga pada tahun-tahun berikutnya.

## Tabel yang mulai berpisah

Mari kita lanjutkan hitungannya sampai lima tahun.

| Akhir tahun ke- | Bunga tunggal | Bunga majemuk | Selisih |
| ---: | ---: | ---: | ---: |
| 0 | Rp2.000.000 | Rp2.000.000 | Rp0 |
| 1 | Rp2.200.000 | Rp2.200.000 | Rp0 |
| 2 | Rp2.400.000 | Rp2.420.000 | Rp20.000 |
| 3 | Rp2.600.000 | Rp2.662.000 | Rp62.000 |
| 4 | Rp2.800.000 | Rp2.928.200 | Rp128.200 |
| 5 | Rp3.000.000 | Rp3.221.020 | Rp221.020 |

Perhatikan kolom selisih. Ia tidak bertambah dengan jumlah yang tetap. Dari Rp20.000 menjadi Rp62.000, lalu Rp128.200, lalu Rp221.020. Selisihnya sendiri ikut membesar, karena bunga yang kemarin sudah menjadi bagian dari saldo yang menghasilkan bunga hari ini. Inilah yang dimaksud orang ketika berkata "bunga berbunga".

Kalau diteruskan sampai sepuluh tahun, gambarnya makin jelas.

![Diagram saldo tabungan modal Rp2.000.000 dengan bunga 10% per tahun selama sepuluh tahun: bunga tunggal membentuk garis lurus sampai Rp4.000.000, bunga majemuk melengkung ke atas sampai sekitar Rp5.187.485, dengan selisih Rp221.020 pada tahun kelima dan Rp1.187.485 pada tahun kesepuluh](diagram-bunga-tunggal-majemuk.png)

Setelah sepuluh tahun, bunga tunggal menghasilkan saldo Rp4.000.000. Bunga majemuk menghasilkan Rp5.187.485 (dibulatkan ke rupiah terdekat). Selisihnya Rp1.187.485, lebih dari separuh modal awal, padahal persen bunganya tidak pernah berubah. Yang berubah hanyalah alas tempat persen itu berpijak.

## Rumusnya dibaca, bukan dihafal

Kedua pola itu bisa ditulis ringkas. Jika modal awal kita sebut $M$, bunga per tahun $p$ (dalam bentuk desimal, jadi 10% ditulis 0,10), dan lama menabung $n$ tahun, maka saldo bunga tunggal adalah

$$M(1 + pn),$$

sedangkan saldo bunga majemuk adalah

$$M(1 + p)^n.$$

Coba baca kedua rumus itu pelan-pelan. Pada bunga tunggal, yang dikalikan dengan $n$ adalah $p$ saja: setiap tahun menambah potongan yang sama besar, yaitu $p$ kali modal awal. Pada bunga majemuk, yang dipangkatkan adalah $(1+p)$: setiap tahun seluruh saldo dikalikan 1,10, alias saldo lama ditambah sepuluh persen dari dirinya sendiri. Tanda pangkat pada rumus kedua itulah sumber lengkungannya. Garis lurus lahir dari penjumlahan yang berulang; lengkungan lahir dari perkalian yang berulang.

Ini juga alasan mengapa waktu begitu menentukan dalam urusan tabungan. Pada tahun-tahun awal, kedua garis di diagram hampir menempel. Keajaiban bunga majemuk bukan terletak pada besarnya tambahan di awal, melainkan pada kesabarannya: ia butuh tahun-tahun pertama yang tampak membosankan sebelum lengkungannya benar-benar terasa.

## Sisi lain yang perlu diwaspadai

Mekanisme yang sama bekerja terbalik pada utang. Jika seseorang berutang dan bunganya dihitung majemuk sementara ia tidak membayar apa pun, utangnya melengkung ke atas dengan cara yang persis sama. Bunga berbunga adalah kawan baik penabung yang sabar, tetapi lawan yang berat bagi peminjam yang menunda.

Karena itu, membaca tawaran keuangan tidak cukup hanya melihat persennya. Tanyakan juga: bunga dihitung dari apa, seberapa sering ditambahkan ke saldo, apakah ada biaya administrasi, pajak, atau denda, dan berapa lama uang itu benar-benar dibiarkan bekerja. Di dunia nyata, saldo juga dipengaruhi hal-hal di luar rumus, termasuk kenaikan harga barang yang membuat nilai uang terasa menyusut. Rumus memberi kita kerangka berpikir; kehati-hatian membaca ketentuannya tetap pekerjaan kita.

## Coba hitung sendiri

Modal Rp1.000.000 ditabung dengan bunga 5% per tahun selama tiga tahun. Berapa saldo akhirnya dengan bunga tunggal, dan berapa dengan bunga majemuk?

Dengan bunga tunggal, tambahan tiap tahun adalah $5\% \times \text{Rp}1.000.000 = \text{Rp}50.000$, sehingga setelah tiga tahun saldonya Rp1.150.000. Dengan bunga majemuk, saldonya adalah

$$\text{Rp}1.000.000 \times 1{,}05^3 = \text{Rp}1.157.625.$$

Selisihnya hanya Rp7.625. Kecil memang, karena modalnya lebih kecil, persennya lebih kecil, dan waktunya pendek. Justru di situlah pelajarannya: bunga majemuk tidak bekerja seperti sulap yang langsung besar, melainkan seperti tanaman di toples koin pada gambar sampul artikel ini. Awalnya hanya tunas kecil yang nyaris tidak terlihat. Tetapi tunas yang dibiarkan tumbuh, tahun demi tahun, akhirnya menjadi bagian terbesar dari seluruh isinya.

Jadi, lain kali ada yang menawarkan bunga sekian persen, jangan berhenti pada angka persennya. Tanyakan pertanyaan yang membuka seluruh cerita ini: persen dari apa, dan sejak kapan ia mulai berbunga?
