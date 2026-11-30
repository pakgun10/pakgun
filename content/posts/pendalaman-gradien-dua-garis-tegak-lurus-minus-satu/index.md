---
weight: 1
title: "Mengapa Gradien Dua Garis Tegak Lurus Dikalikan Sama dengan Minus Satu? Pendalaman Gradien Garis Tegak Lurus"
date: 2026-11-28T20:01:00+07:00
draft: false
authors: ["Gunanto"]
description: "Pendalaman gradien garis tegak lurus untuk kelas VIII: segitiga kemiringan yang diputar 90 derajat menjelaskan mengapa m₁ × m₂ = −1, lengkap dengan pengecualian garis mendatar dan tegak serta kegiatan kertas berpetak."
featuredImage: "featured-image.webp"

tags: ["Gradien", "Garis Tegak Lurus", "Pendalaman", "Kelas VIII"]
categories: ["Matematika"]

math:
  enable: true
---

Di kelas VIII, ada satu rumus yang hampir selalu saya tulis di papan tanpa saya jelaskan asal-usulnya: kalau dua garis tegak lurus, gradiennya dikali sama dengan minus satu. Murid mencatat, menghafal, lalu lupa minggu depannya. Saya tidak menyalahkan mereka. Dulu, waktu pertama kali mengajar garis lurus, saya pun hanya menyuruh menghafal. Sampai suatu sore saya menggambar ulang segitiga kemiringan di kertas berpetak dan baru sadar: jawabannya bukan di rumus itu, melainkan di segitiga kecil di bawah garisnya.

<!--more-->

## Gradien itu segitiga kecil

Gradien sebuah garis tidak lain adalah perbandingan naik dan jalan. Ambil garis $y = 2x + 1$. Dari satu titik di garis itu, berjalanlah satu langkah ke kanan, lalu naik dua langkah. Di situlah kita bertemu garis itu lagi. Gerakan naik dua dan jalan satu itu membentuk segitiga siku-siku kecil: alasnya $1$, tingginya $2$. Gradiennya adalah tinggi dibagi alas, $m = \dfrac{2}{1} = 2$.

Saya selalu menggambar segitiga kecil ini di papan sebelum menulis rumus apa pun. Selama murid masih membayangkan gradien sebagai angka di depan $x$, rumus tegak lurus akan terasa seperti aturan yang turun dari langit. Begitu mereka melihat segitiganya, gradien berubah menjadi sesuatu yang bisa dipegang: seberapa curam garis itu naik dalam satu langkah ke kanan.

## Putar segitiganya 90 derajat

Sekarang inilah inti pertanyaannya: garis yang tegak lurus dengan $y = 2x + 1$ itu seperti apa? Tegak lurus berarti membentuk sudut $90$ derajat. Maka segitiga kemiringannya pun ikut berputar $90$ derajat.

Perhatikan apa yang terjadi pada segitiga itu saat diputar. Kaki-kakinya bertukar tempat: alas yang tadinya $1$ menjadi tinggi, dan tinggi yang tadinya $2$ menjadi alas. Jadi segitiga yang baru punya tinggi $1$ dan alas $2$. Tetapi ada satu perubahan lagi yang tidak boleh dilewatkan: arah jalannya berbalik. Setelah diputar, garis yang baru itu tidak lagi naik ke kanan, melainkan turun ke kanan — atau, dengan kata lain, jalan ke kanannya bernilai negatif. Gradien garis yang baru adalah

$$m_2 = \frac{1}{-2} = -\frac{1}{2}.$$

Di sinilah minus satu itu lahir. Gradien pertama $2$, gradien kedua $-\dfrac{1}{2}$, dan hasil kalinya

$$2 \times \left(-\frac{1}{2}\right) = -1.$$

Bukan kebetulan, bukan pula hafalan. Angka $2$ dibalik menjadi $\dfrac{1}{2}$ karena kaki segitiga bertukar tempat, dan tandanya menjadi negatif karena arah jalannya berbalik. Dua kejadian itu — dibalik dan berubah tanda — selalu terjadi bersamaan pada setiap putaran $90$ derajat. Itulah sebabnya hasil kalinya selalu $-1$.

## Uji dengan angka lain

Aturan yang benar harus tahan diuji dengan angka yang berbeda. Ambil garis $y = 3x + 2$. Segitiga kemiringannya naik $3$ dan jalan $1$. Setelah diputar $90$ derajat, kakinya bertukar: naik $1$, jalan $3$, dengan arah berbalik. Gradien garis yang tegak lurus dengannya adalah $-\dfrac{1}{3}$, dan hasil kalinya $3 \times \left(-\dfrac{1}{3}\right) = -1$.

Coba satu lagi, kali ini garis yang turun: $y = -2x + 1$. Gradiennya $-2$. Garis yang tegak lurus dengannya harus punya gradien $\dfrac{1}{2}$, karena $(-2) \times \dfrac{1}{2} = -1$. Perhatikan bahwa di sini yang naik justru menjadi turun dan sebaliknya, tetapi polanya tetap sama: dibalik, lalu berubah tanda. Secara umum, garis dengan gradien $m_1$ selalu tegak lurus dengan garis bergradien $m_2 = -\dfrac{1}{m_1}$, dan karena itulah $m_1 \times m_2 = -1$ untuk setiap garis yang keduanya punya gradien.

## Satu pengecualian yang harus dikatakan jujur

Ada satu pasangan garis tegak lurus yang tidak mengikuti rumus ini, dan saya selalu menyampaikannya di kelas supaya murid tidak mengira rumus ini berlaku tanpa syarat. Garis mendatar punya gradien $0$, sedangkan garis tegak tidak punya gradien sama sekali — pembaginya nol. Keduanya saling tegak lurus: sumbu $x$ dan sumbu $y$ adalah contohnya. Tetapi $0$ dikali sesuatu yang tidak terdefinisi tidak bisa dihitung, jadi rumus $m_1 \times m_2 = -1$ tidak berlaku di sini.

Ini bukan cacat rumus, melainkan batasnya. Rumus itu lahir dari segitiga kemiringan, dan garis tegak tidak punya segitiga kemiringan — tidak ada jalan ke kanan yang bisa diukur. Saya justru senang ada pengecualian seperti ini, karena ia mengajarkan murid bahwa rumus matematika selalu punya syarat, dan syarat itu bagian dari pemahaman, bukan catatan kaki.

## Tiga jebakan yang paling sering saya temukan

Jebakan pertama: membalik tanpa mengganti tanda. Gradien garis pertama $4$, lalu murid menjawab gradien garis tegak lurusnya $\dfrac{1}{4}$. Hasil kalinya $4 \times \dfrac{1}{4} = 1$, bukan $-1$. Membalik saja tidak cukup; tandanya wajib berubah menjadi $-\dfrac{1}{4}$.

Jebakan kedua: mencampuradukkan tegak lurus dengan sejajar. Dua garis sejajar punya gradien yang sama, bukan yang hasil kalinya $-1$. Kalau murid menulis $m_2 = m_1$, itu jawaban untuk garis sejajar, dan garisnya tidak akan pernah bertemu, apalagi tegak lurus.

Jebakan ketiga: tidak memeriksa kembali. Setelah menemukan gradien garis kedua, kalikan dengan gradien garis pertama. Kalau hasilnya bukan $-1$, pasti ada yang keliru di suatu tempat. Pemeriksaan lima detik ini menyelamatkan banyak jawaban di ulangan, dan saya selalu mengingatkan murid untuk melakukannya sebelum menulis persamaan garisnya.

## Kegiatan lima menit di kertas berpetak

Di kelas, saya tidak langsung memberi tahu jawabannya. Saya membagikan kertas berpetak dan meminta murid menggambar garis $y = 2x$, lalu menggambar segitiga kemiringannya: jalan $1$, naik $2$. Kemudian mereka menggunting segitiga itu, memutarnya $90$ derajat, dan menempelkannya kembali di samping garis. Dari segitiga yang sudah diputar itu mereka mengukur sendiri gradien garis yang baru: naik $1$, jalan $-2$, jadi $-\dfrac{1}{2}$. Terakhir mereka mengalikan $2 \times \left(-\dfrac{1}{2}\right)$ dan menemukan $-1$ itu sendiri.

Tidak ada yang perlu dihafal setelah kegiatan itu. Minus satu bukan lagi angka yang saya titipkan di papan, melainkan sesuatu yang mereka lihat sendiri dari segitiga yang mereka putar dengan tangan mereka. Dan besok, kalau ada murid yang bertanya mengapa harus minus satu, saya tidak akan menulis rumusnya dulu. Saya akan menyuruh mereka mengambil kertas berpetak dan memutar segitiganya sekali lagi.
