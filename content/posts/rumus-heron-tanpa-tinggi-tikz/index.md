---
title: "Rumus Heron: Menghitung Luas Segitiga Tanpa Perlu Menggambar Tingginya"
date: 2026-12-01T22:30:00+07:00
draft: false
authors: ["Gunanto"]
description: "Saat tinggi segitiga tidak bisa digambar dengan rapi di kertas, rumus Heron menyelamatkan perhitungan luas. Catatan kecil dari kelas IX tentang s, akar, dan gambar TikZ yang jujur."
featuredImage: "featured-image.webp"
tags: ["TikZ", "LaTeX", "rumus Heron", "luas segitiga", "bangun datar"]
categories: ["Matematika"]
math:
  enable: true
---

Ada satu soal yang selalu saya berikan di kelas IX setiap kali kita selesai membahas luas segitiga. Soalnya sederhana: carilah luas segitiga $ABC$ yang panjang sisinya $AB = 5$ cm, $BC = 6$ cm, dan $CA = 7$ cm. Tidak ada gambar. Tidak ada tinggi. Hanya tiga sisi.

Kebanyakan murid langsung menulis rumus favorit mereka: luas sama dengan setengah dasar kali tinggi. Lalu mereka berhenti. Dasarnya jelas, mana satu saja dari tiga sisi itu bisa dianggap dasar. Tapi tingginya? Tidak diberikan. Beberapa anak mencoba menggambar segitiganya sendiri di buku, memperkirakan tingginya dengan mata, lalu menghitung luas dengan angka perkiraan itu. Jawaban mereka berbeda-beda, dan semua merasa perhitungannya benar.

<!--more-->

Di titik itu saya biasanya berhenti sejenak dan menanyakan sesuatu yang lebih mendasar: kalau tinggi segitiga tidak diberikan dan tidak bisa diukur dengan pasti, apakah luasnya jadi tidak bisa dihitung? Anak-anak terdiam. Ada yang menjawab "ya, nggak bisa, Pak." Ada yang ragu-ragu. Pertanyaan itu sengaja saya ajukan, karena jawaban yang benar sebenarnya tidak.

## Tinggi yang Sulit Digambar

Sebelum sampai ke rumus Heron, saya suka menunjukkan dulu mengapa persoalan ini nyata, bukan sekadar soal ujian yang iseng. Coba gambar segitiga dengan tiga sisi $5$ cm, $6$ cm, dan $7$ cm di kertas milimeter. Menempatkan sisi dasarnya mudah. Yang sulit adalah tingginya: ia harus ditarik tegak lurus dari titik puncak ke dasar, dan posisi kaki tegak lurus itu tidak kelihatan sebelum kita menghitungnya.

Kita bisa menghitungnya memakai Pythagoras. Bagilah dasar menjadi dua bagian, sebut saja $x$ dan $6-x$. Dari segitiga siku-siku di kiri, $h^2 = 25 - x^2$. Dari segitiga siku-siku di kanan, $h^2 = 49 - (6-x)^2$. Menyamakan keduanya dan menyelesaikannya memberi $x = 1$ cm, sehingga $h = \sqrt{24} = 2\sqrt{6}$ cm. Luasnya $\frac{1}{2} \cdot 6 \cdot 2\sqrt{6} = 6\sqrt{6} \approx 14{,}7$ cm$^2$.

Berhasil. Tapi perhatikan kerjanya: dua persamaan Pythagoras, pengurangan yang harus hati-hati, dan jawaban yang tetap memuat akar. Saya pernah memperkirakan waktu untuk soal seperti ini di papan tulis, dan butuh hampir satu penuh. Bagi sebagian murid, langkah yang paling menakutkan justru di awal: memutuskan di mana kaki tingginya jatuh. Kalau segitiganya tumpul, kaki itu bahkan jatuh di luar dasar, dan banyak anak tersesat di sana sebelum perhitungan dimulai.

## Jalan Pintas dari Aleksandria

Di sinilah rumus Heron masuk. Rumus ini dinamai dari Heron dari Aleksandria, ahli matematika dan mesin Yunani yang hidup sekitar abad pertama Masehi. Ide pokoknya menggembirakan bagi murid: **luas segitiga bisa dihitung hanya dari tiga sisi, tanpa tinggi sama sekali.**

Caranya, pertama hitung yang biasa disebut setengah keliling:

$$s = \frac{a+b+c}{2}$$

Lalu luasnya:

$$L = \sqrt{s(s-a)(s-b)(s-c)}$$

Untuk segitiga tadi, $s = \frac{5+6+7}{2} = 9$. Maka:

$$L = \sqrt{9 \cdot 4 \cdot 3 \cdot 2} = \sqrt{216} = 6\sqrt{6} \approx 14{,}7 \text{ cm}^2$$

Jawabannya persis sama dengan jalur Pythagoras yang panjang tadi. Saat saya meletakkan kedua perhitungan itu berdampingan di papan, satu kelas IX hening sebentar, lalu seorang murid berkata yang biasanya saya simpan sampai sekarang: "Jadi yang tadi kita kerjakan setengah jam itu ada jalur pendeknya, Pak?"

Ya. Dan ada sesuatu yang jujur juga di situ: jalur panjang tadi bukan sia-sia. Justru karena mereka pernah menghitung tingginya dengan susah payah, rumus Heron terasa seperti hadiah, bukan seperti hafalan baru yang dijatuhkan dari langit. Saya makin yakin dengan pola ini: rumus yang datang setelah perjuangan selalu bertahan lebih lama di kepala daripada rumus yang datang sebelum soal dibaca.

![](heron-segitiga.png)

*Segitiga dengan sisi 5, 6, dan 7 cm yang digambar dengan TikZ. Tinggi $2\sqrt{6}$ cm yang selama ini disembunyikan kini tampak jelas: ia jatuh tepat 1 cm dari titik A, hasil persamaan dua Pythagoras.*

## Ternyata Ada Alasan di Balik Akarnya

Anak-anak yang kritis biasanya menanyakan hal yang sama: dari mana rumus itu? Kalau saya hanya menjawab "rumus jadul dari jaman Yunani", saya kehilangan kesempatan yang bagus. Versi singkatnya bisa diceritakan begini: tinggi segitiga bisa dinyatakan dengan Pythagoras, lalu dimasukkan ke rumus setengah dasar kali tinggi. Setelah penjumlahan dan pengurangan disederhanakan dengan cermat, semua suku yang memuat tinggi itu lenyap, dan yang tersisa adalah bentuk $s(s-a)(s-b)(s-c)$ di dalam akar. Artinya, Heron tidak menemukan sesuatu dari dunia lain; ia hanya merapikan jalan yang sama yang tadi kita tempuh dengan susah payah.

Saya suka menutup bagian ini dengan satu pesan untuk murid: banyak rumus yang tampak seperti sulap sebenarnya adalah pekerjaan aljabar yang sudah diurus orang lain untuk kita. Kita boleh memakainya, tapi kita juga boleh tahu dari mana asalnya. Anak yang tahu itu tidak akan takut pada rumus panjang; ia akan melihatnya sebagai jalan pintas yang bisa dibongkar kalau perlu.

## Menggambar Segitiganya dengan TikZ

Untuk lembar kerja siswa, saya menggambar segitiga $5$–$6$–$7$ itu dengan TikZ. Di sinilah perhitungan tadi berguna dua kali: bukan hanya untuk mencari luas, tapi untuk mencari koordinat titik puncak. Kalau dasar $BC$ diletakkan dari $(0,0)$ ke $(6,0)$, dan kaki tinggi jatuh di $(1,0)$ (karena $x = 1$), maka puncak $A$ berada di $(1, 2\sqrt{6})$. Angka $2\sqrt{6} \approx 4{,}899$ itulah yang saya pakai sebagai koordinat y. Gambar jadi otomatis jujur: panjang sisi-sisinya benar-benar $5$, $6$, dan $7$ dalam skala gambar.

```latex
\begin{tikzpicture}[scale=1.2]
  % titik sudut: B(0,0), C(6,0), A(1, 2*akar6)
  \coordinate (B) at (0,0);
  \coordinate (C) at (6,0);
  \coordinate (A) at (1,4.899);
  \draw[very thick, fill=yellow!20] (B) -- (C) -- (A) -- cycle;
  \draw[dashed] (A) -- (1,0) node[below] {\small $D$};
  \draw (1,0.15) rectangle (1.15,0) ; % siku di D
  % label sisi
  \node[left]  at ($(B)!0.5!(A)$) {$5$};
  \node[right] at ($(C)!0.5!(A)$) {$7$};
  \node[below] at ($(B)!0.5!(C)$) {$6$};
  \node[above right] at (A) {$A$};
  \node[below left]  at (B) {$B$};
  \node[below right] at (C) {$C$};
\end{tikzpicture}
```

Satu kebiasaan yang saya pegang sejak lama: gambar soal tidak boleh mengelabui. Kalau segitiga $5$–$6$–$7$ digambar asal, misalnya dengan puncak tepat di tengah dasar, murid yang teliti akan mengukur dan menemukan bahwa gambar bohong. Gambar yang koordinatnya dihitung dari Pythagoras seperti di atas tidak punya lubang seperti itu. File lengkap yang siap kompilasi saya sertakan di akhir tulisan ini.

## Di Luar Kelas: Kapan Rumus Ini Berguna Sungguhan

Ada dua situasi di mana rumus Heron bukan sekadar jalur pintas tapi satu-satunya jalan masuk. Pertama, soal cerita konteks lokal yang saya sering buat: sebidang tanah berbentuk segitiga dengan ketiga sisinya diketahui dari hasil pengukuran di lapangan. Dalam praktik sesungguhnya, pemilik tanah memang mengukur sisi, bukan tinggi; tidak ada yang berjalan di tengah kebun sambil menarik garis tegak lurus. Rumus setengah dasar kali tinggi murni perkara buku; rumus Heron murni perkara dunia.

Kedua, di aplikasi GeoGebra atau di media matematika interaktif yang saya bangun, luas segitiga yang digambar bebas oleh pengguna paling gampang dihitung dari panjang tiga sisinya. Tinggi segitiga sembarang itu rumit posisinya, sementara $s(s-a)(s-b)(s-c)$ tinggal substitusi. Saya pernah menyalahgunakan rumus yang salah di versi awal aplikasi dan luas yang tampil tidak cocok dengan yang terlihat. Sejak itu rumus Heron jadi bawaan tetap di kode saya.

## Penutup: Yang Tidak Diberikan Bukan Berarti Tidak Dihitung

Rumus Heron termasuk materi yang sering dilewati di buku paket, mungkin karena ia bukan bagian wajib ujian. Tapi justru materi sampingan seperti ini sering menjadi ruang paling enak untuk mengajarkan sesuatu yang lebih besar dari rumusnya sendiri: bahwa soal yang tampak buntu, soal yang "tidak punya data yang cukup", kadang hanya butuh alat yang berbeda. Murid-murid saya tidak akan lupa hari ketika soal segitiga tanpa tinggi itu akhirnya tuntas, dan keriuhan kecil yang muncul begitu dua jalur berbeda memberi jawaban yang persis sama.

Kalau Bapak/Ibu ingin mencoba di kelas, urutan yang saya sarankan sederhana: berikan dulu soalnya, biarkan mereka tersesat sebentar di Pythagoras, baru tawarkan jalan pintasnya. Gambar TikZ di atas bisa dipakai apa adanya, dan berkas lengkapnya siap kompilasi di bawah.

> 📎 **Berkas TikZ lengkap:** [heron-segitiga.tex](tex/heron-segitiga.tex) — siap kompilasi (butuh paket `tikz`).
