---
title: "Persegi Ajaib 3x3: Semua Jumlah Jadi 15, Digambar dengan TikZ"
date: 2026-12-06T21:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Sebuah kuis isi lima menit tentang persegi ajaib berubah menjadi diskusi keliling kelas. Keajaibannya ternyata bisa dibongkar, dan bisa digambar dengan TikZ."
featuredImage: "featured-image.png"
tags:
  - tikz
  - persegi ajaib
  - magic square
  - pola bilangan
  - kegiatan kelas
categories:
  - Matematika
math:
  enable: true
---

Ada satu kuis yang sudah saya pakai bertahun-tahun di kelas VII, biasanya diselipkan di lima menit terakhir sebelum bel. Saya tulis di papan:

| 8 | 1 | 6 |
|---|---|---|
| 3 | 5 | 7 |
| 4 | 9 | 2 |

Lalu saya bilang, "Ini persegi ajaib. Jumlahkan tiga angka mana pun yang sebaris, sekolom, atau diagonal. Pakai kalkulator kalau mau." Mereka menghitung: $8+1+6=15$, $3+5+7=15$, $4+9+2=15$, dan seterusnya—termasuk diagonal $8+5+2$ dan $6+5+4$. Delapan garis, semuanya 15. Ada siswa yang menghitung dua kali karena tidak percaya.

Biasanya kuis ini berakhir dengan "kok bisa, Pak?" dan saya senyum-senyum saja. Tahun ini, di kelas VII-B, seseorang tidak puas dengan senyum saya. Rafi mengangkat tangan dan bertanya, "Pak, ini dibuat pakai rumus atau kebetulan?" Pertanyaan itu mengubah lima menit terakhir menjadi satu pertemuan penuh.

<!--more-->

## Keajaiban yang Bisa Dibongkar

Saya jujur ke kelas: dulu saya juga hafal persegi ini tanpa tahu kenapa. Untungnya ada satu jalan pikiran yang bisa kami susun bareng di papan, tanpa rumus berat.

Mulai dari yang paling sederhana: jumlah semua angka 1 sampai 9 adalah 45. Karena persegi ini punya tiga baris dan setiap baris berjumlah sama, maka jumlah satu baris pastilah $45 : 3 = 15$. Selesai—sampai di situ saja, "15" bukan lagi angka keramat. Yang masih misterius tinggal penataannya: kenapa angka mana pun yang kebetulan sebaris juga berjumlah tepat 15?

Untuk bagian itu kami pakai aljabar kecil. Kalau angka tengah disebut $a$, maka setiap garis yang melewati pusat berisi tiga angka dengan rata-rata $a$. Pada Lo Shu, angka tengahnya 5, jadi setiap baris, kolom, dan diagonal yang melewati pusat berjumlah $3 \times 5 = 15$. Itulah sebabnya angka 5 wajib duduk di tengah—ia satu-satunya bilangan di 1..9 yang bisa menjadi nilai tengah tiga angka di empat arah sekaligus, dan jumlah 1+9 = 2+8 = 3+7 = 4+6 = 10, sehingga pasangan di kiri-kanan pusat selalu melengkapi 5 menjadi 15.

$$
\begin{matrix} 4 & 9 & 2 \\ 3 & 5 & 7 \\ 8 & 1 & 6 \end{matrix}
$$

Persegi di atas adalah Lo Shu yang saya putar 180 derajat dari versi di papan. Semua baris tetap 15, semua kolom tetap 15, diagonalnya pun tetap 15. Kelas sempat ribut sebentar: "kok boleh diputar, Pak?" Boleh—dan justru itu pelajaran keduanya. Keajaiban persegi ini tidak melekat pada satu susunan, ia melekat pada hubungan antarangka. Ada delapan versi yang bisa diperoleh hanya dengan memutar dan mencerminkan. Delapan wajah, satu kebenaran.

## Menggambar yang Bisa Dibuktikan

Setelah kelas sepakat bahwa keajaiban ini punya alasan, tugas pulang kami jadi sederhana: buat persegi ajaib versi kalian sendiri. Tahun ini saya menambahkan sesuatu yang berbeda. Seperti biasa kalau materi bergambar, saya buatkan versi TikZ-nya untuk lampiran materi, dan karena beberapa siswa bertanya "gambar di modul itu bikinnya gimana, Pak?", saya tunjukkan potongan kodenya di kelas berikutnya.

Kuncinya cuma `\\foreach`. Sembilan sel digambar dengan dua lingkaran—garis horizontal dan vertikal grid—dan angka ditaruh dengan satu lingkaran per baris. Baris tengah saya beri bingkai aksen, dan label "15" diletakkan di keempat sisi agar sifatnya kelihatan sekilas.

![](persegi-ajaib-grid.png)
*Persegi ajaib 3x3 yang digambar TikZ: baris tengah diberi bingkai, jumlah 15 ditulis di empat sisi.*

Ada satu hal kecil yang saya suka dari kode ini: karena angka ditaruh di tengah sel $(0.55, r+0.5)$ dst., posisi label "15" di luar grid bisa dihitung, bukan ditebak. Kalau besok saya ganti ukuran sel jadi 1.5 cm, labelnya tidak akan melenceng. Siswa yang mengerti sedikit pemrograman langsung memperhatikan itu—"berarti kalau diubah, semua ikut geser, Pak?" Iya. Dan justru konsistensi seperti itu yang selalu saya tekankan di rangkaian artikel TikZ ini: gambar harus jujur pada matematikanya.

## Beberapa Versi yang Dibawa Siswa

Keesokan harinya saya menerima beberapa karya yang menarik:

- Rani mengalikan semua angka Lo Shu dengan 2 lalu menambah 1: $2(8)+1, 2(1)+1,\dots$. Hasilnya masih ajaib, jumlahnya $2 \cdot 15 + 3 = 33$. Ia menjelaskan alasannya: setiap tiga angka yang tadinya berjumlah 15, setelah dimanipulasi berjumlah $2 \cdot 15 + 1 + 1 + 1$.
- Rafi, yang memulai semua ini, mencoba angka 4 sampai 12 dengan menggeser semua angka Lo Shu sebesar 3. Jumlahnya menjadi $15 + 9 = 24$. "Berarti keajaibannya ikut pindah," katanya.
- Satu kelompok justru gagal dengan cara yang berharga: mereka menukar posisi dua angka dan menemukan bahwa diagonalnya tidak lagi sama. Dari kegagalan itu kami bahas kenapa 5 wajib di tengah.

Diskusi ini menyentuh satu hal yang selama ini saya cari dalam pembelajaran: siswa tidak hanya menerima keajaiban, mereka memeriksa dan membangunnya sendiri. Persegi ajaib hampir selalu muncul di buku sebagai "fun fact". Kalau berhenti di situ, ia hanya teka-teki. Kalau dilanjutkan dengan aljabar sederhana dan gambar yang bisa dibuktikan, ia menjadi pintu masuk berpikir struktur.

## Kalau Mau Mencoba di Kelas

Pengalaman saya, kuis ini bekerja baik kalau:

1. Jangan dijelaskan dulu. Biarkan mereka menghitung dan saling teriak "15!". Kejutan dulu, penjelasan kemudian.
2. Sediakan kalkulator atau biarkan pakai HP sekali saja—terasa kontradiktif, tapi justru hasil kalkulator yang membuat mereka percaya.
3. Setelah "kok bisa?", baru buka tahap membongkar. Pertanyaan Rafi adalah aset kelas; jangan dibungkam dengan jawaban instan.
4. Tugas pulang boleh memilih tingkat: meniru, menggeser (versi 4-12), atau melipatgandakan. Tiga tingkat, satu bahan.

Dan kalau Bapak/Ibu ingin membawa gambar ini ke lembar materi, kodenya tinggal disalin dan disesuaikan—ukuran sel, warna bingkai, posisi label semuanya parameter yang jelas di kepala kode.

> 📎 **Berkas TikZ lengkap:** [persegi-ajaib.tex](tex/persegi-ajaib.tex) — siap kompilasi (butuh paket `tikz`).

## Penutup: Dari Teka-Teki ke Bukti

Saya masih ingat wajah Rafi ketika kelas menyimpulkan bahwa $3a$ adalah "rumus keajaibannya". Dia bilang, "berarti nggak ajaib juga ya, Pak, cuma rapi." Saya jawab, itu justru kabar baik. Sesuatu yang rapi bisa kita pahami, kita gambar ulang, dan kita ubah. Keajaiban yang benar-benar ajaib tidak bisa diajarkan; yang bisa diajarkan adalah rapi.

Persegi ajaib 3x3 mungkin artefak berusia ribuan tahun, tapi di kelas VII-B tahun ini ia mati sebagai teka-teki dan lahir sebagai matematika. Kalau Bapak/Ibu punya lima menit sisa di kelas, saya sarankan mencoba. Siapa tahu di kelas Bapak/Ibu juga ada Rafi yang tidak mau puas dengan senyum saja.
