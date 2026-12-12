---
title: "Algoritma Euclid yang Digambar dengan TikZ: Persegi Terbesar yang Mengisi Persegi Panjang"
date: 2026-11-30T20:30:00+07:00
draft: false
authors: ["Gunanto"]
description: "Mengajarkan FPB lewat algoritma Euclid dan menggambar prosesnya dengan TikZ, supaya siswa melihat dari mana angka terakhir itu datang."
featuredImage: "featured-image.webp"
tags: ["TikZ", "FPB", "Algoritma Euclid", "Bilangan"]
categories: ["Matematika"]
math:
  enable: true
---

Ada satu momen yang setiap tahun selalu terulang di kelas saya. Kita sedang membahas FPB, dan sebuah murid mengangkat tangan dengan wajah jujur: "Pak, kalau faktornya sudah ketemu lewat pohon faktor, kenapa harus belajar cara lain?" Pertanyaan itu tidak pernah saya jawab enteng. Karena jujur saja, pohon faktor memang cukup. Untuk angka-angka kecil di buku paket, pohon faktor selalu menang dalam hal kecepatan.

Masalahnya, dunia tidak selalu memberi kita angka 24 dan 36. Suatu hari siswa akan bertemu dua bilangan yang besar dan tidak rajin difaktorkan, dan di titik itu mereka butuh alat yang lain. Alat itu sudah ada sejak lebih dari dua ribu tahun lalu, dan namanya algoritma Euclid.

<!--more-->

## Dari Pertanyaan yang Terdengar Sederhana

Tahun lalu saya mencoba jalur yang berbeda. Sebelum menyebut kata "algoritma", saya menggambar di papan sebuah persegi panjang berukuran 21 satuan kali 15 satuan. Lalu saya bawa satu soal yang terdengar seperti teka-teki:

> Kalau kita ingin menutup seluruh persegi panjang ini dengan ubin persegi yang semuanya sama besar, dan ubinnya harus sebesar-besarnya, berapa sisi ubin yang pas?

Kelas jadi ramai dengan tebakan. Ada yang bilang 5, ada yang bilang 7, ada yang berani menebak 3. Kami coba satu per satu di gambar. Ubin 7? Pas sekali di sisi 21, tapi 15 dibagi 7 menyisakan sisa — tidak bisa menutup rapi. Ubin 5 juga gagal dengan alasan yang serupa. Ubin 3 ternyata bisa, dan setelah dicek, memang tidak ada yang lebih besar dari 3 yang bisa.

Saya tulis di papan: sisi ubin terbesar itu adalah FPB dari 21 dan 15. Wajah-wajah di kelas berubah. FPB yang tadinya sekadar latihan pohon faktor tiba-tiba punya arti fisik — dia sisi ubin nyata yang bisa digambar.

![](euclid-dua-jalan.png)

*Gambar 1. Dua jalan menuju FPB yang sama: pembagian bersusun dan blok persegi yang mengisi.*

## Lalu Bagaimana Cara Menemukannya Tanpa Menebak?

Nah, di sinilah algoritma Euclid masuk. Ide dasarnya sederhana sekali sampai sering saya kaget kenapa tidak diajarkan lebih awal: kalau persegi terbesar yang mengisi persegi panjang $21 \times 15$ itu ada, maka ia juga harus bisa mengisi sisa persegi panjang yang lebih kecil di dalamnya.

Coba lihat. Persegi panjang $21 \times 15$ bisa kita isi satu persegi $15 \times 15$. Sisanya strip kecil berukuran $6 \times 15$. Persegi panjang $6 \times 15$ itu bisa diisi dua persegi $6 \times 6$. Sisanya persegi kecil $3 \times 3$. Dan persegi $3 \times 3$ mengisi dirinya sendiri tanpa sisa — perjalanan berhenti.

Angka 3 itulah jawabannya. Tanpa pohon faktor, tanpa menebak ubin di papan.

Dalam bentuk pembagian, cerita yang sama terdengar seperti ini:

$$21 = 1 \times 15 + 6$$
$$15 = 2 \times 6 + 3$$
$$6 = 2 \times 3 + 0$$

FPB-nya adalah pembagi terakhir sebelum sisa menjadi nol. Siswa yang sudah pernah melihat gambar persegi-nya biasanya langsung mengangguk: "Oh, jadi 3 itu kotak paling kecil yang tersisa." Hubungan antara prosedur dan gambar terbentuk.

## Menggambar Prosesnya dengan TikZ

Supaya siswa bisa melihat proses ini bukan hanya di papan yang terhapus besok pagi, saya membuat versi gambarnya dengan TikZ. Kuncinya cuma satu: skala. Kalau saya setiap satu satuan = 0.42 cm, maka persegi $15 \times 15$ otomatis lebih besar dari persegi $6 \times 6$, dan semua proporsinya jujur.

```latex
\begin{tikzpicture}[x=0.42cm,y=0.42cm]
  \draw[putih,very thick] (0,0) rectangle (21,15);
  \fill[aksen!35] (0,0) rectangle (15,15);
  % sisa 6 x 15 -> dua persegi 6 x 6
  \fill[biru!35] (15,9) rectangle (21,15);
  \fill[biru!35] (15,3) rectangle (21,9);
  % sisa 3 x 3 -> dua persegi 3 x 3
  \fill[aksen] (15,0) rectangle (18,3);
  \fill[aksen!55] (18,0) rectangle (21,3);
\end{tikzpicture}
```

Potongan di atas sengaja saya ringkas; berkas lengkapnya yang siap kompilasi ada di tautan bawah. Yang ingin saya tonjolkan di sini adalah bagaimana koordinat di TikZ mengikuti logika algoritmanya sendiri. Persegi pertama menempel di pojok kiri bawah, mulai dari $(0,0)$ sampai $(15,15)$. Sisa $6 \times 15$ tinggal di sebelah kanan, dari $x=15$ sampai $x=21$. Di dalam sisa itu, dua persegi $6 \times 6$ ditumpuk dari atas. Dan sisa terakhir, dua persegi $3 \times 3$, duduk persis di bawahnya.

![](euclid-persegi.png)

*Gambar 2. Persegi panjang $21 \times 15$ yang diisi bertahap: satu persegi $15\times15$, dua persegi $6\times6$, lalu dua persegi $3\times3$ — sisa terakhir tanpa sisa.*

Ada satu kebiasaan yang saya pakai setiap kali menggambar soal geometri: ukuran di gambar harus jujur pada angka di soal. Kalau persegi $3\times3$ saya gambar lebih besar dari persegi $6\times6$, siswa yang teliti akan bingung, dan siswa yang kurang teliti akan menyerap gambar yang salah tanpa sadar. Dengan koordinat bersatuan seperti di atas, kejujuran itu datang gratis.

## Kenapa Ini Layak Satu Pelajaran

Beberapa tahun lalu saya mungkin akan menyebut algoritma Euclid sebagai materi "bonus" — bagus untuk siswa yang cepat, tidak wajib untuk yang lain. Pengalaman mengajarnya mengubah pendapat saya.

Pertama, algoritma ini melatih sesuatu yang jarang tersentuh di materi lain: berhenti di kondisi yang tepat. Siswa harus paham kapan berhenti — saat sisa nol — dan kenapa jawabannya adalah pembagi terakhir, bukan sisa terakhir. Kesalahan klasik yang muncul di ulangan adalah siswa menjawab sisa terakhirnya. Ketika saya tunjukkan kembali gambar persegi-nya, mereka bisa memperbaiki sendiri jawabannya tanpa saya yang mengoreksi. Itu tanda pemahaman, bukan hafalan.

Kedua, ini pintu masuk yang enak ke ide "algoritma" sebelum mereka ketemu istilah itu di pelajaran informatika. Prosedur yang sama diulang, hasilnya dipakai untuk langkah berikutnya, dan ada kondisi berhenti yang jelas. Saya tidak perlu menyebut kata flowchart atau pseudocode; pengalaman menara persegi yang menyusut itu sudah menanamkan idenya.

Ketiga — dan ini yang paling sering saya syukuri — algoritma ini mengubah hubungan siswa dengan soal bilangan besar. Kelas saya pernah mencoba FPB dari 2024 dan 1024 dengan cara ini. Menebak ubinnya mustahil, pohon faktornya mengerikan, tapi pembagian bersusunnya cuma tiga baris. Ada satu murid yang bilang, "jadi matematikanya tuh nemu jalan pintas, ya, Pak." Saya tidak punya kalimat penutup yang lebih bagus dari itu.

## Catatan Praktis di Kelas

Kalau Bapak/Ibu mau mencoba, beberapa hal kecil yang saya pelajari dari dua kali mengajarkan ini:

- Mulailah dari bilangan yang gambarnya muat di papan, seperti 21 dan 15 atau 24 dan 15. Siswa perlu melihat persegi-nya dulu sebelum percaya pada pembagiannya.
- Minta siswa yang menebak ubin 7 atau 5 menggambar kegagalannya sendiri. Menyaksikan sisa yang tidak nol itu lebih meyakinkan daripada mendengar penjelasan bahwa sisa tidak nol.
- Latihan soalnya bisa satu-dua saja. Dua bilangan besar untuk algoritma, satu bilangan kecil untuk kembali ke gambar. Kualitas diskusi lebih penting daripada jumlah soal.

Saya sendiri terkejut betapa lamanya alat ini sudah ada. Euclid menuliskannya sekitar 300 tahun sebelum masehi, jauh sebelum ada kertas milimeter, komputer, atau tentu saja TikZ. Tapi idenya sama persis dengan yang kami gambbar murid-murid saya di papan: isi dengan persegi terbesar, lihat sisanya, ulangi. Kadang matematika yang paling tahan lama memang yang paling sederhana gambarnya.

Dan setiap kali tahun ajaran baru dimulai dan FPB muncul lagi di jadwal, saya tidak lagi memulainya dengan definisi. Saya mulai dari papan, satu persegi panjang $21 \times 15$, dan pertanyaan tentang ubin. Sisanya — termasuk prosedur yang sudah berumur dua ribu tahun — biarkan siswa yang menemukan sendiri.

> 📎 **Berkas TikZ lengkap:** [gambar-euclid.tex](tex/gambar-euclid.tex) — siap kompilasi (butuh paket `tikz`).
