---
title: "Juring dan Lingkaran Kecil: Menggambar Jaring-jaring Kerucut dengan TikZ"
date: 2026-11-30T04:01:00+07:00
draft: false
authors: ["Gunanto"]
description: "Selimut kerucut yang dibuka ternyata hanya sebuah juring — catatan tentang menggambar jaring-jaring kerucut dengan TikZ, dari sudut juring 100,8 derajat sampai 216 derajat."
featuredImage: "featured-image.webp"
tags: ["tikz", "kerucut", "jaring-jaring", "bangun ruang sisi lengkung"]
categories: ["Matematika"]
math:
  enable: true
---

Di kelas IX, kerucut selalu datang sesudah tabung. Rumusnya sudah hafal di luar kepala sebagian murid: volume sepertiga tabung, luas permukaan $\pi r(r+s)$. Tapi minggu lalu, ketika saya bertanya, "Luas selimut itu sebenarnya luas bangun apa?" kelas saya diam — bukan karena tidak tahu rumusnya, melainkan karena mereka belum pernah melihat selimut itu dalam keadaan terbuka.

Saya lalu mengambil topi ulang tahun dari kertas yang tersisa dari acara sekolah dan membuka lipatannya di depan kelas. Yang tadinya kerucut, berubah menjadi sebuah juring lingkaran. Lalu saya letakkan alasnya — lingkaran kecil — di sampingnya. "Inilah jaring-jaring kerucut," kata saya. "Dua potong saja."

Sejak hari itu, soal kerucut di lembar ulangan saya selalu menyertakan gambar jaring-jaringnya. Dan karena gambar seperti ini menuntut presisi — sudut juring yang salah sedikit saja membuat busurnya tidak sama dengan keliling alas — saya menggambarnya dengan TikZ.

<!--more-->

## Jaring-jaring kerucut hanya terdiri dari dua potong

Jaring-jaring kerucut memang sesederhana itu: satu juring sebagai selimut, satu lingkaran kecil sebagai alas. Tiga ukuran mengikatnya: jari-jari alas $r$, tinggi $t$, dan garis pelukis $s$, yang membentuk segitiga siku-siku di dalam kerucut, sehingga $s^2 = r^2 + t^2$.

Kuncinya hanya satu: **panjang busur juring harus sama dengan keliling lingkaran alas**, yaitu $2\pi r$. Juring selimut berjari-jari $s$ dan bersudut pusat $\theta$, jadi panjang busurnya $\frac{\theta}{360^\circ} \cdot 2\pi s$. Samakan dengan keliling alas:

$$\theta = \frac{r}{s} \cdot 360^\circ$$

Contoh yang angkanya ramah: $r = 7$ cm dan $s = 25$ cm. Tingginya $t = \sqrt{25^2 - 7^2} = \sqrt{576} = 24$ cm — tripel 7-24-25 yang sudah akrab di kelas VIII. Sudut juringnya $\theta = \frac{7}{25} \cdot 360^\circ = 100{,}8^\circ$, dan busurnya $\frac{100{,}8}{360} \cdot 2\pi \cdot 25 = 44$ cm, persis sama dengan keliling alas $2 \cdot \frac{22}{7} \cdot 7 = 44$ cm. Kalau dua angka ini tidak cocok, gambar saya pasti salah.

Luasnya pun terbaca dari gambar: selimut $\pi r s = \frac{22}{7} \cdot 7 \cdot 25 = 550$ cm², alas $\pi r^2 = 154$ cm², jadi luas permukaan $704$ cm². Murid yang sudah melihat juringnya tidak lagi bertanya kenapa ada $r$ dikali $s$ di rumus itu.

## Menggambar juringnya di TikZ

Pola kode saya selalu sama: definisikan dulu $r$, $s$, dan $\theta$ dengan `\def`, supaya mengubah angka tidak berarti mengacak-acak gambar. Juring saya gambar simetris terhadap sumbu-$x$, dari $-\theta/2$ sampai $+\theta/2$:

```latex
\begin{tikzpicture}[x=0.16cm, y=0.16cm]
  \def\r{7}
  \def\s{25}
  \def\th{100.8}
  \fill[emas!25] (0,0) -- (\th/2:\s)
    arc (\th/2:-\th/2:\s) -- cycle;
  \draw[thick, navy] (0,0) -- (\th/2:\s)
    arc (\th/2:-\th/2:\s) -- cycle;
  \draw[thick, navy] (0,0) -- (\th/2:\s)
    node[midway, above, sloped] {$s = 25$ cm};
  \node at (7,0) {$\theta = 100{,}8^\circ$};
\end{tikzpicture}
```

Skala `x=0.16cm, y=0.16cm` membuat jari-jari 25 satuan tergambar sepanjang 4 cm, jadi muat di lembar soal. Label $s$ saya beri `sloped` supaya mengikuti kemiringan jari-jarinya.

Lingkaran alas saya tempelkan di tengah busur, di titik $(25, 0)$:

```latex
  \draw[thick, navy] (32.5,0) circle (\r);
  \draw[thick, navy] (32.5,0) -- (25.5,0)
    node[midway, above] {$r = 7$ cm};
  \node[below] at (32.5,-8.5) {alas};
```

![Jaring-jaring kerucut r 7 cm, s 25 cm](jaring-kerucut-7-25.png)
*Gambar 1. Jaring-jaring kerucut $r = 7$ cm, $s = 25$ cm — juring $100{,}8^\circ$ dan lingkaran alas menempel di tengah busur.*

## Contoh kedua: sudut yang lebih dari setengah lingkaran

Contoh kedua ini sengaja saya pilih karena hasilnya mengejutkan murid: kerucut dengan $r = 6$ cm dan $s = 10$ cm. Tingginya $t = \sqrt{10^2 - 6^2} = 8$ cm — lagi-lagi tripel Pythagoras, 6-8-10. Sudut juringnya $\theta = \frac{6}{10} \cdot 360^\circ = 216^\circ$ — lebih dari setengah lingkaran!

Sebagian murid langsung protes: "Pak, juringnya kok lebih besar dari setengah lingkaran? Salah, Pak." Saya minta mereka menghitung busurnya: $\frac{216}{360} \cdot 2\pi \cdot 10 = 12\pi \approx 37{,}7$ cm, dan keliling alasnya $2\pi \cdot 6 = 12\pi$ cm. Sama persis. Juring yang lebar itu bukan kesalahan — kerucut yang "gemuk" memang selimutnya membuka lebih dari setengah lingkaran.

Di kode, yang berubah hanya tiga angka `\def` dan arah busurnya:

```latex
\begin{tikzpicture}[x=0.35cm, y=0.35cm]
  \def\r{6}
  \def\s{10}
  \def\th{216}
  \fill[emas!25] (0,0) -- (-\th/2:\s)
    arc (-\th/2:\th/2:\s) -- cycle;
  \draw[thick, navy] (0,0) -- (-\th/2:\s)
    arc (-\th/2:\th/2:\s) -- cycle;
\end{tikzpicture}
```

![Jaring-jaring kerucut r 6 cm, s 10 cm](jaring-kerucut-6-10.png)
*Gambar 2. Jaring-jaring kerucut $r = 6$ cm, $s = 10$ cm — juring $216^\circ$, lebih dari setengah lingkaran.*

Tiga pasangan angka berikut semuanya memakai tripel Pythagoras, jadi hitungannya tetap bersahabat:

| $r$ | $s$ | $t$ | $\theta$ |
|-----|-----|-----|----------|
| 7 cm | 25 cm | 24 cm | $100{,}8^\circ$ |
| 6 cm | 10 cm | 8 cm | $216^\circ$ |
| 5 cm | 13 cm | 12 cm | $138{,}5^\circ$ |

Baris ketiga bisa dicek sendiri: $\theta = \frac{5}{13} \cdot 360^\circ \approx 138{,}5^\circ$. Polanya jelas: semakin besar $r$ dibanding $s$, semakin lebar juringnya.

## Dua jebakan yang sering saya lihat

Jebakan pertama: **menggambar juring satu lingkaran penuh**. Kalau $\theta = 360^\circ$, rumusnya memaksa $r = s$ dan tinggi kerucutnya menjadi nol — bangunnya runtuh menjadi cakram datar. Juring selimut selalu kurang dari lingkaran penuh; selisihnya itulah yang, ketika kedua jari-jarinya dipertemukan, membentuk kerucutnya.

Jebakan kedua: **menukar $r$ dan $s$**. Jari-jari juring adalah garis pelukis $s$, bukan jari-jari alas $r$. Kalau tertukar, busur juring tidak akan pernah sama dengan keliling alas, dan jaring-jaring itu tidak akan bisa dilipat menjadi kerucut yang dimaksud. Inilah gunanya menulis $\theta = \frac{r}{s} \cdot 360^\circ$ di papan — rumusnya menjadi pengawas gambarnya.

Satu kebiasaan kecil: di titik temu busur dan lingkaran alas, saya membayangkan garis lipatan. Kalau gambar ini dicetak dan digunting murid, garis itulah yang mereka lipat.

Soal untuk dicoba: kerucut berjari-jari alas 9 cm dan garis pelukis 15 cm. Berapa sudut juring selimutnya, dan berapa luas permukaannya? Jawabannya: $t = 12$ cm, $\theta = \frac{9}{15} \cdot 360^\circ = 216^\circ$, dan luas permukaan $\pi \cdot 9 \cdot (9 + 15) = 216\pi \approx 678{,}6$ cm². Kalau murid mendapatkan sudut yang sama dengan contoh kedua, itu bukan kebetulan — perbandingan $r$ dan $s$-nya memang sama.

Kalau Bapak dan Ibu sedang mengajar bangun ruang sisi lengkung minggu ini, coba mulai dari jaring-jaringnya, bukan dari rumusnya. Biarkan murid melihat dulu bahwa selimut kerucut hanyalah sebuah juring.

> 📎 **Berkas TikZ lengkap:** [jaring-jaring-kerucut.tex](tex/jaring-jaring-kerucut.tex) — dokumen siap kompilasi (butuh paket `tikz`). Silakan ganti angka-angkanya untuk dokumen Anda sendiri.
