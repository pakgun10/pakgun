---
title: "Diagram Titik: Menghitung Satu Siswa Satu Titik"
date: 2026-12-04T20:30:00+07:00
draft: false
authors: ["Gunanto"]
description: "Menggambar diagram titik (dot plot) sederhana dengan TikZ untuk data ulangan kelas — grafik statistika yang paling jujur karena satu titik memang satu siswa."
featuredImage: "featured-image.png"
tags: ["tikz", "statistika", "diagram titik", "dot plot"]
categories: ["Matematika"]
math:
  enable: true
---

Ada satu momen di kelas VIII bulan lalu yang sampai sekarang masih saya senyumi. Baru saja selesai ulangan harian tentang data dan statistika, saya belum mengoreksi apa-apa, dan seorang siswa bertanya, "Pak, nilainya susah nggak?" Saya belum tahu jawabannya. Tapi alih-alih menjawab, saya ambil spidol dan di papan tulis saya tulis keenam nilai yang sudah saya ingat di kepala: 5, 6, 6, 7, 7, 7, 8, 8, 8, 8, 9, 9, 10.

Lalu di atas setiap angka, saya gambar titik. Satu titik untuk setiap siswa yang dapat nilai itu. Kelas jadi hening sebentar — lalu mereka sendiri yang menyimpulkan, "Pak, nilai 8 paling banyak!" Belum ada rumus, belum ada tabel frekuensi, belum ada istilah apa pun. Hanya titik-titik di papan. Dan data sudah bercerita.

<!--more-->

Sejak hari itu, saya makin yakin bahwa diagram titik (*dot plot*) adalah grafik statistika yang paling jujur untuk dipertunjukkan pertama kali kepada siswa SMP. Kenapa jujur? Karena diagram titik tidak menyembunyikan apa pun. Setiap titik adalah satu siswa, satu kejadian, satu data. Diagram batang sudah mengelompokkan, histogram sudah mengurung dalam interval, diagram lingkaran sudah mengubah orang jadi persen. Diagram titik tidak. Ia cuma menunjuk: kamu yang ini, kamu yang ini, kamu yang ini.

## Dari Data Mentah ke Gambar

Datanya sederhana, ulangan satu kelas kecil:

$$5,\ 6,\ 6,\ 7,\ 7,\ 7,\ 8,\ 8,\ 8,\ 8,\ 9,\ 9,\ 10$$

Kalau ditabelkan, jadilah tabel frekuensi yang biasa saya ajarkan di Kelas VIII:

| Nilai | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|
| Frekuensi | 1 | 2 | 3 | 4 | 2 | 1 |

Tabel ini bagus untuk menghitung, tapi kurang bagus untuk *dilihat*. Yang saya suka dari diagram titik: tabel frekuensi dan gambarnya itu satu-duanya. Jumlah titik di atas nilai 8 adalah 4 — persis frekuensinya. Tidak ada pengompresan, tidak ada penskalaan yang bisa menipu.

![](dot-diagram.png)
*Diagram titik nilai ulangan dari TikZ: enam nilai, enam kolom titik. Satu titik diberi lingkaran sebagai penjelasan "satu titik = satu siswa".*

Sumbu mendatarnya bukan frekuensi, melainkan *nilai* — dan ini bagian yang sering membuat siswa bingung kalau langsung diterjahkan ke diagram batang. Di diagram titik, hubungannya terlihat natural: makin banyak titik menumpuk di satu nilai, makin populer nilai itu di kelas.

## Menggambarnya dengan TikZ

Seperti biasa, saya ingin gambarnya jujur secara geometris juga: jarak antar nilai di sumbu harus sama, tinggi tumpukan titik harus persis sama dengan frekuensinya. Kalau saya gambar asal di PowerPoint, tidak ada yang menjamin titik keempat di nilai 8 benar-benar segaris dan berjarak sama. Dengan TikZ, jaraknya dihitung.

Kuncinya cuma satu perintah `foreach`:

```latex
\foreach \x/\y in {1/1, 2/2, 3/3, 4/4, 5/2, 6/1} {
  \node[dot] at (\x,\y) {};
}
```

Daftar `\x/\y` itu adalah tabel frekuensinya sendiri — pasangan (nomor kolom, frekuensi). Setiap pasangan menghasilkan satu kolom titik setinggi frekuensinya. Kalau besok datanya berubah, saya tidak menggambar ulang; saya cukup mengganti daftar pasangan itu. Inilah alasan saya makin jarang menggambar grafik dengan tangan: sekali kode TikZ-nya beres, mengganti data jadi pekerjaan sepuluh detik.

Sumbu dan skala saya gambar dengan loop yang sama:

```latex
\foreach \x in {5,6,7,8,9,10} {
  \draw (\x-5+1,0) -- ++(0,0.15);
  \node[anchor=north] at (\x-5+1,-0.2) {\x};
}
```

Perhatikan ekspresi `\x-5+1`: nilai 5 ditempatkan di koordinat $x=1$, bukan di titik asal, supaya ada ruang napas sebelum sumbu dan label. detail kecil seperti ini yang membuat gambar soal terlihat "Dirawat" atau tidak.

> 📎 **Berkas TikZ lengkap:** [dot-diagram-tikz.tex](tex/dot-diagram-tikz.tex) — siap kompilasi (butuh paket `tikz`).

## Apa yang Muncul dari Titik-Titik Itu

Bagian favorit saya bukan menggambarnya, tapi bertanya. Dengan gambar yang sama, saya bisa melempar pertanyaan-pertanyaan yang makin lama makin dalam:

- "Berapa siswa yang nilainya di bawah 7?" — siswa menghitung titik, bukan mencari rumus.
- "Nilai apa yang muncul paling sering?" — *modus* muncul sebagai "kolom paling tinggi", bukan hafalan.
- "Kalau nilai 8 yang satu dihapus, apa yang berubah?" — dan di sinilah mereka melihat bahwa setiap titik *benar-benar* berpengaruh. Satu siswa masuk atau keluar, gambar berubah. Di diagram titik, tidak ada siswa yang tak terlihat.

Pertanyaan terakhir itu favorit saya. Di diagram lingkaran, satu siswa dari tiga puluh dua cuma jadi irisan kecil yang hampir tak terlihat. Di diagram titik, satu siswa adalah satu titik yang kelihatan hilang. Ada sesuatu yang manusiawi di situ: data yang kami hitung di kelas bukan angka abstrak, tapi kami sendiri.

Diagram titik juga jembatan yang enak menuju ukuran pusat data. Median, yang biasanya didefinisikan dengan rumus posisi $\frac{n+1}{2}$ yang membuat siswa berpikir keras, jadi terlihat: bagilah tumpukan titik menjadi dua bagian sama banyak, dan lihat di mana garis batasnya jatuh. Saya pernah mencobanya dengan menggambar garis putus-putus vertikal di papan, bergeser sedikit demi sedikit sampai kiri-kanan seimbang. Siswa yang tadinya menghafal "median itu nilai tengah" akhirnya bilang, "Oh, jadi median itu cuma soal adil membagi dua." Definisi formal datang belakangan, setelah intuisinya sudah berdiri.

## Batasnya Juga Perlu Diajarkan

Tentu diagram titik bukan obat segala penyakit. Kalau datanya ratusan — hasil ujian satu angkatan, misalnya — titiknya bertumpuk tak terbaca, dan di situlah kami beralih ke diagram batang atau histogram. Perpindahan itu sendiri materi yang berharga: diagram titik adalah titik awal, dan bentuk lain muncul karena *kebutuhan*, bukan karena bab di buku bilang begitu.

Biasanya saya tutup diskusi dengan satu pertanyaan kecil: "Kalau nilaimu jadi satu titik di gambar ini, kamu mau jadi titik di mana?" Ada yang menjawab jujur, ada yang bercanda. Tapi pertanyaan itu membuat mereka sadar bahwa statistika bukan tentang orang lain — gambar di papan itu adalah potret kelas mereka sendiri, satu titik demi satu titik.

Dan untuk saya sendiri, menggambarnya dengan TikZ punya alasan yang sama dengan mengajarkannya: jujur pada data, satu titik satu siswa, satu koordinat satu gambar yang bisa dipertanggungjawabkan.
