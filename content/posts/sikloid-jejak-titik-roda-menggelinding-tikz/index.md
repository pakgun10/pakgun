---
weight: 1
title: "Sikloid: Jejak Satu Titik di Roda yang Menggelinding, Digambar dengan TikZ"
date: 2026-12-20T05:40:00+07:00
draft: false
authors: ["Gunanto"]
description: "Tempelkan satu titik terang di tepi roda, lalu gelindingkan rodanya. Jejak titik itu bukan lingkaran dan bukan gelombang biasa — namanya sikloid. Artikel Minggu ini menggambarnya titik demi titik, lalu menuliskannya dalam satu baris TikZ."
featuredImage: "featured-image.webp"
tags: ["TikZ", "Sikloid", "Lingkaran", "Kurva", "Pengayaan"]
categories: ["Matematika"]

math:
  enable: true
---

Bayangkan sebutir stiker terang ditempel tepat di tepi ban sepeda, lalu sepedanya didorong pelan-pelan menyusuri lantai yang lurus. Kalau Pak Guru bertanya kepada kelas, "Jejak stiker itu bentuknya apa?", tebakan yang paling sering muncul biasanya dua: lingkaran, karena stikernya menempel di roda yang bundar; atau gelombang naik-turun yang halus, seperti ombak. Dua-duanya terdengar masuk akal — dan dua-duanya keliru. Jejak sebenarnya adalah sederetan lengkungan seperti bukit yang ujung-ujungnya runcing menyentuh lantai. Kurva itu punya nama yang terdengar megah untuk sesuatu yang sesederhana stiker di ban: **sikloid**.

<!--more-->

Artikel Minggu ini memang bukan materi yang akan keluar di ulangan. Sikloid adalah pengayaan: ia tumbuh dari lingkaran yang sudah kita kenal di kelas VIII — keliling, jari-jari, satu putaran penuh — lalu melangkah sedikit lebih jauh. Justru karena itu ia cocok untuk hari Minggu. Kita tidak mengejar rumus untuk dihafal; kita mengikuti satu titik yang bergerak dan melihat pola apa yang ditinggalkannya.

## Mengikuti titik itu seperempat putaran demi seperempat

Supaya hitungannya bersih, ambil roda berjari-jari $r = 1$ satuan. Titik terang kita mulai tepat di lantai, menyentuh tanah. Lalu roda menggelinding ke kanan tanpa selip — artinya, setiap kali roda berputar sejauh sudut tertentu, pusatnya maju sejauh panjang busur yang sama. Satu putaran penuh membawa roda maju sejauh kelilingnya, $2\pi r = 2\pi \approx 6{,}28$ satuan.

Sekarang ikuti titiknya pada lima momen yang mudah dibayangkan:

| Putaran roda | Kedudukan titik $(x, y)$ | Ceritanya |
|---|---|---|
| $0^\circ$ | $(0,\ 0)$ | titik menyentuh lantai di titik awal |
| $90^\circ$ | $(0{,}57,\ 1)$ | titik setinggi pusat roda, di sisi belakang |
| $180^\circ$ | $(3{,}14,\ 2)$ | titik di puncak, setinggi diameter |
| $270^\circ$ | $(5{,}71,\ 1)$ | titik setinggi pusat roda, kini di sisi depan |
| $360^\circ$ | $(6{,}28,\ 0)$ | titik menyentuh lantai lagi, satu keliling dari awal |

Perhatikan dua hal yang tidak sesuai tebakan awal. Pertama, titik itu tidak pernah mundur: nilai $x$-nya selalu bertambah, dari $0$ ke $0{,}57$, ke $3{,}14$, ke $5{,}71$, sampai $6{,}28$. Stiker di ban tidak pernah bergerak ke belakang relatif terhadap tanah — ia hanya melambat saat dekat lantai dan melesat saat di puncak. Kedua, di awal dan akhir lengkungan, titik itu menyentuh lantai dengan ujung yang runcing, bukan membulat seperti dasar ombak. Di titik sentuh itu, stiker sesaat benar-benar berhenti — bagian ban yang menyentuh tanah memang diam sesaat — lalu terangkat lagi. Runcingnya sikloid adalah tanda dari momen berhenti itu.

Diagram berikut menggambar satu lengkungan penuhnya dari perhitungan sebenarnya, lengkap dengan roda pada kelima kedudukan di tabel di atas. Titik oranye adalah stiker kita; garis oranye menghubungkannya ke pusat roda.

![Diagram satu lengkungan sikloid dari roda berjari-jari satu: kurva navy naik dari titik nol, mencapai puncak setinggi dua di tengah, lalu turun runcing ke titik dua pi, dengan roda digambar pada lima kedudukan dan titik oranye di tepinya](diagram-sikloid.png)

Lebar satu lengkungan persis $2\pi \approx 6{,}28$ satuan — satu keliling roda, seperti yang dijanjikan — dan tingginya persis $2$ satuan, satu diameter. Jadi sikloid sebenarnya sangat "jinak": ia muat dalam persegi panjang selebar keliling dan setinggi diameter roda yang membuatnya.

## Dua rumus kecil yang menceritakan seluruh gerakan

Kalau sudut putar roda kita sebut $t$ (diukur dalam radian, supaya panjang busurnya tinggal $t$ untuk roda berjari-jari satu), kedudukan stiker pada setiap saat ditulis oleh sepasang rumus pendek:

$$x = t - \sin t, \qquad y = 1 - \cos t$$

Dua rumus ini layak dibaca pelan-pelan, karena masing-masing adalah cerita dua gerakan yang ditumpuk. Pusat roda bergerak lurus: kedudukannya $(t, 1)$ — maju sejauh $t$, tetap setinggi jari-jari. Stiker berputar mengelilingi pusat itu: relatif terhadap pusat, kedudukannya $(-\sin t, -\cos t)$, yang pada awalnya $(0, -1)$, tepat di bawah pusat, menyentuh lantai. Jumlahkan keduanya dan kita dapat rumus di atas. Gerakan lurus ditambah gerakan memutar — itulah seluruh sikloid. Tidak ada sihir; hanya dua gerakan sederhana yang berjalan bersamaan, dan kurva indahnya adalah akibat samping.

Coba periksa rumusnya pada momen puncak, $t = \pi$ (setengah putaran): $x = \pi - \sin\pi = \pi - 0 = 3{,}14$ dan $y = 1 - \cos\pi = 1 - (-1) = 2$. Persis baris tengah tabel kita. Pada seperempat putaran, $t = \frac{\pi}{2}$: $x = \frac{\pi}{2} - 1 \approx 0{,}57$ dan $y = 1 - 0 = 1$. Cocok lagi. Rumus yang baik memang begitu: ia merangkum tabel, bukan menggantikannya membabi buta.

Ada dua fakta lama tentang sikloid yang sampai sekarang membuat saya tersenyum, keduanya dibuktikan di jenjang yang lebih lanjut, jadi di sini cukup kita nikmati hasilnya. Panjang satu lengkungan sikloid dari roda berjari-jari $r$ adalah tepat $8r$ — bilangan bulat bersih, tanpa $\pi$ sama sekali. Untuk roda kita, panjangnya $8$ satuan, padahal lebarnya saja $6{,}28$. Dan luas daerah di bawah satu lengkungan adalah $3\pi r^2$, untuk roda kita $3\pi \approx 9{,}42$ satuan luas. Bandingkan dengan persegi panjang pembatasnya yang luasnya $2\pi \times 2 = 4\pi \approx 12{,}57$: lengkungan sikloid mengisi tepat tiga perempat persegi panjang itu. Kurva yang lahir dari stiker di ban ternyata menyimpan perbandingan sesederhana $3 : 4$.

## Menggambarnya dengan TikZ: satu baris plot

Di sinilah TikZ menyenangkan. Karena kedudukan titiknya sudah kita punya sebagai rumus, kita tidak perlu menggambar lengkungannya dengan tangan atau menebak-nebak titik kontrol kurva Bézier. Kita cukup menyuruh TikZ mengevaluasi rumusnya untuk banyak sudut:

```latex
\begin{tikzpicture}[scale=1.1]
  % lantai
  \draw[->] (-0.5,0) -- (7,0);
  % satu lengkungan sikloid, t dari 0 sampai 360 derajat
  \draw[thick, blue]
    plot[domain=0:360, samples=120, smooth]
    ({\x*3.14159/180 - sin(\x)}, {1 - cos(\x)});
  % roda pada kedudukan puncak
  \draw[gray] (3.14159,1) circle (1);
  \fill[orange] (3.14159,2) circle (2pt);
\end{tikzpicture}
```

Satu-satunya bagian yang perlu dijelaskan adalah `{\x*3.14159/180 - sin(\x)}`. Di TikZ, fungsi `sin` dan `cos` menerima sudut dalam derajat, jadi `\x` berjalan dari $0$ sampai $360$. Tetapi suku pertama rumus kita, $t$, harus dalam radian — itulah gunanya pengali `3.14159/180`, yang mengubah derajat menjadi radian. Sisanya adalah rumus $x = t - \sin t$ dan $y = 1 - \cos t$ yang ditulis apa adanya. Opsi `samples=120` meminta TikZ menghitung 120 titik di sepanjang lengkungan; semakin banyak sampelnya, semakin halus kurvanya, terutama di ujung runcing dekat lantai tempat kurva berbelok paling tajam.

Coba ubah sendiri dua hal dan perhatikan akibatnya. Pertama, perpanjang domainnya menjadi `domain=0:720`: lengkungan kedua akan muncul menyambung persis di titik runcingnya, seperti deretan bukit yang tak putus — itulah jejak stiker setelah dua putaran. Kedua, ganti koefisien di depan `sin` dan `cos` menjadi $0{,}5$: itu stiker yang ditempel bukan di tepi ban, melainkan di tengah jari-jari roda, dan jejaknya menjadi gelombang halus tanpa ujung runcing. Dari satu baris plot, kelas bisa melihat bahwa bentuk kurva ditentukan oleh *di mana* titiknya menempel, bukan hanya oleh rodanya.

## Kenapa kurva ini layak dikenalkan

Sikloid mengajari sesuatu yang sering hilang di antara rumus-rumus bab lingkaran: lingkaran bukan hanya bangun yang dihitung keliling dan luasnya, melainkan juga mesin penghasil gerakan. Setiap titik di roda sepeda yang lewat di depan sekolah sedang menggambar sikloid, hanya saja tidak ada yang meninggalkan jejaknya. Memberi nama pada jejak tak terlihat itu — lalu membuktikan bahwa lebarnya satu keliling, tingginya satu diameter, dan panjangnya delapan kali jari-jari — adalah cara yang jujur untuk menunjukkan bahwa matematika yang "di luar materi" sering hanya selangkah dari materi yang sudah dikuasai.

Jadi lain kali ada murid bertanya, "Pak, ini masuk ujian, nggak?" untuk hal-hal seperti sikloid, jawaban saya tetap sama: tidak masuk ujian. Tetapi stiker di ban sepeda itu akan terus menggambarnya setiap pagi, masuk atau tidak masuk ujian. Tugas kita sesekali adalah berhenti, menempelkan titik terang, dan mengikuti jejaknya sampai selesai satu lengkungan.
