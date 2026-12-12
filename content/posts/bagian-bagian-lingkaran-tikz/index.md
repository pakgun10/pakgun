---
title: "Bagian-Bagian Lingkaran yang Digambar Jujur: Jari-jari, Diameter, Tali Busur, dan Apotema dengan TikZ"
date: 2026-11-29T20:30:00+07:00
draft: false
authors: ["Gunanto"]
description: "Materi lingkaran di kelas VIII selalu diawali bagian-bagiannya: jari-jari, diameter, tali busur, apotema. Dengan TikZ, saya akhirnya bisa menggambar semuanya dalam satu gambar yang tidak saling menyerobot."
featuredImage: "featured-image.webp"
tags: ["TikZ", "LaTeX", "lingkaran", "geometri"]
categories: ["Matematika"]
math:
  enable: true
---

Materi lingkaran di kelas VIII hampir selalu saya buka dengan pertanyaan yang terdengar sepele: "Kalau saya titik satu titik di papan, lalu menggambar banyak titik lain yang jaraknya sama dari titik pertama, bentuk apa yang muncul?" Anak-anak menjawab berdesakan: "Lingkaran, Pak!" Benar. Tapi begitu saya lanjutkan — "Sekarang sebutkan bagian-bagiannya" — jawaban mereka menurun drastis. Jari-jari, kata beberapa. Diameter, kata yang lain. Tali busur, biasanya hanya dari anak yang mengingat buku paketnya semalam. Apotema? Hampir selalu hening.

Hening itu bukan karena anaknya malas. Apotema memang bagian yang paling jarang kelihatan: dia tidak digambar di banyak soal, dia hanya "ada" di dalam lingkaran, garis pendek dari pusat yang berhenti tepat di tengah sebuah tali busur. Dan di lembar soal buatan saya sendiri dulu, apotema sering digambar tidak tegak lurus terhadap tali busurnya — cukup miring sehingga kalau dilihat sekilas tidak masalah, tapi kalau diukur, keliru. Anak yang jujur mengukur akan menemukan inkonsistensi itu. Beberapa akan bertanya. Sebagian besar hanya diam dan menurunkan rasa tidak percaya pada gambar-gambar di lembar matematika.

<!--more-->

Seperti bangun-bangun datar lain yang sudah saya pindahkan satu per satu ke TikZ, lingkaran ternyata salah satu yang paling bersahabat. Cukup satu perintah, dan lingkaran itu benar-benar bulat — bukan "kira-kira bulat" seperti hasil tangan saya di papan. Bagian-bagiannya pun bisa diletakkan di koordinat yang tepat, sehingga setiap klaim geometris yang saya tulis di soal benar-benar terlihat di gambar.

![](bagian-bagian-lingkaran.png)
*Satu lingkaran, empat bagian yang biasa muncul di soal: jari-jari $OP$, diameter $PQ$, tali busur $AB$, dan apotema $OM$ yang tegak lurus terhadap tali busurnya di titik tengah $M$.*

## Empat bagian, satu gambar

Untuk materi pengenalan, saya biasanya menggambar semuanya dalam satu gambar, bukan empat gambar terpisah. Alasannya sederhana: siswa perlu melihat bahwa bagian-bagian ini hidup berdampingan di dalam satu lingkaran yang sama, bukan sebagai definisi terpisah yang tidak saling berhubungan.

Koordinatnya saya pilih sengaja. Pusat lingkaran di $O(0,0)$, jari-jari 3 satuan. Titik $P$ di $(3,0)$ dan $Q$ di $(-3,0)$, sehingga $PQ$ benar-benar diameter — garis yang melalui pusat dan panjangnya tepat dua kali jari-jari. Titik $A$ di sudut $40°$ dan $B$ di $150°$ pada lingkaran, sehingga tali busur $AB$ miring seperti tali busur pada umumnya. Titik tengah $M$ lalu dihitung TikZ sendiri dari koordinat $A$ dan $B$, dan apotema $OM$ digambar ke sana.

Yang saya suka dari susunan ini: sifat apotema yang paling sering diuji — *apotema tegak lurus terhadap tali busur dan membaginya menjadi dua sama panjang* — tidak perlu saya klaim. Dia dijamin oleh konstruksinya. Tanda siku di $M$ bukan hiasan; dia muncul karena $M$ memang titik tengah $AB$ dan $OM$ memang ditarik dari pusat ke titik itu. Dalam koordinat, tegak lurus bukan harapan, tapi konsekuensi.

## Potongan kode yang saya pakai

Bagian inti dari gambar di atas kira-kira begini:

```latex
\coordinate (O) at (0,0);
\coordinate (P) at (0:3);
\coordinate (Q) at (180:3);
\coordinate (A) at (40:3);
\coordinate (B) at (150:3);

\draw[very thick,aksen] (O) circle (3);
\draw[thick,biru]  (O) -- (P);   % jari-jari
\draw[thick,hijau] (Q) -- (P);   % diameter
\draw[thick,biru]  (A) -- (B);   % tali busur

\coordinate (M) at ($(A)!0.5!(B)$);
\draw[thick,aksen,dashed] (O) -- (M);  % apotema
```

Satu baris yang paling saya sukai adalah deklarasi titik tengah:

```latex
\coordinate (M) at ($(A)!0.5!(B)$);
```

Sintaks `($(A)!0.5!(B)$)` artinya: titik yang berada tepat di tengah-tengah $A$ dan $B$. Saya tidak perlu menghitung koordinat $M$ dengan tangan — apalagi kalau tali busurnya miring, seperti di sini. TikZ yang menghitung, dan karena perhitungannya eksak, apotema yang digambar dari $O$ ke $M$ otomatis jujur pada sifat geometrisnya.

Perlu dicatat: untuk sintaks `($...$)` ini, preamble harus memuat pustaka `calc`:

```latex
\usetikzlibrary{calc}
```

Kalau lupa, kompilasi akan berhenti dengan error yang agak samar — pelajaran kecil yang pernah membuat saya mencari-cari cukup lama di masa-masa awal.

## Dari gambar ke hubungan antar bagian

Setelah gambar terpasang di papan (atau di slide), barulah hubungan-hubungan antar bagian bisa dibangun bersama siswa. Diameter adalah dua jari-jari yang berbaris: $d = 2r$. Ini kelihatan langsung dari gambar — $OP$ dan $OQ$ masing-masing jari-jari, dan bersama-sama mereka membentuk $PQ$.

Hubungan yang lebih menarik adalah antara jari-jari, tali busur, dan apotema. Kalau tali busur $AB$ punya panjang $c$, dan apotemanya $a$, maka setengah tali busur, apotema, dan jari-jari membentuk segitiga siku-siku:

$$r^2 = a^2 + \left(\frac{c}{2}\right)^2$$

Hubungan ini adalah pintu masuk yang bagus menuju teorema Pythagoras dalam konteks lingkaran, sekaligus alasan mengapa apotema layak mendapat perhatian lebih di kelas. Saya biasa memberi satu soal lanjutan: lingkaran berjari-jari 10, tali busur berpanjang 16, di mana letak tali busur itu dari pusat? Siswa yang paham gambar di atas akan langsung mencari $a$ dari $a^2 = 10^2 - 8^2 = 36$, sehingga $a = 6$. Siswa yang tidak pernah melihat hubungan ini biasanya tersesat sebelum memulai.

Perhatikan juga bahwa apotema tidak lain adalah *jari-jari terpendek yang mengarah ke tali busur*. Jarak pusat ke tali busur — frasa yang sering muncul di soal — sebenarnya adalah apotema. Siswa yang menyadari kesetaraan bahasa ini berhenti terganggu oleh variasi redaksi soal.

## Hening yang akhirnya terisi

Kelas terakhir yang memakai gambar ini berjalan berbeda dari tahun-tahun sebelumnya. Ketika saya tanya lagi di akhir pertemuan, "Apa itu apotema?", anak-anak tidak lagi menjawab dengan tatapan kosong. Satu anak bahkan menjawab dengan analoginya sendiri: "Jalan pintas dari pusat ke tali, Pak. Yang paling pendek."

Saya mencatat jawaban itu di jurnal digital saya malam harinya, karena itu bukan jawaban buku paket — itu bukti bahwa gambar yang jujur menumbuhkan pemahaman yang juga jujur. Anak bisa melihat dari gambar bahwa $OM$ memang terpendek dibanding jari-jari yang miring ke arah $A$ atau $B$, dan penemuan itu dia rumuskan dengan bahasanya sendiri.

> 📎 **Berkas TikZ lengkap:** [bagian-bagian-lingkaran.tex](tex/bagian-bagian-lingkaran.tex) — siap kompilasi (butuh paket `tikz` dan pustaka `calc`).

Gambar lingkaran yang benar memang terlihat sebagai hal kecil. Tapi bagi siswa yang mengukur gambar dengan penggaris karena tidak percaya, dan menemukan bahwa penggarisnya setia pada klaim soal — hal kecil itulah yang membangun kepercayaan pada keseluruhan mata pelajaran ini.
