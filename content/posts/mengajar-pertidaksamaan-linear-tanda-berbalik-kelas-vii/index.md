---
weight: 1
title: "Tandanya Berbalik, Bukan Pindah Ruas: Mengajar Pertidaksamaan Linear di Kelas VII"
date: 2026-12-15T16:03:00+07:00
draft: false
authors: ["Gunanto"]
description: "Pertidaksamaan linear sering terasa seperti persamaan biasa, sampai murid bertemu koefisien negatif dan tandanya harus berbalik. Di kelas saya, timbangan yang miring dan satu angka uji jauh lebih menolong daripada hafalan pindah ruas."
featuredImage: "featured-image.webp"
tags: ["Aljabar", "Pertidaksamaan Linear", "PtLSV", "Kelas VII", "Miskonsepsi"]
categories: ["Matematika"]

math:
  enable: true
---

"Pak, ini sama saja seperti persamaan, kan? Tinggal pindah ruas." Kalimat itu hampir selalu muncul pada pertemuan pertama pertidaksamaan linear satu variabel di kelas VII saya. Dan jujur saja, kalimat itu tidak sepenuhnya salah. Menambah atau mengurangi kedua ruas dengan bilangan yang sama memang berlaku persis seperti pada persamaan. Masalahnya, ada satu langkah yang tidak pernah muncul di persamaan, dan langkah itulah yang menjatuhkan paling banyak murid: ketika kedua ruas dikali atau dibagi bilangan negatif, tanda pertidaksamaannya harus berbalik arah.

Kalau aturan itu hanya saya ucapkan sebagai hafalan, seminggu kemudian separuh kelas lupa. Karena itu saya tidak memulainya dari aturan. Saya memulainya dari timbangan yang miring.

<!--more-->

## Persamaan punya satu jawaban, pertidaksamaan punya banyak

Sebelum masuk ke tanda berbalik, saya pastikan dulu murid merasakan bedanya persamaan dan pertidaksamaan. Persamaan $2x + 3 = 11$ hanya dipenuhi satu nilai, yaitu $x = 4$. Pertidaksamaan $2x + 3 < 11$ dipenuhi banyak nilai: $x = 3$ boleh, $x = 0$ boleh, $x = -10$ juga boleh, asalkan hasilnya kurang dari $11$. Jawabannya bukan satu angka, melainkan sekumpulan angka, dan kumpulan itu paling enak dilihat di garis bilangan.

Di sinilah timbangan membantu. Persamaan itu timbangan yang seimbang: kedua piringan sama tinggi. Pertidaksamaan itu timbangan yang miring: satu sisi lebih berat dari sisi lain. Selama kita menambah beban yang sama ke kedua piringan, sisi yang tadinya lebih berat tetap lebih berat. Kemiringannya tidak berubah arah. Analogi ini membuat langkah tambah dan kurang terasa masuk akal, bukan sekadar "pindah ruas ganti tanda".

Tetapi timbangan punya batas. Ia tidak bisa menjelaskan apa yang terjadi saat kedua ruas dikali bilangan negatif. Untuk itu saya kembali ke angka yang sudah dikenal murid.

## Tiga lebih kecil dari lima, tetapi minus tiga lebih besar dari minus lima

Saya tulis di papan dua pernyataan yang sama-sama benar:

$$3 < 5 \qquad \text{dan} \qquad -3 > -5$$

Lalu saya bertanya: apa hubungan keduanya? Murid biasanya cepat melihat bahwa pernyataan kedua adalah pernyataan pertama yang kedua ruasnya dikali $-1$. Tiga menjadi minus tiga, lima menjadi minus lima, dan tanda "lebih kecil" berubah menjadi "lebih besar". Di garis bilangan alasannya terlihat jelas: $3$ berada di sebelah kiri $5$, tetapi $-3$ berada di sebelah kanan $-5$. Mengalikan dengan bilangan negatif itu seperti mencerminkan garis bilangan terhadap nol; urutan kiri dan kanan bertukar tempat.

Dari satu contoh kecil itu, aturan besarnya terasa wajar: mengalikan atau membagi kedua ruas pertidaksamaan dengan bilangan negatif membalik arah tanda. Bukan karena guru berkata begitu, melainkan karena urutan bilangannya memang bertukar. Saya minta murid menguji sendiri dengan pasangan lain, misalnya $2 < 7$ dikali $-2$ menjadi $-4 > -14$. Setelah mereka menemukan sendiri bahwa tandanya selalu berbalik, aturan itu menempel jauh lebih lama.

## Contoh yang paling sering menjebak

Jebakan klasiknya muncul pada soal seperti ini:

$$-2x < 10$$

Murid yang berpikir seperti persamaan akan membagi kedua ruas dengan $-2$ dan menulis $x < -5$. Padahal pembaginya negatif, jadi tandanya harus berbalik:

$$-2x < 10 \iff x > -5$$

Dua jawaban itu berlawanan arah, dan hanya satu yang benar. Di garis bilangan, $x > -5$ digambar dengan lingkaran kosong di $-5$ dan arsiran ke kanan, sedangkan $x < -5$ arsirannya ke kiri. Lingkaran kosong karena $-5$ sendiri tidak ikut: kalau $x = -5$, ruas kiri menjadi $10$, dan $10 < 10$ itu salah.

Contoh kedua saya buat sedikit lebih panjang supaya murid berlatih memilah langkah mana yang membalik tanda dan mana yang tidak:

$$-3x + 4 \ge 13$$

Mengurangi kedua ruas dengan $4$ tidak membalik apa-apa, diperoleh $-3x \ge 9$. Barulah membagi dengan $-3$ membalik tandanya, sehingga $x \le -3$. Perhatikan lingkaran di garis bilangannya kali ini penuh, karena $x = -3$ memang memenuhi: $-3 \times (-3) + 4 = 13$, dan $13 \ge 13$ itu benar. Bedanya lingkaran kosong dan penuh ini kecil di gambar, tetapi sering menjadi pembeda nilai di ulangan.

## Uji satu angka sebelum percaya

Karena kesalahan tanda berbalik tidak terlihat dari bentuk jawabannya — $x < -5$ tampak sama rapi dengan $x > -5$ — saya biasakan murid menguji satu angka sebelum mengumpulkan pekerjaan. Ambil satu nilai dari daerah jawabanmu, masukkan ke soal asal, dan lihat apakah pernyataannya benar.

Untuk $-2x < 10$ dengan jawaban $x > -5$, ambil $x = 0$: ruas kiri $0$, dan $0 < 10$ benar. Ambil pula nilai di luar jawaban, misalnya $x = -6$: ruas kiri $12$, dan $12 < 10$ salah. Dua pengujian sederhana itu sudah cukup meyakinkan bahwa arah arsirannya benar. Sebaliknya, murid yang menjawab $x < -5$ akan ketahuan oleh uji yang sama: nilai $x = -6$ termasuk jawabannya, tetapi tidak memenuhi soal asal.

Kebiasaan menguji ini saya tekankan lebih keras daripada aturannya sendiri. Aturan bisa lupa, tetapi kebiasaan memeriksa bisa menyelamatkan murid bahkan ketika ia ragu. Ini berlaku bukan hanya untuk pertidaksamaan, melainkan hampir semua soal aljabar yang mereka kerjakan.

## Cara menghindari jebakan sejak awal

Ada satu strategi yang saya tawarkan kepada murid yang masih sering lupa membalik tanda: hindari membagi dengan bilangan negatif sama sekali. Pada contoh $-3x + 4 \ge 13$, pindahkan suku $-3x$ ke ruas kanan dan bilangan ke ruas kiri:

$$4 - 13 \ge 3x \iff -9 \ge 3x \iff -3 \ge x$$

Hasilnya sama, $x \le -3$, tetapi pembaginya positif sehingga tidak ada tanda yang perlu dibalik. Strategi ini bukan jalan pintas untuk menghindari pemahaman — murid tetap harus tahu mengapa tanda berbalik — melainkan pilihan langkah yang lebih aman saat mengerjakan soal di bawah tekanan waktu. Saya sendiri sering memakainya ketika memeriksa kunci jawaban dengan cepat.

Yang penting, murid tidak lagi melihat pertidaksamaan sebagai persamaan yang tandanya diganti. Ia melihat timbangan yang miring, garis bilangan yang tercermin, dan satu angka uji yang menjaga jawabannya tetap jujur. Kalau tiga gambar itu sudah ada di kepala mereka, aturan tanda berbalik tidak perlu dihafalkan lagi. Ia tinggal dibaca dari gambarnya.

Selamat mencoba di kelas Anda. Mulailah dari $3 < 5$ yang dikali $-1$, dan biarkan murid menemukan sendiri mengapa tandanya harus berbalik.
