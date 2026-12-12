---
weight: 1
title: "Koinnya Tidak Mau Tepat Setengah: Latihan Soal Peluang Empiris dan Frekuensi Harapan untuk Kelas VIII"
date: 2026-12-12T11:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Lembar latihan peluang untuk kelas VIII: empat soal peluang empiris dan frekuensi harapan dari percobaan koin, dadu, roda putar, dan kelereng, dengan pembahasan langkah demi langkah, plus dua latihan mandiri beserta kuncinya."
featuredImage: "featured-image.webp"
tags: ["Peluang Empiris", "Frekuensi Harapan", "Peluang", "Soal Latihan", "Kelas VIII"]
categories: ["Matematika"]

math:
  enable: true
---

Bayangkan satu kelompok di kelas VIII melempar koin sepuluh kali dan mencatat hasilnya dengan tanda turus. Angka muncul tujuh kali, gambar tiga kali. Lalu seorang murid mengangkat tangan dan bertanya, "Pak, katanya peluang angka itu setengah. Kenapa hasilnya tujuh, bukan lima? Koinnya rusak, ya?"

Pertanyaan seperti itu justru pintu masuk terbaik ke bab ini. Peluang teoretis bercerita tentang apa yang *seharusnya* terjadi dalam jangka panjang, sedangkan hasil percobaan bercerita tentang apa yang *benar-benar* terjadi pada percobaan kita. Empat soal di bawah ini mempertemukan keduanya: peluang empiris dari data percobaan, lalu frekuensi harapan untuk memperkirakan hasil percobaan berikutnya. Seperti lembar latihan sebelumnya, setiap soal dibahas langkah demi langkah, dan di akhir ada dua latihan mandiri beserta kuncinya.

<!--more-->

## Dua rumus yang saling berhadapan

Sebelum mengerjakan soal, saya menulis dua kalimat ini di papan tulis. Peluang empiris adalah perbandingan antara banyak kejadian yang benar-benar muncul dan banyak seluruh percobaan:

$$P_{\text{empiris}}(A) = \frac{\text{banyak kejadian } A \text{ yang muncul}}{\text{banyak seluruh percobaan}}$$

Frekuensi harapan berjalan ke arah sebaliknya. Kalau peluang teoretis suatu kejadian sudah diketahui dan percobaannya akan diulang sekian kali, perkiraan banyak kejadian itu muncul adalah:

$$F_h(A) = P(A) \times \text{banyak percobaan}$$

Perhatikan bedanya. Peluang empiris dihitung *setelah* percobaan, dari data. Frekuensi harapan dihitung *sebelum* percobaan, dari peluang teoretis. Keduanya bertemu di satu gagasan: semakin banyak percobaan dilakukan, peluang empiris biasanya semakin mendekati peluang teoretisnya. Kata kuncinya "biasanya" — bukan "selalu tepat".

## Soal 1: enam puluh lemparan koin

Satu kelompok melempar koin sebanyak $60$ kali. Sisi angka muncul $33$ kali. Tentukan peluang empiris muncul angka, dan bandingkan dengan peluang teoretisnya.

Peluang empirisnya adalah $\dfrac{33}{60}$, yang disederhanakan menjadi $\dfrac{11}{20}$ atau $0{,}55$. Peluang teoretis muncul angka adalah $\dfrac{1}{2}$ atau $0{,}5$.

Jadi hasil percobaan kelompok itu sedikit di atas setengah. Itu bukan tanda koinnya rusak; itu tanda percobaannya baru $60$ kali. Kalau lemparannya diteruskan sampai ratusan kali, perbandingan itu umumnya akan bergerak semakin dekat ke $0{,}5$, walaupun tidak pernah dijanjikan tepat sama.

Diagram berikut memperlihatkan perjalanan kelompok yang sama, dicatat setiap sepuluh lemparan. Pada $10$ lemparan pertama angka muncul $7$ kali, sehingga frekuensi relatifnya $0{,}70$ — jauh dari setengah. Setelah itu garisnya turun dan mulai tenang di sekitar $0{,}55$ sampai $0{,}57$, mendekati garis putus-putus peluang teoretis $0{,}5$.

![Diagram frekuensi relatif kumulatif muncul angka pada 60 lemparan koin, mendekati peluang teoretis 0,5](diagram-peluang-empiris.png)

## Soal 2: mata enam yang datangnya kurang

Sebuah dadu dilempar $120$ kali dan mata $6$ muncul $17$ kali. Tentukan peluang empiris muncul mata $6$, lalu tentukan frekuensi harapan muncul mata $6$ pada $120$ lemparan itu.

Peluang empirisnya adalah $\dfrac{17}{120} \approx 0{,}14$. Peluang teoretis muncul mata $6$ adalah $\dfrac{1}{6} \approx 0{,}17$, sehingga frekuensi harapannya:

$$F_h = \frac{1}{6} \times 120 = 20$$

Artinya, dari $120$ lemparan kita *mengharapkan* mata $6$ muncul sekitar $20$ kali. Kenyataannya ia muncul $17$ kali, tiga kali lebih sedikit dari harapan. Selisih seperti ini wajar dan justru itulah gunanya kata "harapan": ia perkiraan untuk jangka panjang, bukan janji untuk satu percobaan.

## Soal 3: roda putar empat warna

Sebuah roda putar terbagi menjadi empat juring sama besar berwarna merah, kuning, hijau, dan biru. Roda diputar $200$ kali. Berapa frekuensi harapan jarum berhenti di warna merah?

Karena keempat juring sama besar, peluang teoretis berhenti di merah adalah $\dfrac{1}{4}$. Frekuensi harapannya:

$$F_h = \frac{1}{4} \times 200 = 50$$

Jadi jarum diharapkan berhenti di merah sekitar $50$ kali dari $200$ putaran. Perhatikan urutan berpikirnya: peluang teoretis dulu, baru dikalikan banyak percobaan. Murid yang langsung membagi $200$ dengan $4$ tanpa menyebut peluangnya biasanya kebingungan begitu soalnya diganti menjadi juring yang tidak sama besar.

## Soal 4: kelereng yang dikembalikan lagi

Di dalam kantong ada $3$ kelereng merah dan $5$ kelereng biru. Satu kelereng diambil secara acak, dicatat warnanya, lalu dikembalikan ke kantong. Pengambilan diulang $40$ kali. Berapa frekuensi harapan terambil kelereng merah?

Seluruh kelereng ada $3 + 5 = 8$, jadi peluang teoretis terambil merah adalah $\dfrac{3}{8}$. Frekuensi harapannya:

$$F_h = \frac{3}{8} \times 40 = 15$$

Kata "dikembalikan" pada soal ini penting. Karena kelerengnya dikembalikan, isi kantong selalu sama pada setiap pengambilan, sehingga peluangnya tetap $\dfrac{3}{8}$ dari awal sampai akhir. Tanpa pengembalian, peluangnya berubah setiap kali, dan rumus frekuensi harapan yang sederhana ini tidak bisa dipakai begitu saja.

## Dua kesalahan yang paling sering saya temui

Kesalahan pertama adalah menuntut hasil percobaan sama persis dengan frekuensi harapan. Kalau frekuensi harapannya $20$ dan yang muncul $17$, murid menganggap hitungannya salah, padahal yang salah adalah tafsirnya. Frekuensi harapan adalah perkiraan rata-rata dalam jangka panjang, bukan ramalan pasti.

Kesalahan kedua adalah tertukar antara peluang empiris dan peluang teoretis. Peluang empiris selalu berasal dari data percobaan, jadi penyebutnya adalah banyak percobaan yang sudah dilakukan. Peluang teoretis berasal dari ruang sampel, jadi penyebutnya adalah banyak semua hasil yang mungkin. Kalau murid bisa menyebutkan dari mana penyebutnya datang, biasanya ia tidak tertukar lagi.

## Latihan mandiri

Coba kerjakan dua soal berikut tanpa melihat kunci di bawahnya.

1. Sebuah koin dilempar $50$ kali dan sisi gambar muncul $18$ kali. Tentukan peluang empiris muncul gambar.
2. Sebuah dadu dilempar $90$ kali. Berapa frekuensi harapan muncul mata dadu genap?

**Kunci:** 1. $\dfrac{18}{50} = \dfrac{9}{25} = 0{,}36$. 2. Peluang teoretis mata genap adalah $\dfrac{3}{6} = \dfrac{1}{2}$, jadi frekuensi harapannya $\dfrac{1}{2} \times 90 = 45$ kali.

---

Kalau lembar ini dipakai di kelas, saran saya: jangan mulai dari rumusnya, mulailah dari koin sungguhan. Biarkan setiap kelompok melempar sepuluh kali, kumpulkan hasil seluruh kelas di papan tulis, lalu hitung peluang empirisnya bersama-sama. Kelompok yang hasilnya jauh dari setengah akan protes, dan protes itulah bahan diskusi terbaiknya — karena dari sanalah anak-anak merasakan sendiri mengapa percobaan yang lebih banyak memberi perkiraan yang lebih tenang. Materi ini termasuk elemen Analisis Data dan Peluang pada Fase D, dan percobaan kecil seperti ini adalah cara paling jujur untuk memperkenalkannya.
