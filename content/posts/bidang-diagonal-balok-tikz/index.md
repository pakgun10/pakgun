---
title: "Bidang Diagonal Balok: Persegi Panjang yang Menjembatani Alas dan Atap"
date: 2026-12-11T14:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Menggambar bidang diagonal dan diagonal ruang balok dengan TikZ: dari persegi panjang di alas sampai rumus d kuadrat sama p kuadrat plus l kuadrat plus t kuadrat yang tidak lagi diturunkan di papan."
featuredImage: "featured-image.png"
tags: ["Balok", "Diagonal Ruang", "Geometri Ruang", "TikZ"]
categories: ["Matematika"]

math:
  enable: true
---

Ada satu bab di kelas VIII yang setiap tahun selalu berhasil membuat kelas saya terbelah dua: bangun ruang sisi datar. Sebagian murid selesai menghitung volume dan luas permukaan dengan sangat lancar. Tapi begitu saya menulis soal tentang diagonal ruang balok, suasana kelas berubah. Anak-anak yang tadinya percaya diri tiba-tiba terdiam, dan satu per satu tangan terangkat dengan pertanyaan yang sama: "Diagonal ruang itu yang mana, Bu?"

<!--more-->

Tahun lalu saya menjawabnya dengan cara yang biasa: saya gambar balok di papan, tarik garis miring dari sudut depan-bawah ke sudut belakang-atas, lalu tulis rumusnya. $d^2 = p^2 + l^2 + t^2$. Penuh percaya diri. Tapi sore itu, ketika saya menulis artikel ini dan menggambar ulang balok yang sama di TikZ, saya baru sadar betapa kasarnya penjelasan saya dulu. Garis yang saya tarik di papan tidak punya bidang. Ia tampak seperti garis ajaib yang melayang di dalam balok, dan rumusnya tampak seperti mantra yang turun dari langit.

Tahun ini saya mencoba pendekatan yang berbeda, dan justru dari usaha menggambar di TikZ-lah saya menemukan urutan penjelasan yang jauh lebih jujur. Tulisan ini saya tulis untuk mengabadikan pendekatan itu — sekaligus mengakui bahwa yang paling banyak belajar kemarin bukan hanya murid-murid saya, tapi juga saya sendiri.

## Mulai dari yang sudah mereka punya

Murid kelas VIII sebenarnya sudah punya semua bekal untuk memahami diagonal ruang. Mereka hafal Pythagoras. Mereka bisa menghitung diagonal bidang pada persegi panjang — meski mungkin mereka menyebutnya "garis miring persegi panjang", bukan dengan istilah formalnya. Yang hilang bukan pengetahuan, tapi jembatan dari yang lama ke yang baru.

Jadi daripada langsung menunjuk garis AG di dalam balok, saya mulai dari alas. Saya gambar persegi panjang ABCD di papan, tarik diagonal AC, dan tanya: "Berapa panjang garis ini?" Kelas pun ramai mengerjakan. Pythagoras di segitiga ABC menghasilkan:

$$AC^2 = p^2 + l^2$$

Diagonal bidang — itu saja sudah bukan hal baru. Hampir semua kelas bisa menyelesaikannya dalam hitungan menit. Yang membuat mereka bersemangat justru kalimat saya setelahnya: "Nah, sekarang garis ini kita angkat ke dalam balok."

![Dua langkah menemukan diagonal ruang: dari diagonal bidang di alas, lalu Pythagoras sekali lagi dengan tinggi balok](langkah-diagonal-ruang.png)

## Garis yang melayang, bidang yang menahan

Di sinilah masalah sebenarnya berada. Ketika diagonal bidang AC dipindahkan ke dalam balok ABCD.EFGH, murid harus membayangkan segitiga ACG — segitiga yang alasnya diagonal bidang dan tingginya sama dengan tinggi balok. Segitiga ini tidak berdiri di satu sisi balok; ia menembus bagian dalam balok, seperti tirai yang dipasang diagonal di dalam kardus.

Tahun-tahun sebelumnya, saya mengharapkan murid membayangkan segitiga ini hanya dari garis di papan. Sekarang saya tidak berani lagi. Di TikZ, segitiga itu bisa digambar apa adanya: bidang kuning transparan yang membentang dari alas ke atap, menyatu dengan empat titik sudut A, C, G, dan E. Begitu bidangnya terlihat, murid tidak perlu lagi membayangkan — mereka tinggal membaca.

![Balok ABCD.EFGH dengan bidang diagonal ACGE; diagonal ruang AG adalah sisi miring segitiga ACG](bidang-diagonal-balok.png)

Dari gambar itu, langkah berikutnya menjadi hampir otomatis. Segitiga ACG siku-siku di C, karena CG adalah rusuk tegak balok yang berdiri di atas alas. Maka Pythagoras sekali lagi:

$$AG^2 = AC^2 + t^2$$

Dan karena $AC^2 = p^2 + l^2$ dari langkah pertama, murid bisa menyusun sendiri:

$$AG^2 = p^2 + l^2 + t^2$$

Rumus yang dulu saya tuliskan sebagai mantra kini muncul sebagai kesimpulan dari dua kali Pythagoras yang sama-sama sudah mereka kuasai. Bedanya terasa kecil di kertas, tapi di kelas ia besar. Murid yang dulu bertanya "rumus ini dari mana" kini bisa menjawab pertanyaan itu sendiri.

## Yang saya pelajari dari menggambar, bukan dari mengajar

Hal yang paling mengagetkan justru terjadi saat saya menggambar, bukan saat mengajar. Proyeksi balok di TikZ memaksa saya memutuskan garis mana yang tampak dan mana yang tersembunyi. Rusuk-rusuk belakang saya gambar putus-putus, bidang diagonal saya kasih isian transparan supaya kedua sisi balok tetap terbaca. Nah, di titik ini saya menyadari sesuatu yang memalukan: selama bertahun-tahun, gambar balok yang saya tarik buru-buru di papan punya masalah yang sama dan tidak pernah saya sadari — diagonal ruang yang saya gambar tanpa bidang membuat siswa tidak tahu segitiga ACG itu "berdiri" di mana.

Saya juga jadi berpikir ulang tentang urutan penyajian. Buku paket biasanya menaruh rumus diagonal ruang langsung di antara rumus luas permukaan dan volume, sebagai fakta yang sejajar. Padahal strukturnya tidak sejajar: diagonal ruang adalah hasil dua lapis Pythagoras, bukan fakta ketiga yang berdiri sendiri. Ketika urutan itu dijaga — alas dulu, lalu angkat ke atas — rumusnya tidak perlu dihafal. Ia datang sendiri.

Ada juga keuntungan kecil yang tidak saya duga. Karena bidang diagonalnya tergambar jelas, beberapa murid langsung menemukan sendiri bahwa balok punya banyak bidang diagonal — bukan cuma satu. Mereka mulai mencari bidang diagonal yang lain: yang satu di sisi depan-belakang, yang lain melintang dari kiri ke kanan. Diskusi singkat lima menit itu tidak pernah terjadi di kelas-kelas sebelumnya, dan saya yakin itu karena gambar yang jujur membuka pertanyaan yang sebelumnya tidak sempat muncul.

## Melengkapi keluarga balok di blog ini

Artikel-artikel sebelumnya di blog ini sudah membahas balok, jaring-jaringnya, dan jalur terpendek semut di permukaannya. Tulisan ini menutup satu celah yang tersisa: diagonal ruang, konsep yang paling sering saya ajarkan secara terburu-buru justru karena muncul di akhir bab, menjelang ulangan. Kalau Bapak/Ibu guru sedang menyiapkan materi yang sama, saya sarankan mencoba urutan dua langkah di atas. Gambar baloknya bisa dibuat dengan TikZ — berkas lengkapnya saya sertakan di bawah — dan yang terpenting, gambarlah bidangnya, bukan hanya garisnya.

Anak-anak kita tidak kesulitan karena Pythagoras-nya sulit. Mereka kesulitan karena segitiganya tidak terlihat. Begitu bidangnya muncul, sisanya hanya soal membaca dan menghitung dua kali.

> 📎 **Berkas TikZ lengkap:** [bidang-diagonal-balok.tex](tex/bidang-diagonal-balok.tex) — siap kompilasi (butuh paket `tikz`).
