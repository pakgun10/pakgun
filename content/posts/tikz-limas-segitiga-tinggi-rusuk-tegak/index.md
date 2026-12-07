---
title: "Tiga Rusuk Tegak, Satu Puncak: Menggambar Limas Segitiga dengan TikZ"
date: 2026-12-07T08:01:00+07:00
draft: false
authors: ["Gunanto"]
description: "Siswa hafal rumus volume limas, tapi sering memakai tinggi segitiga alas sebagai tinggi limas. Dengan TikZ, limas segitiga bisa digambar jujur: alasnya, puncaknya, tinggi yang tegak lurus alas, dan rusuk yang tersembunyi."
featuredImage: "featured-image.webp"
tags: ["TikZ", "limas segitiga", "bangun ruang", "tinggi limas", "kelas IX"]
categories: ["Matematika"]
math:
  enable: true
---

Di kelas IX, saat sampai di bangun ruang, saya selalu memulai limas segitiga dengan satu pertanyaan di papan tulis: "Tinggi limas itu yang mana?" Saya menggambar limas segitiga seadanya — segitiga alas, satu titik di atas, tiga garis menyambung. Tangan-tangan menunjuk ke mana-mana. Ada yang menunjuk garis dari puncak ke alas. Ada yang menunjuk garis tegak di dalam segitiga alas. Ada pula yang menunjuk rusuk tegak yang paling miring. Tiga jawaban, tiga garis yang berbeda — dan hanya satu yang benar.

Kebingungan itu wajar. Dalam satu gambar limas segitiga, ada dua "tinggi" yang sama-sama berupa garis tegak: tinggi limas dan tinggi segitiga alas. Ada tiga rusuk tegak yang ketiganya miring. Dan ada satu rusuk alas yang sengaja digambar putus-putus. Kalau gambarnya tidak jujur — tidak ada tanda siku, tidak ada beda garis penuh dan putus-putus — siswa hanya bisa menebak. Rumus volume $V = \frac{1}{3} \times L_{\text{alas}} \times t$ memang pendek, tetapi huruf $t$ di sana hanya benar kalau gambarnya benar.

<!--more-->

## Limas segitiga: alas, puncak, dan tiga rusuk tegak

Limas segitiga punya alas berupa segitiga — sebut saja $ABC$ — dan satu puncak $T$ di atas alas. Dari puncak itu turun tiga rusuk tegak: $TA$, $TB$, dan $TC$. Tiga rusuk tegak itu, bersama tiga rusuk alas, membentuk empat sisi yang semuanya segitiga. Itulah sebabnya limas segitiga kadang disebut tetrahedron: empat muka, semuanya segitiga.

Satu hal yang saya tekankan sejak awal: tinggi limas bukan rusuk tegak. Tinggi limas adalah jarak dari puncak $T$ ke bidang alas — garis yang tegak lurus alas. Kaki tingginya, titik $O$, adalah proyeksi puncak ke alas, dan dia terletak di dalam segitiga alas. Rusuk tegak selalu miring; tinggi limas selalu tegak lurus. Kalau siswa sudah memegang beda ini, separuh kesalahan volume sudah hilang.

## Menggambar alasnya dulu

Di TikZ, saya selalu menggambar alasnya dulu, sebelum puncak. Alas saya beri koordinat yang mudah dihitung: $A(0,0)$, $B(4,0)$, dan $C(1{,}5; 2{,}5)$. Kaki tinggi saya letakkan di dalam segitiga, di $O(2,1)$ — bukan di tengah-tengah sembarangan, melainkan titik yang memang saya pilih. Puncak $T$ saya gambar tepat di atas $O$, di $(2; 4{,}5)$ pada bidang gambar, supaya garis tingginya terlihat sebagai garis tegak.

Urutan ini penting di kelas: alas dulu, baru puncak. Siswa yang langsung menggambar puncak biasanya meletakkan puncaknya di mana saja, lalu kebingungan mencari kaki tingginya. Padahal kaki tinggi adalah titik awal, bukan hasil akhir. Kalau $O$ sudah ditetapkan, puncak tinggal ditarik lurus ke atas.

## Rusuk yang terlihat dan rusuk yang tersembunyi

Di gambar limas yang jujur, tidak semua garis digambar sama. Rusuk alas depan $AB$ dan rusuk alas samping $BC$ saya gambar penuh — keduanya menghadap kita. Rusuk alas belakang $AC$ saya gambar putus-putus, karena dia tersembunyi di balik badan limas. Ketiga rusuk tegak $TA$, $TB$, dan $TC$ saya gambar penuh, semuanya terlihat dari depan.

Perbedaan garis penuh dan putus-putus ini bukan hiasan. Dia adalah bahasa gambar ruang: yang penuh berarti terlihat, yang putus-putus berarti tertutup badan bangun. Siswa yang terbiasa membaca bahasa ini tidak lagi bertanya kenapa ada garis yang "hilang" — mereka justru bisa menebak bangunnya dari garis putus-putusnya. Di TikZ, bedanya hanya satu kata: `dashed`.

## Dua tinggi yang sering tertukar

Inilah bagian yang paling sering menjebak. Di gambar yang sama ada dua garis yang sama-sama disebut "tinggi". Pertama, tinggi limas $TO$ — dari puncak tegak lurus ke alas. Kedua, tinggi segitiga alas — dari titik $C$ tegak lurus ke sisi $AB$. Keduanya punya tanda siku, tetapi kakinya berbeda: kaki tinggi limas adalah $O$ di dalam segitiga, kaki tinggi alas adalah titik di sisi $AB$.

Supaya bedanya terlihat, saya menggambar gambar kedua: alas dilihat dari atas. Segitiga $ABC$ tampak utuh, titik $O$ di dalamnya, dan tiga garis putus-putus dari $O$ ke ketiga titik sudut — itu bayangan rusuk tegak kalau dilihat dari atas. Di gambar yang sama, tinggi alas saya gambar dari $C$ ke sisi $AB$ dengan tanda sikunya sendiri. Dua tinggi, dua tempat, tidak bisa tertukar lagi.

Dengan alas yang ukurannya sudah ditetapkan, hitungannya jadi contoh yang rapi. Luas alas $= \frac{1}{2} \times 4 \times 2{,}5 = 5$. Kalau tinggi limasnya $t = 6$, volumenya $V = \frac{1}{3} \times 5 \times 6 = 10$, dalam satuan kubik. Dan sebagai bonus pengecekan: karena $O$ berjarak sama dari $A$ dan $B$, rusuk tegak $TA$ dan $TB$ sama panjang, $\sqrt{41}$ cm — sekitar $6{,}4$ cm. Angka yang bisa siswa cek sendiri dengan Pythagoras, bukan angka yang harus dipercaya begitu saja.

## Kode TikZ-nya

```latex
\begin{tikzpicture}[scale=1.1]
  \coordinate (A) at (0,0);
  \coordinate (B) at (4,0);
  \coordinate (C) at (1.5,2.5);
  \coordinate (O) at (2,1);
  \coordinate (T) at (2,4.5);
  % alas: AB dan BC penuh, AC putus-putus (tersembunyi)
  \draw[thick] (A) -- (B) -- (C);
  \draw[dashed, thick] (C) -- (A);
  % tiga rusuk tegak dari puncak ke titik sudut alas
  \draw[thick] (T) -- (A);
  \draw[thick] (T) -- (B);
  \draw[thick] (T) -- (C);
  % tinggi limas: putus-putus, dari puncak ke kaki tinggi O
  \draw[dashed, thick, orange!80!black] (T) -- (O);
  % tanda siku di O: tinggi tegak lurus alas
  \draw ($(O)+(0,0.35)$) -- ($(O)+(0.31,0.19)$)
        -- ($(O)+(0.31,-0.16)$);
  % label
  \node[below left] at (A) {$A$};
  \node[below right] at (B) {$B$};
  \node[above] at (C) {$C$};
  \node[above] at (T) {$T$};
  \node[below right] at (O) {$O$};
  \node[left] at ($(T)!0.5!(O)$) {$t$};
\end{tikzpicture}
```

Yang saya suka dari kode ini: tidak ada angka ajaib yang disembunyikan. Koordinat alas, titik $O$, dan puncak semuanya tertulis apa adanya. Kalau Bapak/Ibu mengganti $O$ ke titik lain di dalam segitiga, puncak ikut berpindah — dan siswa bisa melihat bahwa limasnya berubah bentuk tetapi tetap limas segitiga. Kalau $O$ digeser ke luar segitiga, limasnya jadi limas miring, dan itu diskusi lain yang tidak kalah menarik.

Gambar keduanya — alas dilihat dari atas — memakai alas yang sama, dengan garis putus-putus dari $O$ ke ketiga titik sudut dan tinggi alas dari $C$ ke sisi $AB$:

```latex
\begin{tikzpicture}[scale=1.1]
  \coordinate (A) at (0,0);
  \coordinate (B) at (4,0);
  \coordinate (C) at (1.5,2.5);
  \coordinate (O) at (2,1);
  \coordinate (D) at (1.5,0);
  % alas dilihat dari atas
  \draw[thick] (A) -- (B) -- (C) -- cycle;
  % bayangan rusuk tegak: dari O ke ketiga titik sudut
  \draw[dashed, gray] (O) -- (A);
  \draw[dashed, gray] (O) -- (B);
  \draw[dashed, gray] (O) -- (C);
  % tinggi segitiga alas: dari C tegak lurus ke AB
  \draw[thick, blue!70!black] (C) -- (D);
  % tanda siku di D
  \draw ($(D)+(0.3,0)$) -- ($(D)+(0.3,0.3)$) -- ($(D)+(0,0.3)$);
  \node[below left] at (A) {$A$};
  \node[below right] at (B) {$B$};
  \node[above] at (C) {$C$};
  \node[right] at (O) {$O$};
  \node[below] at (D) {$D$};
  \node[right] at ($(C)!0.5!(D)$) {$t_{\text{alas}}$};
\end{tikzpicture}
```

Dua gambar ini, bersama gambar kerucut yang sudah saya bahas di artikel sebelumnya, sudah cukup untuk satu lembar kerja: siswa menggambar limasnya sendiri, menandai tinggi limas dan tinggi alas dengan warna berbeda, lalu menghitung volumenya. Gambar yang jujur membuat rumus yang pendek itu akhirnya masuk akal.

Gambar limas segitiga yang baik tidak perlu rumit. Dia hanya perlu jujur: alasnya jelas, puncaknya di atas kaki tingginya, garis yang tersembunyi digambar putus-putus, dan tanda siku diletakkan di kaki yang benar. Setelah gambarnya benar, rumus volume tinggal mengikuti. Dan siswa tidak lagi menunjuk garis yang salah ketika saya bertanya, "Tinggi limas itu yang mana?"

📎 **Berkas TikZ lengkap:** [limas-segitiga.tex](tex/limas-segitiga.tex) — dokumen siap kompilasi (butuh paket `tikz`). Silakan ganti angka-angkanya untuk dokumen Anda sendiri.
