---
title: "Menggambar Jaring-Jaring Kerucut dengan TikZ: Gabus yang Jadi Kipas"
date: 2026-11-30T12:30:00+07:00
draft: false
authors: ["Gunanto"]
description: "Cerita mengajar jaring-jaring kerucut dengan gabus di kelas, dan bagaimana TikZ membantu menggambar juring serta lingkaran alas dengan ukuran yang jujur."
featuredImage: "featured-image.webp"
tags:
  - TikZ
  - Geometri
  - Bangun Ruang Sisi Lengkung
  - Jaring-Jaring
categories:
  - Matematika
math:
  enable: true
---

Bapak/Ibu, kalau ada materi yang paling bikin meja saya penuh serpihan, mungkin jaring-jaring kerucut. Untuk jaring-jaring balok atau prisma, kertas karton cukup: semua sisinya datar, tinggal mengukur, memotong, dan melipat. Tapi kerucut? Begitu saya menyebut kata "jaring-jaring kerucut" di kelas IX tahun lalu, banyak murid menggambar segitiga dan lingkaran seadanya, lalu menempelkan keduanya di mana saja di karton. Saat dilipat, lingkaran itu melayang tidak menempel di tepi juring. Kelas tertawa, dan di situlah pelajaran sebenarnya dimulai.

<!--more-->

## Bahan yang Paling Jujur: Gabus dan Benang

Akhirnya saya menyerah pada karton dan mengganti bahan. Saya bawa gabus pipih bekas bungkus alat peraga, peniti, dan benang. Dengan peniti di satu titik dan benang yang bisa diputar, juring lingkaran bisa "digambar" di gabus dengan radius mana pun. Murid tinggal menentukan berapa lebar juring, lalu menarik benang busurnya, dan menyisakan bagian datar untuk lingkaran alas.

Anak-anak segera menemukan sendiri hubungan yang biasanya saya tuangkan lewat ceramah: keliling lingkaran alas harus **persis sama panjang dengan busur juring**. Kalau busurnya terlalu pendek, lingkaran alas tidak menempel. Kalau terlalu panjang, alas jadi melompong. Tidak ada rumus yang perlu saya pertahankan dengan suara keras; gabus dan benang yang menegakkan itu.

$$
\text{Panjang busur juring} = 2\pi r = \frac{\alpha}{360^\circ} \cdot 2\pi L
$$

dengan $r$ jari-jari alas, $L$ jari-jari juring (yang di bangun kerucut menurunkan garis pelukis, atau biasa ditulis $s$), dan $\alpha$ besar sudut pusat juring. Dari situ murid menurunkan sendiri:

$$
\alpha = \frac{r}{L} \cdot 360^\circ
$$

Seorang murid, sebut saja Ratna, menulis di lembar kerjanya kalimat yang sampai sekarang saya ingat: "Jadi alasnya ikut menentukan bentuk topinya." Ya, persis. Jaring-jaring kerucut itu topi, dan lebar juring diputuskan oleh lingkaran alasnya, bukan sebaliknya.

## Masalah Muncul Saat Masuk Kertas dan LKS

Minggu berikutnya, saat latihan di Lembar Kegiatan Siswa, semangat gabus itu tidak sepenuhnya terbawa. Gambar jaring-jaring di LKS sering digambar asal: juringnya terlalu ramping padahal alasnya besar, atau lingkaran alasnya menempel di tempat yang salah. Murid yang kemarin paham lewat gabus menjadi ragu lagi, karena gambar di kertas menyampaikan hubungan yang berbeda dari yang mereka alami semalam.

Di sinilah TikZ masuk dalam kebiasaan saya menyiapkan bahan ajar. Saya tidak menggambar ulang di papan dengan tebakan tangan; saya menggambar dengan koordinat yang bisa dipertanggungjawabkan. Ide dasarnya sederhana: kerucut dengan jari-jari alas $r$ dan tinggi $t$ digambar sebagai segitiga plus elips pipih untuk alas, sedangkan juringnya dihitung dari perbandingan $\alpha = \frac{r}{L} \cdot 360^\circ$.

Berikut potongan inti dari berkas TikZ yang saya pakai di artikel ini (berkas lengkapnya tersedia di bagian akhir):

```latex
\draw[thick] (-1.4,0) arc (180:360:1.4 and 0.42);
\draw[thick,dashed] (-1.4,0) arc (180:0:1.4 and 0.42);
\draw[thick] (-1.4,0) -- (0,2.6) -- (1.4,0) -- cycle;

% jaring: juring + lingkaran alas
\draw[thick] (0,2.6) -- (-1.4,0);
\draw[thick] (0,2.6) -- (1.4,0);
\draw[thick] (-1.4,0) arc (180:360:1.4 and 0.42);
\draw[thick,fill=white] (0,-1.35) circle (1.0);
```

Ada dua hal di kode yang biasanya saya tekankan ke rekan guru yang baru mulai dengan TikZ. Pertama, elips pipih `1.4 and 0.42` adalah cara jujur menggambar lingkaran alas yang dilihat miring dari depan; ini bukan hiasan, tapi tanda perspektif. Kedua, lingkaran alas di jaring saya letakkan menempel di bawah busur juring `(0,-1.35)`, bukan di tempat kosong yang enak dilihat. Jika posisinya digeser, murid akan menangkap pesan yang salah: bahwa alas boleh lepas dari juring.

![Kerucut dan jaring-jaringnya yang digambar dengan ukuran konsisten: lingkaran alas menempel pada busur juring](jaring-kerucut-diagram.png)

*Gambar di atas adalah hasil kompilasi nyata dari berkas TikZ di artikel ini — geometrinya sama dengan yang dibahas, bukan ilustrasi tempelan.*

## Verifikasi yang Bisa Dilakukan Murid

Yang saya suka dari gambar yang dibuat dengan koordinat: murid bisa memverifikasinya sendiri. Dengan penggaris di layar atau di kertas cetak, mereka mengukur panjang garis pelukis $L$ pada juring dan membandingkan dengan garis pelukis di kerucut — harus sama. Mereka juga bisa mengukur keliling lingkaran alas dan membandingkan dengan busur juring. Kalau angkanya tidak cocok, gambar boleh dipersoalkan.

Kebiasaan kecil ini penting. Sebagian besar gambar di buku tidak pernah diminta untuk diukur, dan murid terbiasa memperlakukan gambar sebagai hiasan. Padahal dalam matematika, gambar yang benar adalah argumen. Ketika murid menemukan bahwa gambar TikZ di lembar kerja saya lulus uji ukur, mereka mulai meminta hal yang sama pada gambar lain — dan kadang menemukan gambar LKS yang tidak lulus. Itu diskusi kelas paling hidup yang pernah saya dengar tentang "gambar yang jujur".

## Dari Gabus ke Latihan

Untuk latihan, saya biasa memberi tiga kasus berurutan. Pertama, kerucut dengan $r$ dan $t$ yang mudah, misalnya $r = 7$ cm dan $t = 24$ cm, sehingga $L = 25$ cm melalui Pythagoras. Murid menghitung $\alpha = \frac{7}{25} \cdot 360^\circ = 100{,}8^\circ$, lalu menggambar juringnya di kertas lingkaran. Kedua, kasus dibalik: juring dengan sudut $120^\circ$ dan $L = 12$ cm; murid mencari $r$, lalu $t$. Ketiga, tanpa angka: hanya sketch hubungan "jika $r$ diperbesar, apa yang terjadi pada $\alpha$?" — jawaban gabus tadi, sekarang dalam bahasa rasio.

Latihan ketiga yang paling sering dilewatkan rekan guru, dan paling murid sayangi. Ia menuntut berpikir tentang hubungan, bukan mengejar angka, dan murid yang kemarin gagal di hitungan tetap bisa menang di sini.

## Menutup: Kejujuran yang Berulang

Tahun ini, ketika materi jaring-jaring kerucut tiba lagi, saya tidak lagi mengulang kegagalan karton dari depan kelas. Gabus dan benang tetap muncul, TikZ tetap jadi alat saya menyiapkan gambar yang bisa diukur murid, dan kelasnya berjalan lebih cepat. Yang berubah hanyalah urutan kejujuran: dulu gambar yang menyampaikan salah, sekarang gabus yang mengajarkan, lalu gambar yang meneguhkan.

Kalau Bapak/Ibu ingin mencoba, berkas TikZ lengkapnya siap kompilasi. Sesuaikan angka $r$, $L$, dan $\alpha$ dengan soal yang Bapak/Ibu berikan — satu baris koordinat yang diubah, dan gambar mengikuti dengan jujur.

> 📎 **Berkas TikZ lengkap:** [jaring-jaring-kerucut.tex](tex/jaring-jaring-kerucut.tex) — siap kompilasi (butuh paket `tikz`).
