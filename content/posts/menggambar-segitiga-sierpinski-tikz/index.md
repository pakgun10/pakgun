---
title: "Menggambar Segitiga Sierpinski dengan TikZ: Fraktal dari Tiga Titik dan Satu Perintah Rekursi"
date: 2026-11-29T20:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Segitiga Sierpinski terlihat rumit, tapi hanya lahir dari tiga titik dan satu aturan yang diulang. Di artikel ini saya menggambar fraktal itu dengan TikZ — dan memakainya untuk menjelaskan apa itu rekursi kepada murid."
featuredImage: "featured-image.webp"
tags: ["tikz", "fraktal", "rekursi", "pola bilangan", "bahan ajar"]
categories: ["Matematika"]
math:
  enable: true
---

Ada satu gambar yang selalu saya ingat dari majalah sains bekas yang saya beli waktu SMA: segitiga besar yang kalau diperhatikan lama-lama ternyata terdiri dari segitiga-segitiga kecil, dan segitiga kecil itu lagi-lagi terdiri dari segitiga yang lebih kecil, terus begini sampai mata saya yang menyerah. Namanya segitiga Sierpinski. Waktu itu saya pikir menggambar bentuk seperti itu pasti butuh komputer canggih dan program yang panjangnya beberapa halaman. Ternyata setelah saya bisa sedikit memakai TikZ, saya sadar sesuatu yang justru lebih mengejutkan: gambar itu cukup dari tiga titik dan satu aturan yang diulang.

Minggu lalu saya akhirnya membawa gambar itu ke kelas VIII, saat kita sedang membahas pola bilangan. Bukan sebagai materi wajib — fraktal memang tidak ada di buku paket SMP — tetapi sebagai penutup bab yang saya rancang untuk satu tujuan: membuat murid melihat bahwa matematika bisa memunculkan bentuk yang indah dari aturan yang sangat sederhana.

<!--more-->

## Satu aturan, diulang terus

Cara membuat segitiga Sierpinski sebenarnya bisa dijelaskan dalam dua kalimat. Pertama, gambar segitiga apa saja — misalnya segitiga sama sisi dengan titik sudut $A$, $B$, dan $C$. Kedua, bagi segitiga itu menjadi empat segitiga kecil yang sama dengan menghubungkan titik tengah ketiga sisinya, lalu buang segitiga yang di tengah. Selesai? Belum. Sekarang lakukan hal yang sama pada setiap segitiga kecil yang tersisa. Dan lagi pada segitiga yang lebih kecil. Dan terus.

![Empat tahap pertama iterasi segitiga Sierpinski](tahap-iterasi.png)

Pada iterasi pertama, satu segitiga menjadi tiga segitiga yang tersisa. Pada iterasi kedua, setiap segitiga tadi menjadi tiga lagi — jadi sembilan. Iterasi ketiga: dua puluh tujuh. Kalau di iterasi ke-$n$ jumlah segitiga terkecil yang berwarna adalah $S_n$, maka berlaku:

$$S_n = 3^n$$

Bagian ini yang paling saya suka saat mengajarkannya. Tiga pangkat $n$ bukan sekadar rumus yang muncul dari mana-mana; murid bisa menghitungnya sendiri dengan menelusuri gambar, satu segitiga per segitiga. Anak yang biasanya mengantuk saat bab pola bilangan justru sibuk menghitung: "Pak, kalau iterasi sepuluh berapa banyak segitiganya?" Jawaban $3^{10} = 59049$ membuat mereka terdiam sebentar — banyaknya segitiga tumbuh lebih cepat daripada yang imajinasi mereka tangkap.

Ada juga hitungan yang lebih menarik lagi untuk dibagikan: luas. Setiap iterasi membuang tepat seperempat dari luas yang tersisa, jadi luas yang tertinggal setelah iterasi ke-$n$ adalah $\left(\frac{3}{4}\right)^n$ dari luas semula. Angka ini mengecil terus, mendekati nol, tapi tidak pernah habis. Bentuknya tetap ada, luasnya lenyap. Ketika saya menyebutkan ini di kelas, ada murid yang menjawab, "Jadi gambarnya seperti bayangan?" Saya tidak pernah menemukan analogi yang lebih tepat dari yang itu.

## Menerjemahkan rekursi ke TikZ

Untuk membawa gambar ini ke TikZ, saya mulai dari cara berpikir yang sama dengan cara mengajarkannya: jangan berpikir tentang seluruh gambar, pikirkan satu langkahnya saja. Satu langkah di TikZ hanya butuh menghitung titik tengah, dan untuk itu pustaka `calc` sudah menyediakan sintaks yang pas:

```latex
\coordinate (mAB) at ($(A)!0.5!(B)$);
```

Baris ini berbunyi: buat titik bernama `mAB` yang letaknya tepat di tengah antara `A` dan `B`. Kalau kita punya tiga titik sudut, tiga baris seperti ini memberi kita ketiga titik tengahnya, dan dari situ segitiga tengah yang "dibuang" tinggal diwarnai dengan warna latar:

```latex
\fill[bgdark] (mAB) -- (mBC) -- (mCA) -- cycle;
```

Supaya tidak menggambar manual berulang-ulang, langkah ini dibungkus menjadi satu perintah bernama `\sierp` yang menerima empat argumen: kedalaman iterasi dan tiga titik sudut. Isinya persis aturan dua kalimat di atas: kalau kedalaman sudah nol, warnai segitiganya kuning; kalau masih di atas nol, hitung titik tengah, buang segitiga tengah, lalu panggil dirinya sendiri untuk tiga segitiga yang tersisa. Struktur seperti ini namanya rekursi — sebuah perintah yang memanggil dirinya sendiri dengan masukan yang sedikit lebih kecil, sampai kondisi berhenti tercapai.

Kejujuran saya di sini: versi pertama yang saya tulis tidak langsung jalan. TikZ punya selera tersendiri soal kapan sebuah angka dianggap bilangan bulat, dan ekspansi makro di dalam jalur gambar punya aturan yang tidak selalu intuitif. Percobaan pertama saya menghasilkan segitiga yang robek jadi dua garis tipis; percobaan kedua menghasilkan satu titik kuning kecil di pojok. Saya akhirnya mengambil jalan yang lebih tenang: menghitung semua segitiga terkecil secara rekursif dengan Python, lalu menuliskan hasilnya sebagai rangkaian perintah `\fill` yang polos di berkas `.tex`. Gambar di artikel ini tetap lahir dari kompilasi LaTeX sungguhan — hanya saja rekursinya saya selesaikan di luar, dan TikZ saya pakai untuk apa yang paling dia pintar: menempatkan titik dan mewarnai bentuk dengan tepat.

Saya sebutkan pengalaman gagal ini di artikel karena memang itulah bagian yang saya alami, dan mungkin juga yang akan Bapak/Ibu alami kalau pertama kali mencoba. Rekursi itu konsep yang jujur tapi galat: salah sedikit di kondisi berhenti, dan gambar tidak mengeluh — dia hanya menggambar hal yang salah dengan sangat patuh.

> 📎 **Berkas TikZ lengkap:** [segitiga-sierpinski.tex](tex/segitiga-sierpinski.tex) — siap kompilasi (butuh paket `tikz`).

## Di kelas: menghitung, menebak, lalu diam

Kegiatan di kelas saya sengaja sederhana. Murid mendapat lembar berisi segitiga besar kosong dan garis-garis bantu titik tengah, lalu diminta mewarnai sendiri iterasi kedua dan ketiga dengan pensil. Tidak ada komputer di depan mereka — komputernya tangan mereka sendiri.

Ada tiga hal yang saya tunggu muncul, dan ketiganya muncul. Pertama, miskonsepsi klasik tentang titik tengah: beberapa murid membagi sisi menjadi tiga, bukan dua, karena mengira segitiga kecilnya "tiga buah" berarti sisinya dibagi tiga. Momen ini justru emas untuk membahas ulang arti titik tengah — bukan dari definisi, tapi dari gambar mereka sendiri yang jadi timpang. Kedua, murid menemukan sendiri bahwa jumlah segitiga selalu kelipatan tiga sebelum saya menuliskan $3^n$ di papan. Ketiga, dan ini favorit saya: seorang murid bertanya apakah kalau iterasinya diulang "sejuta kali" gambar itu jadi titik. Pertanyaan itu membuka pembicaraan singkat tentang sesuatu yang mendekati tanpa pernah sampai — dan saya membiarkan pertanyaan itu menggantung sebagai bekal nanti di jenjang berikutnya.

## Kenapa fraktal layak masuk jam matematika SMP

Saya paham fraktal bukan kompetensi kurikulum. Tetapi dari sudut pandang guru, segitiga Sierpinski menggabungkan banyak hal yang justru sedang kami ajarkan: titik tengah segmen garis, pola bilangan dan barisan, luas bangun datar, dan yang paling langka di kelas matematika — estetika. Murid melihat bahwa aturan yang membosankan ("hubungkan titik tengah") kalau diulang dengan disiplin bisa menghasilkan sesuatu yang mereka mau foto dan simpan.

Dan bagi saya pribadi, menggambar fraktal dengan TikZ ada rasa puasnya tersendiri. Gambar yang dulu hanya bisa saya lihat di majalah bekas, sekarang bisa saya panggil dengan beberapa baris kode dan saya bawa masuk kelas minggu depannya. Tiga titik, satu perintah yang memanggil dirinya sendiri, dan sebuah bentuk yang tidak pernah selesai — mungkin memang begitu cara matematika bercerita.
