---
title: "Mengalikan dengan Garis: Perkalian 23 × 12 Lewat Titik Potong di TikZ"
date: 2026-11-30T12:01:00+07:00
draft: false
authors: ["Gunanto"]
description: "Perkalian dua digit yang kelihatan: garis bersilangan mengubah 23 × 12 menjadi tiga jalur titik potong — 2 ratusan, 7 puluhan, 6 satuan."
featuredImage: "featured-image.webp"
tags: ["tikz", "perkalian", "kelas vii", "bahan ajar"]
categories: ["Matematika"]
math:
  enable: true
---

Di kelas VII, saya pernah meminta murid menghitung $23 \times 12$ tanpa kalkulator. Sebagian besar bisa menjawab $276$ dengan cara bersusun — tetapi ketika saya bertanya kenapa $2$ dari $23$ dikali $2$ dari $12$ menjadi $200$, bukan $4$, kelas mendadak hening. Jawabannya benar, alasannya kabur. Cara bersusun menyembunyikan nilai tempat di balik kolom-kolom yang rapi.

Sejak itu saya memakai satu gambar pembuka sebelum mengajar perkalian dua digit: garis bersilangan. Dua kelompok garis untuk $23$, dua kelompok garis untuk $12$, lalu titik potongnya dihitung per jalur — dan murid tiba-tiba melihat sendiri dari mana datangnya $200$, $70$, dan $6$.

<!--more-->

## Cara kerjanya: tiga jalur, tiga nilai tempat

Aturannya sederhana. Untuk $23$ saya menggambar $2$ garis puluhan dan $3$ garis satuan, semuanya condong ke kanan bawah; untuk $12$ saya menggambar $1$ garis puluhan dan $2$ garis satuan, condong ke kanan atas. Setiap titik potong dua garis berarti satu perkalian antar digit.

Titik-titik itu terbagi ke dalam tiga jalur. Jalur kiri: perpotongan puluhan dengan puluhan, $2 \times 1 = 2$ titik — ratusannya. Jalur tengah: puluhan dengan satuan dan satuan dengan puluhan, $2 \times 2 + 3 \times 1 = 7$ titik — puluhannya. Jalur kanan: satuan dengan satuan, $3 \times 2 = 6$ titik — satuannya. Baca dari kiri ke kanan: $2$ ratusan, $7$ puluhan, $6$ satuan — $276$.

![Perkalian 23 x 12 dengan garis bersilangan: 2 ratusan, 7 puluhan, 6 satuan](perkalian-23-12.png)
*Gambar 1. $23 \times 12$ dengan garis bersilangan. Garis biru laut $= 23$ (2 garis $+$ 3 garis), garis hijau $= 12$ (1 garis $+$ 2 garis). Titik biru $=$ ratusan, titik emas $=$ puluhan, titik merah $=$ satuan. Pemisah putus-putus memisahkan ketiga jalurnya.*

Kenapa cara ini benar? Karena ia tidak lain adalah sifat distributif yang digambar. $(20 + 3)(10 + 2) = 200 + 40 + 30 + 6$: empat perkalian parsial itu persis empat kelompok titik di gambar — $2 \times 1$ menjadi ratusan, $2 \times 2$ dan $3 \times 1$ menjadi puluhan, $3 \times 2$ menjadi satuan.

## Menggambarnya dengan TikZ

Pola kodenya selalu sama. Garis bilangan pertama berangkat dari $(a, 5)$ ke $(a + 4{,}5;\ 0{,}5)$, garis bilangan kedua dari $(b, 0)$ ke $(b + 4{,}5;\ 4{,}5)$; jarak antar garis dalam satu kelompok tetap $0{,}5$ cm, antar kelompok lebih lebar supaya puluhan dan satuan terpisah. Titik potongnya bukan kira-kira: tiap titik memenuhi $x = (a+b+5)/2$ dan $y = (a-b+5)/2$. Pemisah putus-putus saya letakkan di $x = 3{,}7$ dan $x = 4{,}85$. Ini pola untuk gambar pertama:

```latex
\begin{tikzpicture}[scale=1.0]
  % Garis 23 (biru laut): 2 garis puluhan + 3 garis satuan
  \foreach \a in {0.6,1.1,2.6,3.1,3.6} {
    \draw[thick, navy] (\a,5) -- (\a+4.5,0.5);
  }
  % Garis 12 (hijau): 1 garis puluhan + 2 garis satuan
  \foreach \b in {0.6,2.6,3.1} {
    \draw[thick, hijau] (\b,0) -- (\b+4.5,4.5);
  }
  % Pemisah jalur ratusan | puluhan | satuan
  \draw[dashed, kelabu] (3.7,0.9) -- (3.7,4.4);
  \draw[dashed, kelabu] (4.85,0.9) -- (4.85,4.4);
  % Titik ratusan: 2 x 1 = 2 (biru)
  \foreach \p in {(3.1,2.5),(3.35,2.75)} {
    \fill[navy] \p circle (0.09);
  }
  % Titik puluhan: 2 x 2 + 3 x 1 = 7 (emas)
  \foreach \p in {(4.1,1.5),(4.35,1.25),(4.35,1.75),(4.6,1.5),
                   (4.1,3.5),(4.35,3.75),(4.6,4.0)} {
    \fill[emas] \p circle (0.09);
  }
  % Titik satuan: 3 x 2 = 6 (merah bata)
  \foreach \p in {(5.1,2.5),(5.35,2.25),(5.35,2.75),(5.6,2.5),
                   (5.6,3.0),(5.85,2.75)} {
    \fill[bata] \p circle (0.09);
  }
  \node[navy, font=\large\bfseries] at (3.2,5.45) {2};
  \node[emas, font=\large\bfseries] at (4.35,5.45) {7};
  \node[bata, font=\large\bfseries] at (5.5,5.45) {6};
\end{tikzpicture}
```

Warna saya pilih supaya masih bisa dibedakan bila LKPD dicetak hitam putih. Kalau Anda mengganti angkanya, yang diubah hanya daftar di `\foreach` dan daftar titiknya; rumus titik potongnya tetap sama.

## Ketika satu jalur berisi sepuluh atau lebih

Contoh kedua ini yang paling saya sukai: di sinilah "menyimpan" berhenti menjadi aturan hafalan. Hitung $24 \times 13$: jalur ratusan berisi $2 \times 1 = 2$ titik, jalur puluhan $2 \times 3 + 4 \times 1 = 10$ titik, jalur satuan $4 \times 3 = 12$ titik. Dua jalur kelebihan muatan, dan kelebihannya disimpan ke jalur di kirinya seperti pada cara bersusun: $12$ satuan berarti tulis $2$, simpan $1$; puluhan menjadi $10 + 1 = 11$, tulis $1$, simpan $1$; ratusan menjadi $2 + 1 = 3$. Hasilnya $312$.

![Perkalian 24 x 13 dengan garis bersilangan: 2 ratusan, 10 puluhan, 12 satuan, lalu menyimpan](perkalian-24-13.png)
*Gambar 2. $24 \times 13$ dengan garis bersilangan. Jalur satuan berisi 12 titik dan jalur puluhan berisi 10 titik, jadi keduanya menyimpan ke jalur di kirinya: $12 \to$ tulis 2, simpan 1; $10 + 1 = 11 \to$ tulis 1, simpan 1; ratusan menjadi $2 + 1 = 3$. Hasilnya $312$.*

Satu jalur tidak boleh menampung sepuluh titik atau lebih, karena sepuluh titik di satu jalur sama dengan satu titik di jalur sebelah kirinya. Itulah nilai tempat — bukan aturan hafalan, melainkan konsekuensi dari cara kita menghitung.

## Dua jebakan yang sering saya lihat

Jebakan pertama: menghitung *semua* titik potong lalu kebingungan. Pada $23 \times 12$ ada $15$ titik potong, tetapi $276$ bukan $15$. Yang dihitung adalah titik *per jalur*, bukan totalnya — karena tiap jalur mewakili satu nilai tempat. Saya selalu meminta murid menuliskan cacah tiap jalur di atas gambarnya ($2$ — $7$ — $6$) sebelum membaca hasilnya, supaya kebiasaan ini terbentuk sejak awal.

Jebakan kedua: garis dalam satu kelompok tidak sejajar atau jaraknya tidak rata. Begitu jarak antar garis berubah-ubah, jalur menjadi kabur dan titik sulit dikelompokkan. Di sinilah TikZ menolong: `\foreach` dengan jarak tetap menjamin garis-garisnya sejajar dan rapi. Kalau garis Anda miringnya tidak sama, periksa dulu koordinat ujungnya sebelum menyalahkan metodenya.

## Latihan untuk murid

Coba dua soal ini dengan garis, lalu periksa dengan cara bersusun: $32 \times 14$ dan $13 \times 21$. Yang pertama jalurnya berisi $3$, $14$, dan $8$ titik — ada simpanan di jalur puluhan, dan hasilnya $448$. Yang kedua jalurnya berisi $2$, $7$, dan $3$ titik, tanpa simpanan, hasilnya $273$. Kalau tidak cocok, yang diperiksa pertama adalah cacah titik per jalur, bukan metodenya.

Untuk yang sudah lancar: $123 \times 12$. Bilangan tiga digit berarti lima jalur, hasilnya $1.476$ — polanya sama persis, hanya gambarnya lebih ramai.

Cara bersusun tetap yang tercepat untuk ujian; garis bersilangan tugasnya lain, yaitu menjelaskan kenapa cara bersusun bekerja. Sekali murid melihat $200$, $70$, dan $6$ itu datang dari mana, perkalian dua digit berhenti menjadi hafalan langkah — dan gambarnya bisa saya pakai lagi tahun depan, tinggal mengganti angka di `\foreach` lalu mengompilasi ulang.

> 📎 **Berkas TikZ lengkap:** [perkalian-garis-bersilangan.tex](tex/perkalian-garis-bersilangan.tex) — dokumen siap kompilasi (butuh paket `tikz`). Silakan ganti angka-angkanya untuk dokumen Anda sendiri.
