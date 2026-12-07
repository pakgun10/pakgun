---
title: "Jejaring yang Bisa Dilihat: Menggambar Graph dengan Titik dan Garis TikZ"
date: 2026-12-05T20:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Mengajar materi jejaring (graph) dengan gambar TikZ yang jujur: simpul, sisi, dan derajat yang bisa dihitung siswa sendiri."
featuredImage: "featured-image.webp"
tags: ["tikz", "graph", "jejaring", "geometri"]
categories: ["Matematika"]
math:
  enable: true
---

Minggu lalu, saat menemani antre di kantor pos, saya diam-diam memperhatikan peta rute pengiriman yang menempel di dinding. Titik-titik kecil menandai kantor cabang, garis-garis menghubungkan satu kantor ke kantor lain. Tidak ada jarak yang ditulis, tidak ada skala — yang penting hanya satu hal: kantor mana terhubung ke kantor mana. Tanpa sadar, saya sedang menatap sebuah gambar yang sebenarnya sudah sering saya ajarkan, tapi jarang saya angkat sebagai materi utama: gambar jejaring, atau di buku teks sering disebut *graph*.

<!--more-->

Saya sebut "graph" dengan hati-hati di kelas, karena murid-murid saya langsung teringat grafik fungsi. "Bapak, maksudnya seperti parabola?" tanya mereka. Akhirnya saya pakai istilah lain yang lebih netral: *gambar jejaring*. Titik-titiknya saya sebut **simpul**, garis penghubungnya saya sebut **sisi**. Begitu istilahnya berubah, reaksi kelas juga berubah — mereka tidak lagi mencari sumbu X dan Y yang memang tidak ada di gambar ini.

## Jejaring Ada di Sekitar Kita

Sebelum masuk ke gambar, saya biasanya mulai dari yang paling dekat: pertemanan di kelas. Saya tulis enam nama di papan, lalu tanya, "Siapa berteman dengan siapa?" Pelan-pelan, garis-garis mulai menghubungkan nama-nama itu. Gambar di papan berubah dari enam nama yang berdiri sendiri-sendiri menjadi sebuah jejaring yang hidup.

Dari gambar itu, pertanyaan-pertanyaan menarik muncul hampir tanpa saya suruh. Siapa yang paling banyak temannya? Anak-anak langsung menghitung garis yang menempel di tiap nama — dan di sini saya perkenalkan istilah **derajat**: banyaknya sisi yang keluar dari satu simpul. Siapa yang temannya paling sedikit? Cari simpul dengan derajat terkecil. Kalau dua anak tidak berteman langsung, tapi sama-sama berteman dengan Budi, mereka tetap bisa "berteman temannya Budi" — dan inilah awal yang bagus untuk membicarakan jalur dan keterhubungan.

Yang saya suka dari materi ini: tidak ada angka besar, tidak ada pecahan, tidak ada tanda kurung. Anak yang biasanya kewalahan di aljabar bisa jadi yang paling lincah di sesi jejaring. Saya pernah melihat murid yang biasanya diam di bangku belakang tiba-tiba maju dan menunjuk, "Kalau garis Danu ke Eka dihapus, Danu jadi cuma punya satu teman, Pak." Itu penalaran struktur yang murni, dan dia melakukannya dengan percaya diri.

## Menggambar Jejaring dengan TikZ

Sesampainya di rumah, gambar papan itu saya pindahkan ke lembar kerja dengan TikZ. Berbeda dengan menggambar geometri, di sini saya tidak berurusan dengan sudut dan panjang yang harus persis — tapi justru karena itu, ada jebakan halus: gambar jejaring yang asal-asalan bisa menyesatkan. Kalau dua simpul terlalu berdekatan, siswa mengira mereka "hampir berteman". Kalau garis sisi tidak jelas menyentuh simpulnya, siswa bingung itu garis tembus atau sisi. Jadi prinsipnya tetap sama dengan tulisan-tulisan TikZ saya sebelumnya: gambar harus jujur pada struktur yang dijelaskan.

Struktur dasarnya sederhana. Setiap simpul adalah lingkaran kecil, dan setiap sisi adalah segmen garis antara dua simpul. Dalam TikZ, saya menuliskannya begini:

```latex
\begin{tikzpicture}[
  simpul/.style={circle, draw=aksen, fill=bg,
                 line width=1.2pt, minimum size=22pt},
  garis/.style={draw=white!60!bg, line width=1pt}
]
  \node[simpul] (A) at (0,2.6) {};
  \node[simpul] (B) at (3,3.4) {};
  \node[simpul] (D) at (1.4,0.2) {};
  \draw[garis] (A) -- (B);
  \draw[garis] (A) -- (D);
  \draw[garis] (B) -- (D);
\end{tikzpicture}
```

Tiga hal yang menurut saya penting di kode ini. Pertama, setiap simpul diberi **nama internal** — `(A)`, `(B)`, `(D)` — sehingga sisi tidak perlu ditulis dengan koordinat mentah. Menulis `\draw (A) -- (B)` jauh lebih aman daripada menghitung koordinat dua titik; kalau saya geser posisi Budi, semua garis yang menempel padanya ikut bergeser dengan benar. Ini persis pelajaran yang sama seperti saat saya menggambar diagram panah relasi: biarkan TikZ yang menjaga hubungan antartitik, jangan otak kita.

Kedua, gaya (style) simpul dan garis didefinisikan sekali di awal. Kalau saya ingin semua simpul lebih besar, saya cukup mengubah satu angka di style `simpul`, bukan mengejar enam lingkaran satu per satu.

Ketiga, label nama tidak saya tempatkan di dalam lingkaran, melainkan dengan posisi relatif: `\node[teks, above=6pt of B] {Budi};` — memanfaatkan pustaka `positioning`. Labelnya jadi selalu rapi di atas simpul, berapapun gesernya. Untuk simpul yang letaknya di bawah, labelnya `below`, seperti pada Danu, Eka, dan Fajar.

Hasil lengkapnya bisa dilihat di gambar berikut — enam simpul bernama, sembilan sisi, dan derajat tiap simpul yang bisa dihitung langsung oleh siswa:

![Gambar jejaring pertemanan: simpul dan sisi.](jejaring-pertemanan.png)

Dari gambar itu, lembar kerja siswa saya isi dengan pertanyaan sederhana tapi bercabang. Berapa derajat Budi? (Mereka menghitung: ada garis ke Sari, ke Citra, ke Danu, ke Eka — empat.) Siapa yang derajatnya sama dengan Budi? Apakah ada dua jalur berbeda dari Sari ke Fajar? Pertanyaan terakhir ini favorit saya, karena jawabannya memaksa siswa menelusuri gambar, bukan menghafal.

## Derajat yang Menjumlah Diri Sendiri

Ada satu kesimpulan kecil yang selalu saya simpan untuk penutup pelajaran. Kalau semua derajat dijumlahkan, hasilnya selalu **dua kali banyaknya sisi**. Di gambar kami: derajat Sari 2, Budi 4, Citra 3, Danu 3, Eka 4, Fajar 2 — jumlahnya 18, dan memang sisinya sembilan, karena $2 \times 9 = 18$.

$$2 \times 9 = 18$$

Saya tidak menjelaskannya dengan istilah "gagasan tangan jabat tangan" yang kering; versi kelasnya lebih sederhana. Setiap sisi punya dua ujung, dan setiap ujung dihitung sekali oleh simpul yang menempel padanya. Jadi tiap sisi menyumbang satu pada dua simpul sekaligus — makanya jumlah derajat selalu genap dua kali jumlah sisi. Saya minta satu siswa memeriksa gambar di lembar kerjanya, hitung lagi satu per satu, dan setiap kali cocok, ada decak kagum kecil di kelas. Pola yang berlaku tanpa kecuali itu, bagi anak kelas VIII, terasa seperti mereka baru menemukan hukum alam sendiri.

Kalau ada waktu sisa, saya lempar tantangan: "Gambarlah jejaring tempat semua orang punya tepat tiga teman." Mereka mencoba, gagal, mencoba lagi — dan di kelas yang beruntung, ada yang sadar bahwa dengan lima orang, jumlah derajatnya pasti $5 \times 3 = 15$, angka ganjil, padahal jumlah derajat harus genap. Itu belum tentu materi kurikulum, tapi proses berpikirnya jauh lebih berharga daripada lima soal hitung.

## Penutup: Gambar yang Tidak Butuh Skala

Dari semua gambar TikZ yang pernah saya buat untuk kelas, gambar jejaring mungkin yang paling "santai" — tidak ada busur derajat, tidak ada skala, tidak ada jarak yang wajib benar. Tapi justru kesantaian itu yang membuatnya jujur: yang penting dari gambar ini hanya siapa terhubung dengan siapa, dan TikZ menjaga hal itu dengan setia lewat penamaan simpul dan garis antarnama.

Dan seperti biasa, keuntungan terbesarnya ada pada berkas yang bisa dipakai ulang. Tahun depan, kalau sesi jejaring ini saya ajarkan lagi, saya tinggal mengganti nama-nama simpul dengan nama murid-murid yang baru — dan gambar di lembar kerja langsung terasa seperti kelas mereka, bukan kelas yang sudah lulus.

> 📎 **Berkas TikZ lengkap:** [menggambar-jejaring-graph-dengan-tikz.tex](tex/menggambar-jejaring-graph-dengan-tikz.tex) — siap kompilasi (butuh paket `tikz`).
