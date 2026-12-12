---
title: "Denah Kursi Kelas yang Digambar dengan TikZ: Koordinat yang Saya Pakai Setiap Hari"
date: 2026-12-07T20:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Papan tempat duduk kelas ternyata papan koordinat yang paling akrab bagi siswa. Menggambar denah kursi kelas dengan TikZ jadi latihan koordinat yang dekat dengan keseharian mereka."
featuredImage: "featured-image.png"
tags: ["tikz", "koordinat", "media-ajar"]
categories: ["Matematika"]
math:
  enable: true
---

Ada satu gambar di kelas saya yang lebih sering dilihat siswa daripada poster apa pun: denah tempat duduk. Setiap kali saya mengacak kursi, anak-anak langsung bergerombol di depan kertas denah yang saya tempel di dinding. Mereka mencari namanya, lalu mencari posisi kursinya. Tanpa sadar, mereka sedang membaca koordinat.

## Denah Kursi itu Papan Koordinat

Saya sadar hal ini saat mengajar materi sistem koordinat Cartesius di kelas VIII. Saya biasa memperkenalkan sumbu X dan sumbu Y dengan contoh posisi kursi: "Kamu duduk di kolom ketiga, baris kedua." Anak-anak langsung paham, karena mereka tinggal menghitung teman di sebelah kiri dan di depan mereka.

Masalahnya, contoh verbal itu cepat hilang dari kepala. Berbeda kalau denahnya digambar. Ketika saya menggambar denah kursi dengan kolom A sampai E dan baris 1 sampai 5, siswa bisa melihat sendiri bahwa setiap kursi punya alamat. Kursi Rina di kolom C, baris 3. Kursi Budi di kolom E, baris 1. Alamat itu persis seperti pasangan terurut $(x, y)$ yang akan mereka temui di bidang koordinat.

![](denah-kursi.png)
*Denah tempat duduk kelas: lima kolom (A–E) dan lima baris (1–5). Setiap kursi punya alamat seperti pasangan terurut.*

Perbedaannya dengan papan koordinat biasa, denah kursi punya "isi" yang mereka kenal: nama teman-teman mereka sendiri. Koordinat $(3, 2)$ terasa abstrak kalau hanya angka di kertas milimeter. Tapi koordinat kolom C baris 2 itu kursi Andi, yang suka terlambat, yang kursinya tepat di depan jendela. Data yang melekat pada pengalaman selalu lebih mudah diingat.

## Sengaja Mengganti Sumbu dengan Huruf

Di denah, saya sengaja memakai huruf A, B, C, D, E untuk kolom dan angka 1 sampai 5 untuk baris. Ada dua alasan. Pertama, itu kebiasaan yang mereka temui di denah tempat duduk bioskop dan stadion, jadi konteksnya jujur. Kedua, dan ini yang lebih penting, ketika saya lalu menggeser mereka ke bidang koordinat Kartesius, pergantian dari "kolom C, baris 3" ke $(3, 3)$ menjadi momen diskusi yang berharga: bukankah itu sama saja? Hanya saja sekarang ditulis dengan angka dua-duanya.

Miskonsepsi klasik pun muncul di titik ini, dan justru itu yang saya cari. Sebagian siswa menulis $(3, 2)$ sebagai "baris 3, kolom 2" — terbalik. Di denah kursi, kesalahan ini langsung berakibat: mereka menunjuk kursi orang lain. Ada anak yang berkata, "Pak, kok yang saya tunjuk bukan kursi saya?" Saya cuma senyum dan balik bertanya, "Coba baca lagi alamatnya. Mana yang dulu: kolom atau baris?" Kesalahan yang berakibat nyata di kursi tempat duduk lebih cepat dikoreksi daripada kesalahan yang hanya berakibat coret di kertas.

Ketika mereka berpindah ke bidang koordinat, saya tanyakan apa yang berubah. Jawaban yang saya harapkan: keduanya sekarang angka, urutannya tetap horizontal dulu lalu vertikal, dan sekarang ada bilangan negatif. Titik $(-2, 3)$ tidak ada padanannya di denah kelas — tidak ada kursi "di sebelah kiri tembok kelas". Dari situ siswa melihat bahwa bidang koordinat adalah perluasan dari denah yang sudah mereka kuasai, bukan benda baru yang muncul entah dari mana.

## Menggambar Denah dengan TikZ

Karena saya rutin membuat bahan ajar dengan LaTeX, denah kursi ini saya gambar dengan TikZ. Ide dasarnya sederhana: kotak-kotak yang disusun sebagai grid, dengan label kolom di bawah dan label baris di kiri.

Potongan inti kodenya kira-kira begini:

```latex
\begin{tikzpicture}[kursi/.style={rectangle, draw=white, fill=F7B538, minimum width=1cm, minimum height=0.8cm}]
  \foreach \\x in {0,...,4}
    \foreach \\y in {0,...,4}
      \node[kursi] at (1.3*\\x, 1.1*\\y) {};
  \foreach [count=\\i] \\x in {A,B,C,D,E}
    \node at (1.3*\\i-2.3, -0.8) {\\x};
  \foreach [count=\\i] \\y in {5,...,1}
    \node at (-1.0, 1.1*\\y-2.2) {\\y};
\end{tikzpicture}
```

Yang saya sukai dari gambar denah dengan TikZ: setiap kursi digambar oleh satu perintah yang sama, hanya posisinya berbeda. Perulangan `\\foreach` membuat saya cukup menulis empat baris kode untuk dua puluh kursi. Kalau jumlah kursi kelas berubah — tahun ini kelas saya 32 anak, jadi denah nyatanya lebih ramai dari ilustrasi — saya tinggal mengubah batas perulangannya, tidak menggambar ulang satu per satu.

Di bagian akhir artikel ini saya sertakan berkas `.tex` lengkap yang bisa langsung dikompilasi. Di berkas itu saya tambahkan beberapa nama fiktif di beberapa kursi, supaya latihan "mencari alamat kursi Rina" bisa langsung dipakai di kelas.

## Dua Aktivitas yang Terbukti Jalan

Aktivitas pertama: saya bagikan denah tanpa nama, hanya alamat. Tiap siswa menuliskan alamat kursinya sendiri dengan dua format: format denah (kolom, baris) dan format koordinat $(x, y)$. Lalu saya kumpulkan, baca satu-satu, dan kelas mencari pemiliknya. Kalau ada dua siswa mengklaim kursi yang sama, berarti ada yang salah membaca — dan diskusi koreksinya jalan sendiri tanpa saya perlu menyalahkan siapa pun.

Aktivitas kedua, untuk yang lebih lancar: saya sebut nama, mereka harus menentukan *tempat duduk baru* dari alamat yang saya berikan. Permainan pindah kursi ini ribut, tapi ribut yang produktif. Anak yang tadinya pasif ikut berdiri mencari kursinya, karena kalau tidak, kursi kolom B baris 4 akan diambil temannya.

Yang membuat saya senang, kemarin ada siswa yang spontan berkata saat latihan bidang koordinat: "Pak, ini kan tinggal denah kursi yang diangkanya dua-duanya." Kalimat seperti itu tidak bisa saya tulis di capai pembelajaran, tapi itu persis jembatan pemahaman yang saya incar sejak awal.

## Penutup

Kadang media mengajar terbaik bukan yang paling canggih, melainkan yang paling akrab. Denah kursi sudah ada di setiap kelas; kita hanya perlu menampilkannya sebagai apa adanya: sebuah papan koordinat dengan isi yang siswa pedulikan. TikZ membantu saya menggambar denah itu dengan rapi, konsisten, dan mudah diubah setiap semester — dan sambil jalan, perulangan `foreach` di kode jadi contoh bagaimana komputer menangani hal yang berulang, hal yang kelak mereka temui lagi di materi pola bilangan.

Kalau Bapak/Ibu ingin mencoba, berkas TikZ lengkapnya sudah saya siapkan di bawah. Selamat menggambar denah kelas Bapak/Ibu sendiri.

> 📎 **Berkas TikZ lengkap:** [tex/denah-kursi-kelas-tikz.tex](tex/denah-kursi-kelas-tikz.tex) — siap kompilasi (butuh paket `tikz`).
