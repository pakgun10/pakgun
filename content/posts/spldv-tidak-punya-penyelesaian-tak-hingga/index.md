---
weight: 1
title: "Variabelnya Hilang, Bukan Berarti Salah Hitung: SPLDV yang Tidak Punya Penyelesaian dan yang Tak Hingga"
date: 2026-12-29T05:40:00+07:00
draft: false
authors: ["Gunanto"]
description: "Mengeliminasi x+y=5 dan x+y=8 menghasilkan 0=3, sedangkan x+y=5 dan 2x+2y=10 menghasilkan 0=0. Artikel Selasa Aljabar dan Fungsi ini membaca dua hasil aneh itu: yang pertama berarti SPLDV tidak punya penyelesaian, yang kedua berarti penyelesaiannya tak hingga — dan grafik dua garisnya menunjukkan alasannya."
featuredImage: "featured-image.webp"
tags: ["Aljabar dan Fungsi", "SPLDV", "Persamaan Linear", "Grafik Garis", "Kelas VIII"]
categories: ["Matematika"]

math:
  enable: true
---

"Pak, variabelnya hilang semua. Saya salah hitung di mana?" Pertanyaan seperti itu biasanya muncul dengan nada setengah panik, sambil menunjuk buku tulis yang baris terakhirnya berbunyi $0 = 3$. Murid yang bertanya sudah memeriksa ulang pengurangannya dua kali, dan memang tidak ada yang salah. Justru di situlah letak pelajarannya: kadang variabel hilang bukan karena kita keliru, melainkan karena soal itu sedang memberi tahu sesuatu tentang dirinya sendiri. SPLDV tidak selalu punya tepat satu jawaban. Ada yang tidak punya jawaban sama sekali, dan ada yang jawabannya tak hingga banyaknya.

<!--more-->

Artikel Selasa ini masuk elemen Aljabar dan Fungsi, tepatnya SPLDV kelas VIII. Selama ini kita hampir selalu berlatih dengan sistem yang "baik": dua persamaan, satu pasangan $(x, y)$ yang memenuhi keduanya. Hari ini kita sengaja melihat dua sistem yang tidak baik-baik saja itu, karena memahami keduanya membuat arti kata "penyelesaian" menjadi jauh lebih jernih.

## Dulu yang normal: satu titik temu

Ingat dulu contoh yang biasa. Misalkan

$$x + y = 5 \qquad\text{dan}\qquad x - y = 1.$$

Jumlahkan kedua persamaan: $2x = 6$, jadi $x = 3$, lalu $y = 5 - 3 = 2$. Penyelesaiannya satu pasangan, $(3, 2)$, dan pasangan itu memenuhi kedua persamaan sekaligus: $3 + 2 = 5$ dan $3 - 2 = 1$.

Secara grafik, setiap persamaan linear dua variabel adalah sebuah garis lurus. Persamaan pertama bisa ditulis $y = -x + 5$, persamaan kedua $y = x - 1$. Dua garis itu berpotongan tepat di titik $(3, 2)$. Jadi "menyelesaikan SPLDV" sebenarnya berarti mencari titik yang terletak pada kedua garis sekaligus. Kalau titik temunya satu, penyelesaiannya satu. Pertanyaan berikutnya wajar: bagaimana kalau dua garis itu tidak pernah bertemu? Atau sebaliknya, bertemu di mana-mana?

## Kasus pertama: $0 = 3$, artinya tidak ada penyelesaian

Sekarang ubah persamaan keduanya sedikit saja:

$$x + y = 5 \qquad\text{dan}\qquad x + y = 8.$$

Kurangi persamaan kedua dengan yang pertama. Ruas kiri: $(x + y) - (x + y) = 0$. Ruas kanan: $8 - 5 = 3$. Hasilnya

$$0 = 3.$$

Variabelnya hilang, dan yang tersisa adalah pernyataan yang salah. Ini bukan tanda salah hitung; ini tanda bahwa kedua persamaan itu **saling bertentangan**. Persamaan pertama menuntut jumlah $x$ dan $y$ sama dengan 5, persamaan kedua menuntut jumlah yang sama persis itu sama dengan 8. Tidak ada pasangan bilangan yang bisa memenuhi keduanya, sama seperti tidak ada bilangan yang sekaligus sama dengan 5 dan 8.

Grafiknya memperlihatkan hal yang sama. Kedua garis berbentuk $y = -x + 5$ dan $y = -x + 8$: gradiennya sama-sama $-1$, tetapi titik potong sumbu-$y$-nya berbeda, 5 dan 8. Dua garis dengan gradien sama dan tempat mulai berbeda adalah garis **sejajar** — mereka berjalan searah, menjaga jarak yang sama, dan tidak akan pernah bertemu sejauh apa pun diperpanjang. Karena tidak ada titik temu, tidak ada penyelesaian.

## Kasus kedua: $0 = 0$, artinya tak hingga penyelesaian

Kasus berikutnya tampak mirip, tetapi kesimpulannya berlawanan:

$$x + y = 5 \qquad\text{dan}\qquad 2x + 2y = 10.$$

Kalikan persamaan pertama dengan 2, hasilnya persis persamaan kedua. Kurangi keduanya dan kita memperoleh

$$0 = 0.$$

Variabel hilang lagi, tetapi kali ini yang tersisa adalah pernyataan yang **selalu benar**. Artinya persamaan kedua tidak memberi informasi baru apa pun; ia hanya persamaan pertama yang ditulis dengan suara lebih keras. Kedua garisnya **berimpit**: $2x + 2y = 10$ dibagi 2 menjadi $x + y = 5$, garis yang sama persis.

Karena garisnya satu, setiap titik pada garis itu adalah penyelesaian. Pasangan $(0, 5)$ memenuhi, $(1, 4)$ memenuhi, $(2, 3)$ memenuhi, $(3, 2)$ memenuhi, $(5, 0)$ memenuhi, bahkan $(-1, 6)$ pun memenuhi — periksa saja: $-1 + 6 = 5$ dan $2(-1) + 2(6) = 10$. Jumlahnya tak hingga, mengikuti banyaknya titik pada sebuah garis.

![Tiga panel kedudukan dua garis pada SPLDV: panel kiri garis x tambah y sama dengan 5 dan x kurang y sama dengan 1 berpotongan di titik (3, 2), panel tengah garis x tambah y sama dengan 5 dan x tambah y sama dengan 8 sejajar dan tidak pernah bertemu, panel kanan garis x tambah y sama dengan 5 dan 2x tambah 2y sama dengan 10 berimpit menjadi satu garis dengan banyak titik penyelesaian](diagram-tiga-kedudukan-spldv.png)

Perhatikan ketiga panel itu berdampingan. Bentuk aljabarnya mirip-mirip — dua persamaan, dua variabel — tetapi kedudukan garisnya menentukan nasib penyelesaiannya: berpotongan berarti satu, sejajar berarti tidak ada, berimpit berarti tak hingga. Aljabar dan geometri bercerita hal yang sama, hanya dengan bahasa berbeda.

## Cara mengenalinya sebelum menghitung jauh

Ada cara cepat menebak nasib sebuah SPLDV, yaitu membandingkan kedua persamaan setelah ditulis dalam bentuk $y = mx + c$, dengan $m$ gradien dan $c$ titik potong sumbu-$y$:

- Gradien **berbeda** → garis berpotongan → tepat satu penyelesaian.
- Gradien **sama**, $c$ **berbeda** → garis sejajar → tidak ada penyelesaian.
- Gradien **sama**, $c$ **sama** → garis berimpit → tak hingga penyelesaian.

Coba uji pada tiga sistem kita. Sistem pertama gradiennya $-1$ dan $1$, berbeda, jadi satu penyelesaian. Sistem kedua gradiennya sama-sama $-1$ tetapi $c$-nya 5 dan 8, jadi tidak ada penyelesaian. Sistem ketiga, $2x + 2y = 10$ menjadi $y = -x + 5$, gradien dan $c$-nya sama persis dengan persamaan pertama, jadi tak hingga.

Cara pandang lain yang setara: perhatikan perbandingan koefisiennya. Pada sistem kedua, koefisien $x$ dan $y$ di kedua persamaan berbanding $1 : 1$, tetapi konstantanya berbanding $5 : 8$ — ruas kiri sebanding, ruas kanan tidak, maka bertentangan. Pada sistem ketiga, semuanya berbanding sama, $1 : 2$ untuk koefisien maupun konstanta $5 : 10$ — persamaan kedua hanyalah kelipatan persamaan pertama. Murid yang terbiasa memeriksa perbandingan ini akan tahu jawaban apa yang menantinya sebelum eliminasi dimulai.

## Latihan membaca, bukan sekadar menghitung

Tiga soal singkat untuk dicoba, dengan kunci di akhir kalimat masing-masing — tetapi tebak dulu jenisnya sebelum membaca kuncinya. Pertama, $y = 2x + 1$ dan $y = 2x - 4$: gradien sama, $c$ berbeda, jadi tidak ada penyelesaian. Kedua, $x - y = 2$ dan $3x - 3y = 6$: persamaan kedua adalah tiga kali persamaan pertama, jadi tak hingga penyelesaian, misalnya $(2, 0)$, $(3, 1)$, dan $(5, 3)$. Ketiga, $y = 2x + 1$ dan $y = -x + 7$: gradien berbeda, jadi satu penyelesaian; samakan ruas kanannya, $2x + 1 = -x + 7$, diperoleh $3x = 6$, $x = 2$, dan $y = 5$.

Pelajaran yang saya harap melekat bukan sekadar tiga istilah — berpotongan, sejajar, berimpit — melainkan keberanian membaca hasil hitungan yang tampak aneh. Ketika variabel hilang dan tersisa $0 = 3$, itu bukan kegagalan; itu jawaban, yang berbunyi "kedua tuntutan ini tidak bisa dipenuhi bersama". Ketika tersisa $0 = 0$, itu juga jawaban: "persamaan kedua tidak menambah apa-apa". Matematika yang baik bukan hanya menghasilkan angka, tetapi juga memberi tahu kita kapan angka itu memang tidak ada — atau justru ada terlalu banyak.
