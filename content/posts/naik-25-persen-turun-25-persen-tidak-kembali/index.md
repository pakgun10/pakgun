---
weight: 1
title: "Naik 25 Persen, Turun 25 Persen, Kok Tidak Kembali? Persen yang Berurutan"
date: 2026-12-28T05:40:00+07:00
draft: false
authors: ["Gunanto"]
description: "Harga Rp200.000 naik 25% lalu turun 25% ternyata berakhir di Rp187.500, bukan kembali ke harga awal. Artikel Senin elemen Bilangan ini menelusuri kenapa persen yang berurutan tidak bisa dijumlahkan begitu saja, dan berapa persen penurunan yang sungguh mengembalikan harga semula."
featuredImage: "featured-image.webp"
tags: ["Persen", "Bilangan", "Literasi Finansial", "Aritmetika Sosial", "Kelas VII"]
categories: ["Matematika"]

math:
  enable: true
---

Bayangkan Pak Guru menulis di papan sebuah cerita toko: sepasang sepatu harganya Rp200.000. Menjelang musim liburan, harganya naik 25%. Sebulan kemudian toko mengadakan obral, harganya turun 25%. "Berapa harga sepatu itu sekarang?" Hampir seluruh kelas menjawab serempak: "Rp200.000, Pak. Naik 25, turun 25, ya kembali." Jawaban itu terdengar rapi, simetris, dan — sayangnya — salah. Harga akhirnya Rp187.500, lebih murah Rp12.500 dari harga semula. Ke mana perginya selisih itu?

<!--more-->

Artikel Senin ini masuk elemen Bilangan, dan persen adalah salah satu materi esensial Fase D yang paling sering dipakai di luar kelas: diskon, kenaikan harga, bunga, untung-rugi. Justru karena terasa akrab, persen menyimpan jebakan yang halus. Jebakannya satu kalimat: **persen selalu persen dari sesuatu, dan "sesuatu" itu berubah di tengah jalan.**

## Dua kali 25% yang tidak sama besar

Mari kita hitung pelan-pelan, langkah demi langkah, tanpa melompat.

Langkah pertama, harga naik 25%. Naik 25% dari Rp200.000 berarti tambahannya

$$25\% \times \text{Rp}200.000 = \text{Rp}50.000,$$

sehingga harga baru menjadi Rp200.000 + Rp50.000 = **Rp250.000**.

Langkah kedua, harga turun 25%. Tetapi sekarang yang menjadi acuan bukan lagi Rp200.000, melainkan harga yang sedang berlaku: Rp250.000. Turun 25% dari Rp250.000 berarti potongannya

$$25\% \times \text{Rp}250.000 = \text{Rp}62.500,$$

sehingga harga akhir menjadi Rp250.000 − Rp62.500 = **Rp187.500**.

Di situlah letak ceritanya. Kenaikannya Rp50.000, penurunannya Rp62.500. Persentasenya sama-sama 25%, tetapi nominalnya berbeda, karena 25% yang pertama dihitung dari bilangan yang lebih kecil, sedangkan 25% yang kedua dihitung dari bilangan yang lebih besar. Persen bukan satuan tetap seperti rupiah; ia adalah perbandingan terhadap nilai yang sedang dihadapi.

![Diagram batang harga awal Rp200 ribu, naik menjadi Rp250 ribu, lalu turun menjadi Rp187,5 ribu, di bawah garis harga awal](diagram-naik-turun-persen.png)

Perhatikan batang ketiga pada diagram: tingginya berhenti di bawah garis putus-putus harga awal. Selisihnya memang tidak besar — Rp12.500 dari Rp200.000, atau 6,25% — tetapi cukup untuk menunjukkan bahwa "naik lalu turun dengan persen yang sama" tidak pernah mengembalikan keadaan semula. Selalu berakhir lebih rendah.

## Cara pandang yang lebih kokoh: faktor pengali

Ada cara menulis perubahan persen yang membuat jebakan ini terlihat jelas sejak awal, yaitu **faktor pengali**. Naik 25% artinya harga dikali $1 + 0{,}25 = 1{,}25$. Turun 25% artinya harga dikali $1 - 0{,}25 = 0{,}75$. Dua langkah berurutan berarti dua perkalian berurutan:

$$\text{Rp}200.000 \times 1{,}25 \times 0{,}75 = \text{Rp}200.000 \times 0{,}9375 = \text{Rp}187.500.$$

Faktor gabungannya $0{,}9375$, bukan $1$. Kalau harga sungguh kembali ke semula, faktor gabungannya harus tepat $1$. Di sini $1{,}25 \times 0{,}75 = 0{,}9375 < 1$, jadi harga akhir pasti di bawah harga awal — tanpa perlu menghitung nominalnya pun kita sudah tahu arahnya.

Cara pandang ini juga menjelaskan mengapa persen berurutan tidak boleh dijumlahkan atau dikurangkan. Menjumlahkan persen hanya masuk akal bila semua persen itu dihitung dari acuan yang sama. Begitu acuannya bergeser, yang berlaku adalah perkalian faktor, bukan penjumlahan persen. Ini pelajaran yang sama dengan diskon bertingkat "50% + 20%" di etalase toko: yang benar bukan diskon 70%, melainkan dikali $0{,}50$ lalu dikali $0{,}80$, hasilnya membayar 40% dari harga awal — diskon totalnya 60%.

## Semakin besar persennya, semakin jauh melesetnya

Coba persen yang lain, mulai dari 100 supaya mudah dibaca:

| Naik lalu turun | Faktor gabungan | Berakhir di |
|---|---|---|
| 10% lalu 10% | $1{,}10 \times 0{,}90 = 0{,}99$ | 99 |
| 20% lalu 20% | $1{,}20 \times 0{,}80 = 0{,}96$ | 96 |
| 25% lalu 25% | $1{,}25 \times 0{,}75 = 0{,}9375$ | 93,75 |
| 50% lalu 50% | $1{,}50 \times 0{,}50 = 0{,}75$ | 75 |

Polanya teratur: naik $p\%$ lalu turun $p\%$ menghasilkan faktor $1 - \left(\frac{p}{100}\right)^2$. Untuk $p = 25$, kekurangannya $\left(\frac{1}{4}\right)^2 = \frac{1}{16} = 6{,}25\%$, persis seperti selisih Rp12.500 tadi. Untuk $p = 50$, kekurangannya seperempat dari harga awal — jauh dari kata "kembali". Murid yang menemukan pola ini sendiri biasanya berhenti menganggap persen sebagai bilangan yang bisa ditambah-kurang seenaknya.

## Lalu turun berapa persen supaya sungguh kembali?

Pertanyaan penutup yang bagus untuk kelas: harga sudah naik dari Rp200.000 menjadi Rp250.000. Turun berapa persen agar kembali tepat ke Rp200.000? Potongan yang dibutuhkan Rp50.000, dan potongan itu dihitung dari Rp250.000:

$$\frac{\text{Rp}50.000}{\text{Rp}250.000} = 0{,}20 = 20\%.$$

Jadi cukup turun 20%, bukan 25%. Kenaikan 25% "dibatalkan" oleh penurunan 20% — pasangan yang tidak simetris, dan ketidaksimetrisan itu wajar karena acuannya berbeda. Dengan faktor pengali pun terlihat: $1{,}25 \times 0{,}80 = 1{,}00$, tepat kembali.

Ini bukan sekadar soal ulangan. Toko yang menaikkan harga dulu sebelum mengumumkan diskon besar sedang memanfaatkan persis mekanisme ini, dan pembeli yang paham faktor pengali tidak mudah terkesan angka persen di spanduk. Di situlah literasi finansial bertemu bilangan rasional: persen adalah pecahan yang menyamar, dan menyamarnya rapi sekali. Tugas kita di kelas adalah mengajarkan murid bertanya satu hal setiap kali melihat tanda %: "Persen dari apa?"
