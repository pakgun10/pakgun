---
weight: 1
title: "Menulis Persamaan Panjang dengan Rapi: align, split, dan Patahan yang Bisa Dibaca"
date: 2026-12-12T22:30:00+07:00
draft: false
authors: ["Gunanto"]
description: "Pengalaman menyusun lembar kerja matematika di LaTeX: ketika persamaan terlalu panjang untuk satu baris, di mana seharusnya kita mematahkannya supaya murid tidak tersesat."
featuredImage: "featured-image.png"
tags: ["LaTeX", "Persamaan", "Layout", "Lembar Kerja"]
categories: ["LaTeX"]

math:
  enable: true
---

Malam ini saya duduk lagi di depan layar, menyusun lembar kerja SPLDV untuk kelas VIII pekan depan. Ada satu soal cerita yang hasil penyederhanaannya berakhir di persamaan kurang lebih begini:

$$27x - 14y = 5x + 38y - 150 + 6x - 9y$$

Saya ketik di LaTeX, compilenya lancar, PDF-nya keluar. Tapi begitu saya lihat hasilnya di layar dengan cara murid melihat, saya langsung tidak enak: persamaan itu menjorok keluar dari margin halaman, terpotong setengah huruf di tepi kanan. Padahal yang saya tulis benar secara sintaks. LaTeX tidak salah; saya saja yang belum mengajari dia kapan sebuah persamaan harus *putus*.

<!--more-->

## Masalah yang Sering Saya Abaikan Bertahun-tahun

Dulu saya anggap ini urusan kecil. Persamaan panjang ya dibiarkan panjang, yang penting isinya benar. Tapi pengalaman mengoreksi lembar kerja mengubah pandangan saya. Persamaan yang terpotong di tepi kertas itu seperti kalimat yang putus di tengah napas: murid yang rajin akan menebak lanjutannya, murid yang ragu akan berhenti membaca sama sekali.

Bahkan lebih berbahaya: ada persamaan yang muat di satu baris tapi *sempit*, misalnya satu sisi yang bertumpuk tanda-tanda operasi tanpa jeda. Mata murid harus berpindah bolak-balik mencari di mana "kelompok" perhitungannya. Untuk anak yang kemampuan membaca ekspresinya masih rapuh — dan di kelas saya jumlahnya tidak sedikit — kerapihan tata letak bukan hiasan, tapi bagian dari kejelasan materi.

LaTeX sebenarnya sudah menyiapkan dua alat utama untuk masalah ini, dan keduanya sering tertukar pemakaiannya: `split` (di dalam environment `equation`) dan `align`.

## Kapan Pakai split

`split` dipakai kalau kita punya *satu* persamaan yang terlalu panjang untuk satu baris, dan kita ingin LaTeX tetap menganggapnya satu nomor persamaan (kalau kita memberi nomor). Persamaan SPLDV tadi, misalnya, saya rapikan begini:

$$\begin{split}
27x - 14y &= 5x + 38y - 150 + 6x\\
&\qquad - 9y
\end{split}$$

Kuncinya ada dua. Pertama, tanda pembanding `&` diletakkan sebelum tanda sama dengan, jadi semua baris berkesesuaian di `=`. Kedua, baris lanjutan diberi `&` lagi di awal dan diawali penanda bahwa baris itu *sambungan* — biasanya saya geser dengan `\qquad` supaya jelas itu bukan persamaan baru. Perhatikan juga: saya memilih mematahkan di tanda `+` atau `-`, bukan di tengah perkalian `38y` atau di dalam kurung. Mematahkan di tengah suku seperti memotong kata di tengah suku kata; boleh secara teknis, kejam secara keterbacaan.

Aturan praktis yang sekarang saya pegang: patahan diletakkan *sebelum* tanda operasi (`+`, `-`, `=`), bukan setelahnya. Jadi angka/variabel terakhir baris pertama "menggantung" di akhir baris, dan tanda operasinya membuka baris berikut. Ini konvensi yang sama dengan penulisan matematika di papan tulis yang baik: siswa lebih mudah menyambung baris kalau baris baru dibuka oleh tanda.

## Kapan Pakai align

Bedanya dengan `align`: kalau yang panjang itu bukan satu persamaan, melainkan *beberapa langkah* — misalnya penyelesaian bertahap yang ingin saya tunjukkan per baris — maka tempatnya di `align`:

$$\begin{align}
27x - 14y &= 11x + 29y - 150\\
27x - 11x &= 29y + 14y - 150\\
16x &= 43y - 150
\end{align}$$

Tiga baris ini bukan satu persamaan yang dipatahkan, tapi tiga langkah yang sengaja saya susun sejajar di tanda sama dengan. Murid membacanya dari atas ke bawah sebagai cerita: mana yang berpindah, mana yang berubah tanda. Kalau ini saya tulis dengan tiga `equation` terpisah, tanda sama dengannya akan di posisi horizontal yang berbeda-beda dan alur langkahnya jadi lemah.

Aturan yang saya buat untuk diri sendiri bisa dilihat juga dalam satu gambar ringkas:

![Contoh patahan persamaan sebelum tanda operasi](patahan-operator.png)
*Gambar: persamaan yang terlalu panjang versus versi yang dipatahkan sebelum tanda operasi.*

- Satu persamaan, beberapa baris karena panjang → `split`.
- Beberapa persamaan/langkah yang ingin sejajar di `=` → `align`.
- Tidak perlu nomor persamaan? Tambahkan bintang: `split` memang selalu di dalam `equation*`, dan `align` menjadi `align*`.

## Kesalahan yang Masih Sering Saya Lakukan

Dua hal yang sampai sekarang masih menyandera saya. Pertama, kurang `amsmath`. Perintah `split` tidak hidup tanpa `\usepackage{amsmath}` di preamble — sudah sekali saya dapat error misterius `Environment split undefined` hanya karena lupa satu baris preamble. Sejak itu preamble lembar kerja saya selalu memuat `amsmath` (dan `amssymb`), apa pun materinya.

Kedua, terlalu percaya diri bahwa persamaan pasti muat. Baris yang saya tulis di layar lebar, cetaknya A4 dengan margin 2,5 cm — ruang efektifnya lebih kecil dari yang saya bayangkan. Kini saya selalu compile dan *melihat* hasilnya sebagai murid, bukan sebagai penulis: ada patahan di tempat yang aneh? Ada baris yang nyaris menyentuh margin? Persamaan yang kepanjangan walau sudah dipatahkan dua kali? Untuk kasus terakhir, jalan keluarnya bukan mengecilkan font, melainkan memangkas soalnya — biasanya itu tanda persamaan saya yang terlalu ramai koefisien, dan menyederhanakan angkanya lebih jujur daripada memaksanya muat.

Satu lagi: jangan patahkan persamaan di tengah pecahan atau akar. `$\sqrt{2x^2+3x+5+...}$` yang dibelah dua di LaTeX bukan hanya jelek; kadang hasilnya secara teknis berhenti compilenya atau menghasilkan tanda akar yang terbuka tanpa penutup. Kalau penyusunnya begitu panjang, tulis penyusunnya di baris tersendiri dengan `\sqrt` penuh per baris, atau rombak penulisannya.

## Kenapa Ini Penting untuk Murid, Bukan Cuma untuk Estetika

Ada temuan kecil yang membuat saya yakin urusan ini bukan kosmetik. Di lembar kerja lama, persamaan yang terpotong margin itu paling banyak ditanyakan: "Pak, ini yang di pojok itu angka apa?" — bukan karena soalnya sulit, tapi karena sebagian teksnya tidak terlihat. Murid yang bertanya berarti masih berjuang; yang membuat saya khawatir justru yang diam dan mengarang sendiri bagian yang tak terbaca itu.

Lembar kerja yang rapi adalah bentuk komunikasi. Saya menulis untuk dibaca anak usia 13 tahun yang sedang berhadapan dengan huruf $x$ pertama kalinya dalam bentuk yang ramai. Kalau penyajian saya menambah beban kognitif yang tidak perlu, itu kesalahan saya, bukan kelemahan murid. Dan sebagaimana biasanya di blog ini, alat LaTeX yang tadinya saya pelajari untuk kebutuhan sendiri ternyata mengajarkan saya soal pedagogi: di mana seharusnya sebuah gagasan diberi jeda, dan bagaimana menjaga alur cerita matematika tetap terbaca dari baris pertama sampai tanda titiknya.

Malam ini lembar SPLDV-nya akhirnya selesai, semua persamaan sudah patah di tempat yang pantas. Besok giliran kelas VIII B yang membuktikan apakah rapinya benar-benar terasa.
