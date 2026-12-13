---
weight: 1
title: "Yang Diarsir Itu yang Dihitung: Menggambar Daerah Arsiran dengan Clip TikZ"
date: 2026-12-14T00:01:00+07:00
draft: false
authors: ["Gunanto"]
description: "Soal luas daerah arsiran hidup atau mati dari gambarnya; dengan perintah clip di TikZ, arsiran berhenti tepat di garis batas, tidak bocor, dan siswa langsung tahu daerah mana yang harus dihitung."
featuredImage: "featured-image.webp"
tags: ["TikZ", "LaTeX", "Geometri", "Luas Daerah Arsiran", "Media Ajar"]
categories: ["Matematika"]
math:
  enable: true
---

Ada jenis soal yang hampir selalu muncul di ulangan kelas VIII dan IX: "Hitunglah luas daerah yang diarsir." Soalnya sendiri biasanya tidak sulit. Yang sering membuat siswa tersandung justru gambarnya. Arsiran yang saya buat cepat-cepat di papan tulis bocor melewati garis lingkaran, sudut persegi yang seharusnya kosong ikut tercoret, dan separuh kelas sibuk bertanya daerah mana sebenarnya yang harus dihitung.

<!--more-->

Dulu saya mengarsir gambar soal di dokumen dengan cara paling naif: menggambar garis-garis miring satu per satu, lalu berhenti kira-kira di dekat batas bangun. Hasilnya selalu sama, ada garis yang menembus lingkaran dan ada sudut yang kosong melompong. Siswa membaca gambar yang tidak jujur itu, lalu menghitung daerah yang salah, padahal cara berpikir mereka sudah benar.

Sejak mengenal perintah `\clip` di TikZ, pekerjaan itu berubah total. Arsiran saya sekarang berhenti tepat di garis batas, setajam guntingan kertas. Artikel ini saya tulis untuk Bapak/Ibu guru yang sering membuat soal luas daerah arsiran dan ingin gambarnya bersih tanpa harus menggambar ulang berkali-kali.

## Clip Itu Seperti Gunting Kertas

Bayangkan kita punya selembar kertas, lalu kita gunting mengikuti bentuk lingkaran. Sesudah itu, apa pun yang kita warnai di atas kertas tersebut hanya akan tampak di dalam lubang guntingan. Bagian di luar lubang tidak akan pernah terkena warna, seberapa pun lebar kita mengecat.

Persis itulah kerja `\clip`. Kita menyebutkan satu bentuk sebagai batas guntingan, lalu semua gambar sesudahnya hanya muncul di dalam bentuk itu. Karena guntingan ini berlaku terus sampai akhir gambar, saya selalu membungkusnya di dalam `scope` — anggap saja satu amplop kerja. Begitu amplop ditutup, guntingan ikut selesai dan gambar berikutnya kembali normal.

Satu hal yang perlu diingat sejak awal: urutan menggambar menentukan hasil. Arsiran digambar lebih dulu, garis tepi bangun digambar paling akhir. Kalau garis tepi digambar duluan, arsiran akan menutupinya dan batas bangun terlihat pudar, justru pada bagian yang paling perlu dilihat siswa.

## Contoh Pertama: Sudut Persegi di Luar Lingkaran

Soal klasik pertama: sebuah persegi bersisi $14$ cm, di dalamnya ada lingkaran yang menyinggung keempat sisi, dan daerah persegi di luar lingkaran diarsir. Jari-jari lingkaran adalah $7$ cm, jadi luas arsiran adalah luas persegi dikurangi luas lingkaran, yaitu $14 \times 14 - \frac{22}{7} \times 7 \times 7 = 196 - 154 = 42$ cm$^2$.

Untuk menggambarnya, triknya adalah membalik cara berpikir. Kita tidak mengarsir empat sudut kecil itu satu per satu. Kita gunting dulu seluruh persegi, warnai semuanya, lalu tutup bagian lingkaran dengan warna putih. Yang tersisa terlihat adalah empat sudutnya.

```latex
\begin{tikzpicture}[scale=0.35]
  \begin{scope}
    \clip (0,0) rectangle (14,14);
    \fill[gray!35] (0,0) rectangle (14,14);
    \fill[white] (7,7) circle (7);
  \end{scope}
  \draw[thick] (0,0) rectangle (14,14);
  \draw[thick] (7,7) circle (7);
  \node[below] at (7,0) {$14$ cm};
\end{tikzpicture}
```

Perhatikan bahwa garis tepi persegi dan lingkaran digambar di luar `scope`, sesudah arsiran selesai. Hasilnya: empat sudut terarsir rapi, lingkaran putih bersih, dan tidak ada satu garis pun yang bocor. Siswa tinggal membaca gambar, bukan menebak maksud gurunya.

## Contoh Kedua: Irisan Dua Lingkaran

Soal kedua yang juga sering muncul adalah dua lingkaran yang beririsan, dan daerah irisannya — yang bentuknya seperti daun atau lensa — yang diarsir. Menggambar lensa ini dengan garis miring manual hampir mustahil rapi, karena kedua sisinya melengkung.

Di sinilah `clip` menunjukkan keunggulannya. Kita gunting mengikuti lingkaran pertama, lalu kita warnai lingkaran kedua. Warna lingkaran kedua hanya akan tampak di bagian yang juga berada di dalam lingkaran pertama, dan itulah tepatnya daerah irisan.

```latex
\begin{tikzpicture}[scale=0.6]
  \begin{scope}
    \clip (0,0) circle (3);
    \fill[gray!35] (3,0) circle (3);
  \end{scope}
  \draw[thick] (0,0) circle (3);
  \draw[thick] (3,0) circle (3);
  \fill (0,0) circle (2pt);
  \fill (3,0) circle (2pt);
\end{tikzpicture}
```

Dua baris inti saja, dan lensanya terarsir sempurna mengikuti kedua lengkungan. Cara yang sama bisa dipakai untuk daerah yang lebih rumit: gunting dengan bangun pertama, warnai bangun kedua, dan yang tampak selalu irisannya. Kalau yang diarsir justru bagian di luar irisan, tinggal dibalik seperti contoh pertama — warnai dulu semuanya, lalu tutup irisannya dengan putih.

## Arsiran Garis Miring untuk Cetak Hitam-Putih

Di sekolah, soal ulangan hampir selalu difotokopi hitam-putih. Arsiran abu-abu muda kadang hilang setelah dua kali fotokopi, dan siswa kembali bertanya mana yang diarsir. Untuk keperluan itu saya mengganti warna penuh dengan pola garis miring memakai pustaka `patterns`.

```latex
\usetikzlibrary{patterns}
% di dalam gambar:
\fill[pattern=north east lines] (0,0) rectangle (14,14);
```

Pola `north east lines` memberi garis miring ke kanan atas yang tetap terbaca jelas di fotokopi. Ada juga `north west lines` untuk arah sebaliknya, berguna bila dalam satu gambar ada dua daerah berbeda yang sama-sama diarsir — misalnya daerah A miring ke kanan, daerah B miring ke kiri, dan siswa bisa membedakannya tanpa warna.

## Tiga Kesalahan yang Pernah Saya Buat

Kesalahan pertama adalah lupa membungkus `clip` dalam `scope`. Akibatnya guntingan berlaku untuk seluruh gambar, dan label atau bangun berikutnya ikut terpotong tanpa saya sadari. Kalau gambar Bapak/Ibu tiba-tiba kehilangan separuh bagiannya, hampir pasti ini penyebabnya.

Kesalahan kedua adalah menggambar garis tepi sebelum arsiran. Arsiran menutupi garis, batas bangun jadi samar, dan gambar terlihat kotor. Urutan yang benar selalu sama: gunting, warnai, tutup `scope`, baru gambar garis tepi dan label.

Kesalahan ketiga lebih halus: memakai warna arsiran terlalu gelap. Di layar memang terlihat tegas, tetapi di kertas fotokopi angka dan label di dalam daerah arsiran jadi sulit dibaca. Abu-abu sekitar 30 persen, atau pola garis miring, adalah pilihan yang aman.

## Penutup

Soal luas daerah arsiran sebenarnya menguji satu gagasan sederhana: luas yang dicari adalah selisih atau gabungan luas bangun-bangun yang dikenal. Gagasan itu hanya sampai ke siswa kalau gambarnya jujur. Dengan `clip`, arsiran berhenti tepat di batasnya, dan pertanyaan "yang dihitung yang mana, Pak?" hampir tidak pernah saya dengar lagi.

Berkas .tex terlampir memuat ketiga gambar dalam artikel ini — sudut persegi, irisan dua lingkaran, dan versi pola garis miringnya — dalam satu dokumen yang siap dikompilasi. Silakan dipakai untuk soal ulangan Bapak/Ibu, tinggal ganti angka dan ukurannya.

> 📎 **Berkas TikZ lengkap:** [daerah-arsiran-clip.tex](tex/daerah-arsiran-clip.tex) — dokumen siap kompilasi (butuh paket `tikz`). Silakan ganti angka-angkanya untuk dokumen Anda sendiri.
