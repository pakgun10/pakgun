---
weight: 1
title: "Menggambar Garis Bilangan Desimal dengan TikZ: Supaya 0,5 Tidak Lagi Tersepat oleh 0,45"
date: 2026-12-04T19:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Garis bilangan desimal untuk kelas VII: mengapa murid mengira 0,45 lebih besar dari 0,5, bagaimana skala yang jujur pada TikZ memperbaikinya, dan kegiatan satu halaman yang membuat letak desimal tidak lagi ditebak."
featuredImage: "featured-image.png"

tags: ["Garis Bilangan", "Desimal", "TikZ", "Kelas VII"]
categories: ["Matematika"]

math:
  enable: true
---

Soal yang membuka cerita ini sederhana: "Letakkan $0{,}45$ dan $0{,}5$ pada garis bilangan. Mana yang lebih besar?" Saya berikan di kelas VII awal semester, tepat setelah bab desimal dimulai. Lebih dari setengah kelas menjawab $0{,}45$ lebih besar, dengan alasan yang sama persis: "Karena 45 lebih besar dari 5." Saya sudah mengira jawaban ini akan muncul — tetapi melihatnya muncul serentak, dari murid yang biasanya cepat pun, tetap membuat saya berhenti sejenak. Angka "45" terlihat memang lebih besar daripada "5", dan tidak ada di buku yang menegaskan bahwa perbandingan itu tidak boleh dilakukan begitu saja.

<!--more-->

## Akar masalahnya: memperlakukan desimal seperti dua bilangan

Miskonsepsi ini punya nama yang cukup dikenal di kalangan peneliti pendidikan matematika: murid memperlakukan angka di belakang koma sebagai bilangan terpisah. $0{,}45$ dibaca "empat puluh lima", bukan "nol koma empat puluh lima". Seolah-olah tanda koma itu hanya pemisah dua tulisan, bukan penanda tempat. Akibatnya, $0{,}5$ dianggap "lima" — dan lima kalah dari empat puluh lima.

Padahal kalau diterjemahkan ke pecahan, semuanya beres: $0{,}5 = \frac{5}{10}$ dan $0{,}45 = \frac{45}{100}$. Menyamakan penyebutnya, $\frac{5}{10} = \frac{50}{100}$, dan sekarang jelas $0{,}5 > 0{,}45$. Hitungannya tidak sulit. Yang sulit adalah meyakinkan murid bahwa hasil perbandingan ini benar, sementara perasaan mereka berkata sebaliknya. Di sinilah saya menemukan bahwa perkataan saja tidak cukup — perbandingan desimal ini butuh gambar yang jujur tentang letak.

## Gambar yang dulu malah menyesatkan

Kalau saya menggambar garis bilangan 0 sampai 1 di papan tulis dengan tangan dan menandai kedua bilangan itu, dua titiknya bertumpuk hampir persis. Jarak antara $0{,}45$ dan $0{,}5$ hanya lima perseratus — di garis satu meter di papan, itu lima milimeter. Tidak mungkin murid di bangku belakang melihat mana yang lebih besar. Lebih parah lagi, kadang saya sendiri yang asal menandai, titik $0{,}45$ malah tergambar di kanan $0{,}5$ karena jarinya tergeser. Gambar yang seharusnya menolong justru menjadi sumber salah paham yang baru.

Dulu saya mencoba mengatasinya dengan zoom: "Anggap saja kita memperbesar bagian antara 0,4 dan 0,6." Tapi zoom buatan tangan tetap saja tidak presisi, dan murid punya hak untuk curiga: bagaimana saya tahu gambarnya tidak mengarang? Ketika saya mulai serius dengan TikZ, masalah ini justru menjadi salah satu target pertama saya. Garis bilangan untuk desimal menuntut dua janji yang harus ditepati bersamaan: skala yang benar, dan pemberian label yang tidak menipu.

## Menulis kodenya: skala yang dihitung, bukan dikira

Kode TikZ untuk keperluan ini sebenarnya pendek, tetapi setiap angkanya harus disengaja. Saya membuat garis bilangan 0 sampai 1 dengan skala 10 sentimeter, sehingga tiap sepersepuluh berjarak satu sentimeter dan tiap perseratus berjarak satu milimeter. Satuan gambar TikZ bisa diatur langsung: kalau saya tulis `x=1cm`, maka titik berkoordinat $(4.5, 0)$ benar-benar berada 4,5 cm dari titik nol. Ketelitian itu bukan bonus — itu syarat. Gambar bilangan yang skalanya tidak konsisten adalah pengkhianatan yang paling halus, karena bentuknya mirip gambar yang benar.

Bagian yang lebih penting dari kode itu sendiri adalah keputusan desainnya. Pertama, semua pembatas perseratus diberi garis kecil, tetapi hanya pembatas persepuluh yang diberi label angka — kalau seratus label seratus perseratus semuanya ditulis, gambar menjadi hutan angka dan malah tidak terbaca. Kedua, kedua titik yang dibandingkan diberi warna dan label berbeda: $0{,}5$ dengan lingkaran di atas garis, $0{,}45$ dengan lingkaran di bawah garis, supaya keduanya tidak bertumpuk dan tidak saling menutupi. Ketiga, bagian antara $0{,}4$ dan $0{,}6$ saya beri versi kedua gambar: garis bilangan yang di-zoom, dengan skala lima kali lebih besar. Di gambar kedua ini jarak $0{,}45$ ke $0{,}5$ menjadi lima sentimeter — mudah dilihat mata mana yang terletak lebih ke kanan.

Berikut potongan kode bagian penandaan titiknya:

![Garis bilangan 0 sampai 1 dengan skala perseratus yang digambar TikZ; titik 0,5 di atas garis dan 0,45 di bawahnya](garis-bilangan-desimal-penuh.png)

*Dua titik yang dibandingkan diberi label di sisi berlawanan supaya tidak bertumpuk.*


```latex
\begin{tikzpicture}[x=10cm]
  \draw[thick] (0,0) -- (1,0);
  % garis kecil tiap perseratus, label tiap persepuluh
  \foreach \i in {0,10,...,100}
    \draw (\i/100, 0.12) -- (\i/100, -0.12)
          node[below] {\pgfmathparse{\i/100}\pgfmathprintnumber{\pgfmathresult}};
  \foreach \i in {1,2,...,99}
    \draw (\i/100, 0.05) -- (\i/100, -0.05);
  % dua titik yang dibandingkan
  \fill[red!70!black] (0.45,0) circle (2pt)
        node[below=6pt] {$0{,}45$};
  \fill[teal] (0.5,0) circle (2pt)
        node[above=6pt] {$0{,}5$};
\end{tikzpicture}
```

Yang saya suka dari kode ini: tidak ada satu angka pun yang saya tulis dua kali. Koordinat titik dan nilai labelnya berasal dari perhitungan yang sama, sehingga mustahil labelnya mengatakan satu hal sementara letak titiknya bercerita hal lain. Kesalahan yang paling sering saya temui saat menyusunnya adalah lupa menulis `$0{,}45$` dengan tanda koma sebagai pemisah desimal gaya Indonesia — kalau lupa, gambar malah memakai titik, dan itu tidak sesuai dengan apa yang murid lihat di buku dan di ulangan mereka.

> 📎 **Berkas TikZ lengkap:** [garis-bilangan-desimal-tikz.tex](tex/garis-bilangan-desimal-tikz.tex) — siap kompilasi (butuh paket `tikz`).

![Bagian garis bilangan antara 0,4 dan 0,6 yang di-zoom lima kali; jarak 0,45 ke 0,5 kini terlihat jelas](garis-bilangan-desimal-zoom.png)

*Versi zoom: pada skala lima kali lipat, mata tidak perlu menebak lagi mana yang lebih besar.*

## Di kelas: gambar dulu, baru berdebat

Kegiatan yang sekarang jadi rutin saya adalah satu halaman latihan dengan tiga gambar garis bilangan yang skala perseratusnya sudah digambar TikZ, tanpa titik. Tugasnya bukan menghitung, melainkan menandai: tempatkan $0{,}07$, $0{,}5$, dan $0{,}62$; lalu tempatkan $0{,}4$ dan $0{,}41$ dan jawab mana yang lebih besar. Pasangan kedua ini sengaja saya pilih karena "41 lawan 4" adalah versi paling kejam dari miskonsepsi yang tadi — dan dengan garis perseratus di depan mata, murid melihat sendiri bahwa $0{,}41$ hanya sedikit di kanan $0{,}4$.

Ada satu momen yang tidak akan saya lupa. Seorang murid yang tadinya paling keras kepala soal "45 lebih besar dari 5" akhirnya berkata di tengah pekerjaannya, "Pak, berarti bacanya bukan empat puluh lima, ya? Berarti empat koma empat puluh lima — empat puluh lima perseratus." Saya hanya mengangguk. Kalimat itu tidak bisa saya paksa keluar dengan penjelasan; ia keluar sendiri setelah tangannya menggambar dan matanya melihat. Sesudah itu, soal bandingkan $0{,}09$ dengan $0{,}1$ — yang lagi-lagi "9 lawan 1" di mata yang salah baca — diselesaikannya sambil tersenyum, karena dia sudah punya gambar di kepala: sembilan perseratus itu hampir sampai ke sepuluh perseratus, tetapi belum.

Gambar TikZ seperti ini murah dibuat dan bisa dipakai berulang: di lembar kerja, di slide, di soal ulangan. Dan yang terpenting, ia menutup satu pintu keluar yang selama ini saya berikan tanpa sadar — pintu "mungkin juga gambarnya Pak yang salah". Ketika skalanya dihitung mesin, yang tersisa untuk dibahas di kelas hanya matematikanya.
