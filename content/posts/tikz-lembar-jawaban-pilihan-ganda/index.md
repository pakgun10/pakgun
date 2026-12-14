---
weight: 1
title: "Lingkaran Kecil untuk Dihitamkan: Membuat Lembar Jawaban Pilihan Ganda dengan TikZ"
date: 2026-12-14T16:01:00+07:00
draft: false
authors: ["Gunanto"]
description: "Lembar jawaban terpisah membuat naskah soal bisa dipakai ulang dan koreksi jauh lebih cepat. Dengan TikZ, dua puluh baris lingkaran A sampai D tersusun rapi hanya dengan dua perintah foreach."
featuredImage: "featured-image.webp"
tags: ["TikZ", "LaTeX", "Lembar Jawaban", "Pilihan Ganda", "Penilaian"]
categories: ["Matematika"]
math:
  enable: true
---

Ada pekerjaan koreksi yang melelahkan bukan karena soalnya sulit, melainkan karena jawabannya berserakan. Murid melingkari huruf di naskah soal, menulis jawaban di pinggir halaman, kadang mengganti pilihan dengan coretan yang hanya ia sendiri yang paham maksudnya. Sepuluh menit pertama koreksi habis hanya untuk menebak, ini sebenarnya memilih B atau D?

<!--more-->

Lembar jawaban terpisah menyelesaikan sebagian besar kekacauan itu. Naskah soal tidak dicoret, jadi bisa dipakai lagi untuk kelas berikutnya. Jawaban murid berkumpul di satu halaman dengan pola yang sama, sehingga mata saya bergerak lurus dari nomor ke nomor. Dan murid berlatih satu keterampilan kecil yang sering diremehkan: memindahkan jawaban ke tempat yang benar, pada nomor yang benar.

Dulu saya membuat lembar seperti ini di pengolah kata. Hasilnya selalu sedikit miring. Lingkaran yang disalin-tempel bergeser, jarak antarbaris tidak sama, dan mengubah jumlah soal dari 20 menjadi 25 berarti menggeser semuanya lagi. Dengan TikZ, lembar jawaban adalah soal koordinat, dan koordinat tidak pernah lelah disalin.

## Idenya: Dua Kolom, Sepuluh Baris

Rancangan saya sederhana. Dua puluh soal pilihan ganda dengan empat pilihan, A sampai D, dibagi menjadi dua kolom: nomor 1 sampai 10 di kiri, nomor 11 sampai 20 di kanan. Setiap baris berisi nomor soal, lalu empat lingkaran yang di dalamnya tertulis huruf pilihannya. Murid menghitamkan satu lingkaran penuh dengan pensil atau pulpen.

Kunci penyusunannya adalah dua perintah `\foreach` yang bersarang. Perintah luar berjalan untuk nomor soal, perintah dalam berjalan untuk huruf A sampai D. Saya tidak menggambar delapan puluh lingkaran; saya menulis satu pola, lalu membiarkan TikZ mengulanginya delapan puluh kali pada posisi yang dihitung.

```latex
\newcommand{\kolomjawaban}[2]{% #1 nomor awal, #2 geser x
  \foreach \n in {0,...,9} {%
    \pgfmathtruncatemacro{\nomor}{#1+\n}
    \node[anchor=east] at (#2, -\n*0.85) {\nomor.};
    \foreach \i/\huruf in {0/A, 1/B, 2/C, 3/D} {%
      \draw (#2+0.7+\i*1.1, -\n*0.85) circle (0.32);
      \node at (#2+0.7+\i*1.1, -\n*0.85) {\small \huruf};
    }
  }
}

\begin{tikzpicture}
  \kolomjawaban{1}{0}
  \kolomjawaban{11}{8.5}
\end{tikzpicture}
```

Perhatikan angka-angkanya. Jarak antarbaris $0{,}85$ cm cukup lega agar hitamannya tidak menyentuh baris di atas atau di bawahnya. Jarak antarlingkaran $1{,}1$ cm memberi ruang bagi tangan murid yang masih kikuk. Jari-jari lingkaran $0{,}32$ cm, jadi diameternya $6{,}4$ mm: cukup besar untuk dihitamkan tanpa keluar garis, cukup kecil agar dua kolom muat dalam satu halaman A4.

Mengubah rancangan ini tinggal mengubah angka. Untuk 30 soal, buat tiga kolom dengan memanggil `\kolomjawaban{21}{...}` sekali lagi dan sesuaikan gesernya. Untuk lima pilihan A sampai E, tambahkan `4/E` pada daftar huruf. Rangkanya tidak berubah, hanya daftarnya yang bertambah.

## Nomor yang Melompat, Kesalahan yang Paling Sering

Lembar jawaban yang rapi tidak otomatis membuat jawaban murid rapi. Kesalahan yang paling sering saya temui bukan salah konsep, melainkan nomor yang melompat: soal nomor 7 dijawab pada baris nomor 8, lalu semua jawaban sesudahnya bergeser satu. Di naskah soal kesalahannya mungkin hanya satu, di lembar jawaban kesalahannya menjadi belasan.

Karena itu sebelum ulangan dimulai, saya selalu menunjukkan satu contoh pengisian di papan tulis: satu lingkaran dihitamkan penuh, bukan dicentang, bukan disilang. Saya juga meminta murid menandai nomor soal yang sudah dikerjakan di naskah, lalu sesekali mencocokkan nomor terakhir yang ia isi dengan nomor soal yang sedang ia kerjakan. Kebiasaan kecil ini jauh lebih murah daripada menangisi jawaban yang bergeser.

Urutan dua kolom juga perlu dijelaskan sekali di awal. Nomor berjalan ke bawah dulu, baru pindah ke kolom kanan, bukan menyamping. Murid yang mengira urutannya menyamping akan mengisi nomor 2 pada tempat nomor 11, dan ia tidak akan menyadarinya sampai lembar dikumpulkan.

## Koreksi dengan Kunci yang Sama Persis

Keuntungan terbesar lembar ini terasa saat koreksi. Saya mencetak satu lembar jawaban kosong lagi, menghitamkan kunci jawabannya, lalu meletakkannya di samping tumpukan lembar murid. Karena pola lingkaran pada kunci dan pada lembar murid persis sama, mata saya tinggal membandingkan posisi hitamannya baris demi baris. Tidak ada lagi mencari-cari huruf di antara coretan.

Untuk kelas yang besar, kunci itu bisa dicetak di kertas transparan dan ditumpangkan di atas lembar murid. Lingkaran yang hitamnya tertutup kunci berarti benar; yang hitamnya menyembul di tempat lain langsung terlihat. Cara lama, memang, tetapi cara lama yang bekerja karena polanya seragam. Syaratnya satu: semua lembar dicetak dengan skala yang sama, 100 persen, bukan "sesuaikan dengan halaman" yang diam-diam mengubah ukuran setiap cetakan.

Satu hal perlu saya tegaskan: lembar buatan sendiri ini bukan lembar jawab komputer untuk pemindai resmi. Ia tidak punya tanda penyejajar yang dibaca mesin, dan saya tidak mengklaim ia terbaca alat apa pun. Ia hanya lembar kertas yang rapi untuk dikoreksi manusia dengan lebih cepat dan lebih adil. Untuk ulangan harian dan latihan di kelas saya, itu sudah lebih dari cukup.

## Dicetak, Dipakai, Disimpan Polanya

Di bagian atas lembar saya sediakan baris nama, kelas, dan nomor absen, karena lembar tanpa nama adalah misteri yang tidak ingin saya pecahkan setiap ulangan. Di bawahnya satu baris petunjuk singkat: hitamkan satu lingkaran pada jawaban yang benar. Petunjuk yang sama setiap kali membuat murid tidak perlu bertanya lagi pada ulangan berikutnya.

Yang paling saya sukai dari pola ini adalah ia tidak terikat pada satu mata pelajaran atau satu ulangan. Berkasnya saya simpan, dan setiap kali membutuhkan lembar jawaban, saya hanya memeriksa jumlah soalnya. Dua puluh, dua puluh lima, empat puluh: ubah daftar nomornya, kompilasi, cetak. Lingkaran-lingkaran kecil itu kembali tersusun lurus, siap dihitamkan oleh tangan-tangan yang sedang belajar teliti, satu nomor pada satu waktu.

> 📎 **Berkas TikZ lengkap:** [lembar-jawaban-pilihan-ganda.tex](tex/lembar-jawaban-pilihan-ganda.tex) — dokumen siap kompilasi (butuh paket `tikz`). Silakan ganti angka-angkanya untuk dokumen Anda sendiri.
