---
weight: 1
title: "Paling Sedikit Satu Angka Enam: Menghitung Peluang lewat Lawannya"
date: 2027-01-01T05:40:00+07:00
draft: false
authors: ["Gunanto"]
description: "Dua dadu dilempar sekaligus, berapa peluang muncul paling sedikit satu angka enam? Bukan 1/6 + 1/6 = 1/3, karena pasangan (6,6) terhitung dua kali. Artikel Jumat Analisis Data dan Peluang ini menghitungnya lewat kejadian lawannya — tidak ada angka enam sama sekali — dan mendapatkan 11/36, sekitar 30,6%."
featuredImage: "featured-image.webp"
tags: ["Analisis Data dan Peluang", "Peluang", "Kejadian Komplemen", "Ruang Sampel", "Kelas VIII"]
categories: ["Matematika"]

math:
  enable: true
---

"Pak, peluang dapat angka enam dari satu dadu itu $\frac{1}{6}$. Kalau dadunya dua, berarti $\frac{1}{6} + \frac{1}{6} = \frac{1}{3}$, kan?" Pertanyaan seperti itu terdengar sangat masuk akal, dan justru karena itulah ia berbahaya. Pak Guru biasanya tidak langsung membantah. Ia mengambil dua dadu, melemparnya ke meja, lalu bertanya balik: "Kalau kedua dadu sama-sama enam, itu dihitung satu kali atau dua kali?" Kelas terdiam sebentar — dan di situlah pelajaran hari itu benar-benar dimulai.

<!--more-->

Artikel Jumat ini masuk elemen Analisis Data dan Peluang. Di Fase D, murid belajar peluang teoretik sebagai perbandingan banyak hasil yang diinginkan terhadap banyak semua hasil yang mungkin. Soal "paling sedikit satu" adalah tempat yang baik untuk menguji apakah pengertian itu sungguh dipahami, karena cara menghitungnya yang paling rapi justru lewat pintu belakang: hitung lawannya dulu.

## Kenapa penjumlahan itu meleset

Satu dadu punya 6 mata. Dua dadu yang dilempar bersama menghasilkan pasangan berurutan: dadu pertama bisa 1 sampai 6, dan untuk tiap pilihan itu dadu kedua juga bisa 1 sampai 6. Totalnya $6 \times 6 = 36$ pasangan, semuanya sama mungkin. Inilah ruang sampelnya.

Sekarang tandai pasangan yang memuat paling sedikit satu angka enam. Kolom terakhir — dadu kedua enam — berisi 6 pasangan: $(1,6), (2,6), \ldots, (6,6)$. Baris terakhir — dadu pertama enam — juga berisi 6 pasangan: $(6,1), (6,2), \ldots, (6,6)$. Kalau keduanya dijumlahkan begitu saja, kita mendapat $6 + 6 = 12$. Tetapi pasangan $(6,6)$ muncul di kedua daftar. Ia satu hasil, bukan dua. Jadi banyak pasangan yang sebenarnya adalah $12 - 1 = 11$.

![Diagram ruang sampel dua dadu 6 kali 6, dengan 11 sel oranye yang memuat paling sedikit satu angka enam dan pasangan (6,6) dilingkari](diagram-ruang-sampel-dua-dadu.png)

Peluangnya berarti

$$P(\text{paling sedikit satu enam}) = \frac{11}{36} \approx 30{,}6\%.$$

Bandingkan dengan dugaan awal $\frac{1}{3} = \frac{12}{36} \approx 33{,}3\%$. Selisihnya tepat $\frac{1}{36}$ — yaitu peluang pasangan $(6,6)$ yang terhitung dua kali. Kesalahan kecil, tetapi pelajarannya besar: peluang dua kejadian hanya boleh dijumlahkan begitu saja bila keduanya tidak bisa terjadi bersamaan. Di sini "dadu pertama enam" dan "dadu kedua enam" bisa terjadi bersamaan, dan tumpang tindihnya harus dikurangkan.

## Jalan pintas lewat lawannya

Menghitung 11 sel dari gambar itu mudah untuk dua dadu. Tetapi bayangkan dadunya tiga, empat, atau sepuluh. Menggambar ruang sampelnya tidak lagi masuk akal. Di sinilah kejadian lawan — komplemen — menyelamatkan kita.

Lawan dari "paling sedikit satu angka enam" adalah "tidak ada angka enam sama sekali". Kalimat kedua ini jauh lebih ramah dihitung, karena ia menuntut hal yang sama di setiap dadu: mata yang muncul harus 1, 2, 3, 4, atau 5. Untuk satu dadu peluangnya $\frac{5}{6}$. Untuk dua dadu, keduanya harus menghindari enam, jadi peluangnya dikalikan:

$$P(\text{tidak ada enam}) = \frac{5}{6} \times \frac{5}{6} = \frac{25}{36}.$$

Perhatikan gambar di atas: 25 sel biru muda itu memang membentuk persegi $5 \times 5$ di pojok kiri atas. Sekarang ingat bahwa setiap hasil pasti masuk salah satu dari dua kelompok — ada enamnya, atau tidak ada sama sekali — sehingga kedua peluang itu jumlahnya 1. Maka

$$P(\text{paling sedikit satu enam}) = 1 - \frac{25}{36} = \frac{11}{36},$$

persis seperti hasil menghitung sel satu per satu. Rumus umumnya layak ditulis di papan dan dibaca maknanya, bukan sekadar dihafal:

$$P(A) = 1 - P(\text{bukan } A).$$

Bacanya: peluang suatu kejadian terjadi adalah satu dikurangi peluang ia tidak terjadi. Kedengarannya sepele, tetapi ia mengubah soal yang berantakan — "satu enam, atau dua enam, atau tiga enam, ..." — menjadi soal yang rapi: "tidak ada enam sama sekali".

## Tiga lemparan, empat lemparan

Kekuatan cara ini terlihat saat lemparannya bertambah. Peluang paling sedikit satu angka enam dalam tiga lemparan dadu adalah

$$1 - \left(\frac{5}{6}\right)^3 = 1 - \frac{125}{216} = \frac{91}{216} \approx 42{,}1\%.$$

Dugaan naif $3 \times \frac{1}{6} = 50\%$ meleset cukup jauh, karena tumpang tindihnya sekarang lebih banyak: dua enam sekaligus, bahkan tiga enam sekaligus, semuanya ikut terhitung berulang. Tabel berikut menunjukkan polanya:

| Banyak lemparan | Peluang paling sedikit satu enam |
|---|---|
| 1 | $\frac{1}{6} \approx 16{,}7\%$ |
| 2 | $\frac{11}{36} \approx 30{,}6\%$ |
| 3 | $\frac{91}{216} \approx 42{,}1\%$ |
| 4 | $\frac{671}{1296} \approx 51{,}8\%$ |

Ada hal menarik yang bisa didiskusikan di kelas: perlu empat lemparan agar peluang mendapat angka enam melewati setengah. Setiap lemparan tambahan memang menaikkan peluangnya, tetapi kenaikannya makin kecil — dari 16,7% ke 30,6% naik hampir 14 poin, sedangkan dari tiga ke empat lemparan naiknya kurang dari 10 poin. Lemparan baru hanya "menolong" bila semua lemparan sebelumnya gagal, dan kemungkinan itu makin kecil.

Cara yang sama bekerja untuk koin. Peluang paling sedikit satu sisi gambar dalam tiga lemparan koin adalah $1 - \left(\frac{1}{2}\right)^3 = 1 - \frac{1}{8} = \frac{7}{8}$, atau 87,5%. Satu-satunya cara gagal adalah tiga sisi angka berturut-turut, dan itu hanya 1 dari 8 kemungkinan.

## Dari peluang ke frekuensi harapan

Angka $\frac{11}{36}$ juga bisa dibaca sebagai ramalan jangka panjang. Bila dua dadu dilempar 36 kali, kita mengharapkan sekitar $\frac{11}{36} \times 36 = 11$ kali muncul paling sedikit satu angka enam. Bukan jaminan tepat 11 — peluang empiris dari percobaan sungguhan akan berayun di sekitarnya — tetapi itulah patokan yang adil untuk menilai apakah hasil percobaan kelas masuk akal atau ada yang keliru mencatat.

## Coba sendiri

Dua soal pendek untuk memeriksa apakah jalan lewat lawan ini sudah terasa wajar:

1. Dua koin dilempar sekaligus. Berapa peluang muncul paling sedikit satu sisi gambar?
2. Sebuah dadu dilempar dua kali. Berapa peluang muncul paling sedikit satu mata lebih dari 4?

Kuncinya: soal pertama, lawannya adalah dua sisi angka, peluangnya $\frac{1}{2} \times \frac{1}{2} = \frac{1}{4}$, jadi jawabannya $1 - \frac{1}{4} = \frac{3}{4}$. Soal kedua, mata lebih dari 4 berarti 5 atau 6; lawannya adalah mata 1 sampai 4 di kedua lemparan, peluangnya $\frac{4}{6} \times \frac{4}{6} = \frac{4}{9}$, jadi jawabannya $1 - \frac{4}{9} = \frac{5}{9} \approx 55{,}6\%$.

Kalau ada satu kalimat yang dibawa pulang murid dari pelajaran ini, biarlah kalimat ini: setiap kali soal peluang berbunyi "paling sedikit satu", jangan buru-buru menghitung yang diminta — hitung dulu lawannya, yang biasanya jauh lebih sederhana. Matematika sering begitu: jalan memutar yang dipilih dengan sadar justru sampai lebih cepat.
