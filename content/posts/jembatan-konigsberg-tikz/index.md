---
title: "Jembatan Königsberg dan Lahirnya Teori Graf: Tujuh Jembatan yang Tidak Bisa Dilintasi Sekali Jalan"
date: 2026-12-08T16:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Kisah tujuh jembatan di Königsberg yang dijawab Euler, dan bagaimana saya membawanya ke kelas SMP dengan gambar TikZ yang jujur pada struktur grafnya."
featuredImage: "featured-image.png"
tags:
  - TikZ
  - Teori Graf
  - Matematika Rekreasi
categories:
  - Matematika
math:
  enable: true
---

Ada satu pertanyaan yang sejak lama saya ingin tanyakan di kelas, tapi selalu saya tunda karena belum menemukan cara menyampaikannya dengan benar. Pertanyaannya sederhana: apakah ada jalan untuk berjalan melintasi *semua* jembatan di sebuah kota, persis satu kali untuk setiap jembatan, lalu selesai?

Pertanyaan itu bukan karangan saya. Dia adalah pertanyaan yang mengganggu warga Königsberg pada abad ke-18, dan jawabannya — yang diberikan Leonhard Euler pada 1736 — dianggap banyak orang sebagai kelahiran teori graf. Masalah yang lahir dari peta kota lama ternyata menjadi fondasi bagi ilmu yang sekarang mendasari jejaring sosial, rute pengiriman paket, peta jalan di ponsel kita, sampai algoritma pencarian di internet. Dan anehnya, untuk menjawabnya, kota itu sendiri tidak perlu digambar dengan peta yang akurat. Cukup empat titik dan tujuh garis.

<!--more-->

## Kisah Singkat dari Kota yang Punya Sungai

Königsberg (sekarang Kaliningrad) terbelah oleh sungai Pregel. Ada empat daratan: dua pulau di tengah sungai, satu tepian utara, dan satu tepian selatan. Untuk memudahkan cerita di kelas, saya menamai mereka A (utara), B (selatan), C (pulau tengah), dan D (pulau timur). Tujuh jembatan menghubungkan keempatnya: dua jembatan dari A ke C, dua dari B ke C, satu dari A ke D, satu dari B ke D, dan satu dari C ke D.

Warga kota itu punya kebiasaan berjalan sore. Dari kebiasaan itu muncul taruhan kecil: bisakah seseorang berjalan melintasi ketujuh jembatan tanpa satu jembatan pun dilewati dua kali? Berminggu-minggu mereka mencoba rute yang berbeda-beda, dan selalu gagal. Sampai akhirnya surat sampai ke Euler.

Yang saya suka dari cerita ini adalah cara Euler berpikir. Dia tidak mencoba menyusun rute yang mungkin satu per satu — jumlahnya memang banyak, dan mencoba semuanya itu melelahkan. Yang dia lakukan justru lebih sederhana: dia menyadari bahwa peta yang akurat tidak penting. Panjang jembatan, bentuk pulau, lebar sungai — semuanya bisa dibuang. Yang tersisa hanyalah sesuatu yang terhubung ke sesuatu. Empat daratan menjadi empat titik, tujuh jembatan menjadi tujuh garis. Lahir-lah yang sekarang kita sebut *graf*.

{{< figure src="diagram-konigsberg.png" caption="Model Königsberg sebagai graf: empat daratan sebagai simpul, tujuh jembatan sebagai sisi. Bukan peta, tapi memuat semua informasi yang penting." >}}

## Derajat: Satu Angka yang Menentukan Segalanya

Setelah graf terbentuk, Euler melihat sesuatu yang lebih penting dari rute. Dia memperhatikan berapa banyak garis yang menempel pada setiap titik. Angka ini sekarang disebut *derajat*. Di graf Königsberg, derajatnya begini: A terhubung ke tiga jembatan ($a_1$, $a_2$, dan $c$) sehingga derajatnya 3. B juga 3. C menempel pada lima jembatan ($a_1$, $a_2$, $b_1$, $b_2$, dan $d$) sehingga derajatnya 5. D menempel pada tiga, derajatnya 3.

Jadi derajat keempat titik adalah 3, 5, 3, dan 3 — semuanya *ganjil*.

Di sinilah teorema Euler yang elegan. Untuk bisa melintasi setiap sisi persis satu kali dalam satu putaran yang kembali ke titik awal (*sirkuit Euler*), semua titik harus berderajat genap. Untuk sekadar melintasi semua sisi sekali jalan tanpa harus kembali (*lintasan Euler*), tepat dua titik boleh berderajat ganjil — satu menjadi titik mulai, satu menjadi titik akhir. Kalau ada lebih dari dua titik ganjil, tidak ada harapan sama sekali.

Königsberg punya empat titik ganjil. Maka jawabannya tegas: tidak bisa. Bukan karena rute yang dicoba warga belum kebetulan tepat, tapi karena *struktur* kotanya memang melarang. Empat juta percobaan pun tidak akan mengubahnya. Inilah yang membuat saya jatuh cinta pada masalah ini: jawabannya tidak dicari dengan mencoba, tapi dengan melihat.

Ada satu keindahan kecil lagi di balik teorema ini: jumlah seluruh derajat dalam graf selalu genap, karena setiap sisi selalu menyumbang 1 derajat ke dua titik sekaligus. Akibatnya, jumlah titik berderajat ganjil dalam graf mana pun *selalu berjumlah genap*. Graf dengan tepat satu titik ganjil tidak pernah ada. Saya suka menyebut ini sebagai "aturan keadilan" — jumlah pengganggu selalu bisa dibagi dua.

## Membawanya ke Kelas

Saya memberi masalah ini di salah satu kelas IX, sebagai penutup setelah bab peluang — bukan karena ada hubungan langsung di kurikulum, tapi karena saya ingin murid merasakan momen "mencoba, gagal, lalu berpikir". Saya tidak langsung menggambar graf. Saya menggambar peta sederhana di papan: empat bentuk daratan dan tujuh garis jembatan, lalu membagi kelas jadi kelompok dan meminta mereka mencari rutenya di kertas.

Sepuluh menit pertama seru. Setiap kelompok punya versi rute masing-masing, dan setiap versi selalu berakhir sama: satu atau dua jembatan tersisa, dan tidak ada jalan kembali ke sana. Ada kelompok yang mencoba "menipu" dengan melewati jembatan di tengah-tengah lalu berbalik — saya ingat anaknya tahu dia curang dan tertawa sendiri saat tertangkap.

Lalu saya lakukan hal yang selalu ingin saya lakukan di kelas: saya hapus peta itu dan ganti dengan empat lingkaran dan tujuh garis. "Pulau, sungai, bentuk daratan — hilang semua. Yang tersisa cuma ini." Awalnya ada yang protes, "Lho, peta kok jadi begini?" Tapi justru setelah gambar disederhanakan, diskusi bergeser dari "rute mana yang harus dicoba" ke pertanyaan yang jauh lebih matang: *apa yang membuat rute itu mustahil?*

Saat itu pula seorang murid bernama Rafi menghitung sendiri garis yang menempel di tiap lingkaran dan berkata pelan, "Semua ganjil, Pak." Dia belum tahu istilah derajat, tapi dia sudah menemukan invarian yang dicari Euler lebih dari dua abad lalu. Saya cuma menegaskan penemuan dia di papan dan memberi nama untuknya. Momen seperti itu tidak bisa saya rencanakan, tapi bisa saya *persiapkan* — dan gambar yang tepat adalah salah satu caranya.

## Menggambar Graf yang Jujur dengan TikZ

Seperti biasa di blog ini, saya menuliskan gambar yang saya pakai dengan TikZ. Graf seperti ini sebenarnya sangat ramah untuk pemula: tidak ada koordinat presisi yang rumit, tidak ada kurva yang harus dihitung. Hanya `\node` untuk titik dan `\draw` untuk garis.

Bagian yang butuh ketelitian justru jembatan ganda A–C dan B–C. Kalau saya menggambar dua garis lurus antara dua titik yang sama, mereka akan menimpa satu sama lain dan terlihat seperti satu jembatan saja. Solusinya memakai `to[bend]` agar dua sisi antara titik yang sama berbeda kelengkungan:

```latex
\draw[jembatan] (A.310) to[bend left=24] (C.140);
\draw[jembatan] (A.230) to[bend right=24] (C.160);
```

Angka seperti `A.310` adalah *posisi pada lingkaran node* — 310 derajat berarti garis keluar dari titik A di arah jam 5, bukan dari pusat lingkarannya. Trik kecil ini membuat jembatan tidak menembus lingkaran A dan C, dan label $a_1$, $a_2$ bisa diletakkan di antara kedua busur tanpa menumpuk. Label jembatan saya beri latar tipis (`fill`) supaya tetap terbaca saat garis jembatan lewat di belakangnya.

Satu hal yang saya jaga: gambar di artikel ini harus *setia* pada graf yang dibahas. Derajatnya benar (A: 3, B: 3, C: 5, D: 3), jembatan ganda benar, labelnya pas dengan penamaan di teks. Seperti pelajaran lama saya soal gambar soal yang tidak boleh mengelabui — gambar graf yang salah derajatnya akan merusak seluruh penalaran.

## Penutup: Ketika Jawaban Bukan Hasil Menghitung

Yang membuat saya terus kembali ke Königsberg adalah nada akhir ceritanya. Warga kota itu selama bertahun-tahun mencari jawaban dengan kaki — berjalan, mencoba, berharap. Euler menjawabnya dengan mata — melihat struktur dan membaca angka yang menempel di tiap titik. Pergeseran dari *mencoba* ke *melihat* itulah, menurut saya, inti dari apa yang kita sebut penalaran matematis, dan itulah pengalaman yang saya incar saat Rafi berkata "semua ganjil".

Masalah ini juga jujur secara historis: teori graf yang lahir dari pertanyaan sore hari di tepi sungai sekarang dipakai untuk merancang rute truk, menganalisis jejaring sosial, sampai mencari jalan tercepat di aplikasi peta. Murid-murid saya biasanya terkejut kalau tahu aplikasi navigasi di ponsel ayahnya bekerja dengan "titik dan garis" yang sama seperti yang baru saja mereka gambar.

Kalau Bapak/Ibu ingin mencoba di kelas, saya sarankan memberi peta dulu tanpa graf. Biarkan murid frustrasi sedikit — frustrasi yang sehat. Lalu sederhanakan gambar bersama-sama, dan tunggu siapa yang pertama menghitung garis-garisnya. Tidak perlu menyebut kata "teori graf" sampai mereka menemukannya sendiri; setelah itu, nama Euler tinggal diceritakan sebagai penutup yang manis.

> 📎 **Berkas TikZ lengkap:** [jembatan-konigsberg-tikz.tex](tex/jembatan-konigsberg-tikz.tex) — siap kompilasi (butuh paket `tikz`).
