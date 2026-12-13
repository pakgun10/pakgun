---
title: "Kurva Lissajous dengan TikZ: Dua Ayunan Sinus yang Bertemu di Satu Titik"
date: 2026-12-12T20:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Menggambar kurva Lissajous dengan TikZ: ketika dua getaran sinus yang berbeda frekuensinya dipertemukan di layar, dan kelas sembilan memanggilnya 'gambar laba-laba'."
featuredImage: "featured-image.png"
tags: ["TikZ", "Trigonometri", "Fungsi Sinus"]
categories: ["Matematika"]
math:
  enable: true
---

Ada satu momen kecil tahun lalu yang saya ingat sampai sekarang. Jam pelajaran terakhir kelas IX, materi sudah selesai, sisa waktu masih dua puluh menit. Iseng saja, saya buka laptop, proyektor menyala, dan saya ketik beberapa baris TikZ di depan mereka. Layar menampilkan sebuah lengkungan yang berpilin seperti bunga yang belum mekar sempurna. Anak paling belakang yang biasanya setengah tidur langsung berdiri, "Pak, itu gambar apaan? Kayak laba-laba!"

Saya tertawa. "Itu namanya kurva Lissajous. Dua ayunan sinus yang dipaksa bertemu."

Malam itu saya putuskan bahwa kurva ini layak dapat tempat di blog, sebab ternyata ia adalah salah satu bahan paling efektif untuk menjawab pertanyaan yang sering saya lempar di kelas: *untuk apa sih kita belajar fungsi sinus?* Jawaban yang biasa saya beri — gelombang, bunyi, pasang-surut — kadang terasa jauh. Kurva Lissajous memberi jawaban yang bisa dilihat langsung, dalam hitungan detik, di layar kelas.

<!--more-->

## Dari dua getaran yang tidak seirama

Kurva Lissajous muncul ketika kita menggerakkan sebuah titik dengan dua komponen yang sama-sama berayun, tetapi tidak harus seirama. Secara sederhana:

$$x(t) = A\sin(at + \delta), \qquad y(t) = B\sin(bt)$$

Perhatikan bahwa $t$ di sini bukan lagi sumbu yang digambar. Kalau di grafik fungsi sinus biasa kita melihat $y = \sin t$ dengan sumbu mendatar berisi nilai $t$, di kurva Lissajous justru $x$ *dan* $y$ sama-sama lahir dari $t$. Titik itu bergerak di bidang, dan $t$ hanya menjadi "waktu" yang tak terlihat — seperti denyut yang mengatur kapan titik itu di mana.

Dalam istilah yang biasa saya pakai di kelas: bayangkan dua anak berayun. Satu berayun ke kiri-kanan (itu arah $x$), satu berayun ke depan-belakang (itu arah $y$). Kalau keduanya berayun dengan irama yang sama persis dan mulai bersamaan, jejak gabungan mereka cuma garis lurus miring. Tetapi begitu iramanya berbeda — misalnya yang satu tiga ayunan sementara yang lain dua ayunan dalam waktu yang sama — jejaknya berpilin menjadi bentuk yang jauh lebih menarik.

Bentuk akhirnya ditentukan oleh perbandingan frekuensi $\frac{a}{b}$ dan pergeseran fase $\delta$. Perbandingan $3:2$ dengan $\delta = 90^\circ$ menghasilkan lengkungan berlobus tiga horizontal yang kita gambar hari ini.

## Menggambarnya dengan TikZ

TikZ punya cara yang pas untuk soal seperti ini: plot parametrik. Kita tidak menulis $y$ sebagai fungsi dari $x$; kita menulis keduanya sebagai fungsi dari parameter. Ini justru lebih jujur pada matematikanya.

```latex
\draw[aksen, line width=1.4pt, smooth, samples=400,
      domain=0:360, variable=\t]
  plot ({3*sin(3*\t+90)}, {3*sin(2*\t)});
```

Dua hal yang saya ingin tekankan ke siswa (dan sesama guru yang menyalin kode ini):

Pertama, `samples=400`. Kurva ini berpilin beberapa kali; kalau sampelnya terlalu sedikit, TikZ menghubungkan titik-titiknya secara kasar dan lengkungan jadi patah-patah. Saya pernah mencoba `samples=50` dan hasilnya seperti gambar anak SD yang menghubungkan titik dengan penggaris tak lengket. Jumlah sampel adalah harga yang kita bayar untuk kelancaran.

Kedua, sudut di TikZ dihitung dalam derajat, bukan radian. `3*\t+90` berarti tiga kali sudut ditambah sembilan puluh derajat — persis fase $\delta = 90^\circ$. Kalau terbiasa dengan $\pi/2$, ini jebakan kecil yang mudah lupa.

Berikut potongan kerangka gambar lengkapnya:

```latex
\draw[->,white!70] (-4.2,0) -- (4.3,0) node[right] {$x$};
\draw[->,white!70] (0,-3.2) -- (0,3.4) node[above] {$y$};
\draw[aksen,line width=1.4pt,smooth,samples=400,
      domain=0:360,variable=\t]
  plot ({3*sin(3*\t+90)},{3*sin(2*\t)});
\node at (0,-3.55)
  {$x(t)=3\sin(3t+90^\circ),\quad y(t)=3\sin(2t)$};
```

Grid halus di belakang kurva sengaja saya pertahankan. Pengalaman saya menggambar grafik-grafik untuk soal selama ini: grid membuat klaim "titik ini benar-benar di $(3,0)$" bisa diperiksa mata, bukan cuma dipercaya. Kurva yang cantik tetapi tidak bisa diverifikasi sama saja dengan jawaban tanpa langkah.

![](gambar-lissajous.png)

*Kurva Lissajous perbandingan frekuensi 3:2 dengan fase 90 derajat — hasil kompilasi TikZ yang sama persis dengan kode di atas.*

## Permainan "tebak sebelum gambar"

Setelah kurva pertama berhasil, kelas itu berubah jadi arena tebak-tebakan. Saya ubah satu angka saja — misalnya $3:2$ menjadi $2:3$ — dan minta mereka menebak bentuknya sebelum saya kompilasi ulang. "Diputar, Pak! Yang tadinya lebar jadi tinggi!" Tebakan yang benar, dan mereka menemukannya sendiri dengan menimbang mana sumbu yang menerima ayunan tiga kali.

Kemudian saya geser fasenya. $\delta = 0$ menghasilkan bentuk yang seperti angka delapan yang diikat rapat di tengah; $\delta = 45^\circ$ membuat ikatan tengah itu longgar, berputar sedikit; $\delta = 90^\circ$ melonggarkannya sampai penuh. Salah satu murid menyebutnya "kurva yang sedang bernapas", dan sampai sekarang saya memakai istilah itu di kelas-kelas berikutnya. Dari semua materi trigonometri, ini yang paling sering membuat siswa meminta "coba ubah angkanya lagi, Pak".

Ada pelajaran pedagogis di sini yang tidak saya rencanakan. Selama bertahun-tahun saya mengajarkan sinus sebagai fungsi: masukkan sudut, keluar nilai, gambar grafik bergelombang. Benar, tetapi statis. Kurva Lissajous memperkenalkan gagasan yang lebih dalam dengan biaya yang sangat murah: bahwa dua proses periodik bisa dikomposisi, dan komposisinya menghasilkan bentuk yang tidak bisa ditebak dari masing-masing bagian saja. Itu benih dari cara berpikir yang nanti — jauh di sana — mereka butuhkan untuk memahami gerak planet, sinyal suara, atau sekadar mengapa dua speaker yang tidak sinkron bisa menghasilkan bunyi yang berbeda.

## Untuk rekan guru yang ingin mencoba

Kalau Bapak/Ibu ingin memakai kurva ini di kelas, saya sarankan tiga langkah kecil. Pertama, jangan mulai dari $3:2$. Mulailah dari $1:1$ dengan fase $0$ — hasilnya garis miring sederhana — lalu geser fasenya pelan-pelan sampai menjadi lingkaran. Lingkaran dari dua sinus yang bersihkan itu selalu membuat kelas terdiam sebentar. Kedua, baru setelah itu naikkan salah satu frekuensi dan biarkan siswa menebak bentuknya dulu sebelum gambar muncul. Ketika menebak, mereka memodelkan; ketika gambar muncul, mereka mengoreksi modelnya sendiri. Ketiga, siapkan satu pertanyaan penutup: *kalau perbandingannya bilangan irasional, kira-kira jadi apa?* (Jawabannya: kurva yang tak pernah menutup dan perlahan mengisi seluruh kotak — cukup disebut, tidak perlu dibuktikan di SMP.)

Satu hal teknis terakhir. Seperti biasa, berkas TikZ lengkap siap kompilasi saya sertakan di folder artikel ini; butuh paket `tikz` dan `xcolor` saja, tidak ada yang eksotis. Warna latar dan aksennya saya samakan dengan gambar-gambar lain di blog ini, supaya kalau suatu saat materi-materi ini dijadikan satu dalam modul atau slide, semuanya terasa dari satu tangan.

Dua puluh menit iseng di akhir jam pelajaran ternyata melahirkan salah satu diskusi trigonometri yang paling hidup tahun itu. Kadang bahan ajar terbaik bukan yang saya siapkan semalam suntuk, melainkan yang saya ketik spontan di depan mereka — asal saya berani mengikuti rasa penasaran anak-anak ketika mereka berkata, "Pak, coba yang itu."

> 📎 **Berkas TikZ lengkap:** [lissajous-tikz.tex](tex/lissajous-tikz.tex) — siap kompilasi (butuh paket `tikz`).
