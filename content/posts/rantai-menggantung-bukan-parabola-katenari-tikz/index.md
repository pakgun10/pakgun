---
weight: 1
title: "Rantai yang Menggantung Bukan Parabola: Menggambar Kurva Katenari dengan TikZ"
date: 2026-12-27T05:40:00+07:00
draft: false
authors: ["Gunanto"]
description: "Rantai atau kabel yang menggantung bebas bentuknya sering dikira parabola, padahal namanya katenari. Artikel Minggu ini membandingkan keduanya titik demi titik — ujung dan titik terendahnya sama, tetapi di antaranya selisihnya sampai sekitar 0,12 satuan — lalu menggambar katenari dengan satu baris plot TikZ."
featuredImage: "featured-image.webp"
tags: ["TikZ", "Katenari", "Parabola", "Kurva", "Pengayaan"]
categories: ["Matematika"]

math:
  enable: true
---

Bayangkan Pak Guru memegang seutas rantai di dua ujungnya, lalu membiarkannya menggantung bebas di tengah. Kalau kelas ditanya, "Bentuk lengkungannya apa?", jawaban yang hampir selalu muncul adalah parabola — apalagi kalau bab fungsi kuadrat kelas IX baru saja lewat, ketika setiap lengkungan berbentuk U terasa seperti grafik $y = ax^2$. Jawaban itu wajar, dekat, tetapi tidak tepat. Rantai yang menggantung karena beratnya sendiri membentuk kurva lain yang namanya **katenari**, dari kata Latin *catena* yang berarti rantai. Parabola dan katenari memang mirip sekali; justru kemiripan itulah yang membuat keduanya layak dibandingkan pelan-pelan.

<!--more-->

Artikel Minggu ini adalah pengayaan, bukan materi ulangan. Ia berangkat dari parabola yang sudah dikenal murid kelas IX, lalu melangkah selangkah keluar untuk bertanya: apakah semua lengkungan U di dunia nyata benar-benar parabola? Kabel listrik di antara dua tiang, tali jemuran yang kendur, rantai pembatas di depan gedung — semuanya katenari, selama yang menggantung adalah beratnya sendiri dan tidak ada beban tambahan yang digantungkan di sepanjangnya. Bahkan Galileo, beberapa abad lalu, sempat mengira rantai menggantung adalah parabola. Ia keliru, dan kekeliruan seorang Galileo adalah pengingat yang baik bahwa "kelihatannya seperti" belum sama dengan "memang".

## Mengadu dua kurva yang ujungnya sama

Supaya perbandingannya adil, kita paksa kedua kurva berbagi titik terendah dan kedua ujung yang sama, lalu kita lihat apa yang terjadi di antaranya. Ambil rantai yang titik terendahnya di $(0, 0)$ dan kedua ujungnya di $(-3, 2{,}70)$ dan $(3, 2{,}70)$ — bentangannya $6$ satuan, ujungnya $2{,}70$ satuan lebih tinggi dari titik terendah. Katenari untuk rantai ini ditulis

$$y = 2\left(\cosh\frac{x}{2} - 1\right)$$

dengan $\cosh$ dibaca "kosinus hiperbolik", fungsi yang akan kita bedah sebentar lagi. Parabola yang melewati titik terendah dan kedua ujung yang sama adalah $y = 0{,}301x^2$, karena pada $x = 3$ nilainya $0{,}301 \times 9 \approx 2{,}70$, pas di ujung rantai.

Sekarang bandingkan ketinggian keduanya di beberapa kedudukan:

| $x$ | Katenari $2(\cosh\frac{x}{2}-1)$ | Parabola $0{,}301x^2$ | Selisih |
|---|---|---|---|
| $0$ | $0$ | $0$ | $0$ |
| $1$ | $0{,}26$ | $0{,}30$ | $0{,}05$ |
| $1{,}5$ | $0{,}59$ | $0{,}68$ | $0{,}09$ |
| $2$ | $1{,}09$ | $1{,}20$ | $0{,}12$ |
| $2{,}5$ | $1{,}78$ | $1{,}88$ | $0{,}10$ |
| $3$ | $2{,}70$ | $2{,}70$ | $0$ |

Perhatikan polanya. Di titik terendah dan di kedua ujung, keduanya bertemu persis — memang begitu kita menyusunnya. Tetapi di antaranya parabola selalu berada *di atas* rantai, dengan selisih terbesar sekitar $0{,}12$ satuan di sekitar $x = 2{,}1$. Artinya rantai sebenarnya menggantung sedikit lebih rendah dan lebih "datar" di bagian tengah bawahnya, lalu naik lebih curam mendekati ujung, dibandingkan parabola yang melengkung lebih merata. Selisih $0{,}12$ dari bentangan $6$ satuan memang kecil — itulah sebabnya mata kita mudah tertipu — tetapi ia nyata, terukur, dan tidak hilang hanya karena kita berharap sebaliknya.

![Diagram katenari navy dan parabola oranye putus-putus yang berbagi titik terendah (0,0) dan ujung (±3; 2,70): parabola selalu di atas rantai di antaranya, dengan selisih terbesar sekitar 0,12 satuan](diagram-katenari-vs-parabola.png)

## Kenapa rantai tidak mau jadi parabola

Alasannya bisa diceritakan tanpa kalkulus. Parabola adalah bentuk yang muncul bila beban tersebar merata menurut jarak *mendatar* — misalnya kabel jembatan gantung yang menahan lantai jembatan: setiap meter mendatar jembatan memberi beban yang sama, dan kabel utamanya mendekati parabola. Rantai yang menggantung bebas berbeda: bebannya adalah berat rantai itu sendiri, yang tersebar merata menurut panjang *rantainya*, bukan menurut jarak mendatarnya. Di dekat ujung, rantai miring curam, sehingga sepotong rantai yang panjang hanya menempati jarak mendatar yang pendek — beban per meter mendatarnya lebih besar di sana. Beban yang menumpuk di dekat ujung itulah yang menarik kurvanya naik lebih curam di tepi dan membiarkannya lebih kendur di tengah, persis seperti yang ditunjukkan tabel di atas.

Fungsi $\cosh$ sendiri tidak seseram namanya. Ia didefinisikan sebagai

$$\cosh t = \frac{e^{t} + e^{-t}}{2}$$

rata-rata dari $e^t$ yang membesar dan $e^{-t}$ yang mengecil. Karena itu $\cosh 0 = \frac{1+1}{2} = 1$, dan kurva kita pada $x = 0$ memberi $y = 2(1-1) = 0$, titik terendah seperti yang dijanjikan. Di ujung $x = 3$: $\cosh 1{,}5 \approx 2{,}35$, sehingga $y = 2(2{,}35 - 1) = 2{,}70$. Angka $2$ di depan kurung dan di dalam $\frac{x}{2}$ bukan hiasan; ia menentukan seberapa kendur rantainya. Rantai yang lebih kendur memakai bilangan yang lebih kecil, yang lebih tegang memakai bilangan yang lebih besar — satu bilangan mengatur seluruh keluarga lengkungan.

Ada satu hadiah kecil dari rumus ini. Panjang rantai kita, dari ujung ke ujung, ternyata bisa dihitung bersih: hasilnya sekitar $8{,}52$ satuan. Bentangannya hanya $6$ satuan, jadi rantai itu $2{,}52$ satuan lebih panjang daripada jarak mendatar kedua ujungnya — kelebihan panjang itulah yang "dibayar" menjadi lengkungan sedalam $2{,}70$ satuan. Siapa pun yang pernah memasang tali jemuran tahu persis pertukaran ini: tali yang hanya sedikit lebih panjang dari jarak kedua tiang akan menggantung jauh lebih dalam daripada yang dibayangkan.

## Menggambarnya dengan TikZ: exp, bukan menebak

Karena $\cosh t = \frac{e^t + e^{-t}}{2}$, katenari kita bisa ditulis ulang tanpa fungsi hiperbolik sama sekali: $y = e^{x/2} + e^{-x/2} - 2$. Bentuk inilah yang paling enak diberikan ke TikZ, karena TikZ mengenal `exp` secara langsung:

```latex
\begin{tikzpicture}[scale=0.9]
  % sumbu
  \draw[->] (-3.4,0) -- (3.4,0) node[right] {$x$};
  \draw[->] (0,-0.3) -- (0,3.4) node[above] {$y$};
  % parabola pembanding, putus-putus
  \draw[thick, orange, dashed]
    plot[domain=-3:3, samples=80, smooth] (\x, {0.301*\x*\x});
  % katenari: y = exp(x/2) + exp(-x/2) - 2
  \draw[very thick, blue]
    plot[domain=-3:3, samples=80, smooth]
    (\x, {exp(\x/2) + exp(-\x/2) - 2});
  % ujung dan titik terendah
  \fill[orange] (-3,2.70) circle (2.5pt);
  \fill[orange] (3,2.70) circle (2.5pt);
  \fill[orange] (0,0) circle (2.5pt);
\end{tikzpicture}
```

Dua baris `plot` itu adalah seluruh gambarnya. TikZ mengevaluasi rumus untuk $80$ nilai $x$ dari $-3$ sampai $3$ dan menyambungkannya dengan halus, jadi kurvanya digambar dari perhitungan, bukan dari tebakan titik kontrol. Coba ubah sendiri dua hal dan amati. Pertama, ganti penyebut $2$ pada `exp(\x/2)` menjadi $1$: rantainya menjadi jauh lebih kendur dan ujungnya melonjak tinggi, karena bilangan pengatur kekendurannya mengecil. Kedua, gambar katenari yang sama tetapi balik arahnya — kalikan seluruh rumusnya dengan $-1$ dan geser ke atas — dan murid akan melihat bentuk lengkung atap atau kubah: lengkungan rantai yang dibalik adalah bentuk yang dipakai arsitek untuk lengkung yang menahan bebannya sendiri, dari gerbang batu sampai kubah besar. Rantai yang jatuh karena gravitasi, dibalik, menjadi lengkung yang berdiri karenanya.

## Pelajaran di balik lengkungan

Katenari layak dikenalkan bukan karena murid harus menghafal $\cosh$, melainkan karena ia melatih satu kebiasaan berpikir yang sering hilang: memeriksa apakah model yang kita kenal benar-benar model yang bekerja. Parabola adalah jawaban yang tersedia di kepala setelah bab fungsi kuadrat, dan dunia memang penuh lengkungan U — tetapi kabel di antara dua tiang tidak peduli bab apa yang baru kita ajarkan. Ia mengikuti sebaran bebannya sendiri. Mengadu dua kurva yang ujungnya sama lalu menemukan selisih $0{,}12$ satuan di tengah adalah cara yang jujur dan terukur untuk menunjukkan bahwa kemiripan bukan kesamaan.

Jadi lain kali ada rantai pembatas, tali jemuran, atau kabel yang menggantung di depan sekolah, berhentilah sebentar bersama murid dan tanyakan bentuknya. Kalau jawabannya parabola, jangan langsung disalahkan — Galileo pun menjawab begitu. Ajak mereka membayangkan bebannya: tersebar menurut jarak mendatar, atau menurut panjang rantainya sendiri? Dari pertanyaan sederhana itu, lengkungan yang setiap hari mereka lewati berubah menjadi matematika yang hidup.
