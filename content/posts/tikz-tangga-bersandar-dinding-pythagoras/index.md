---
title: "Tangga Bersandar di Dinding: Menggambar Soal Pythagoras dengan TikZ"
date: 2026-11-30T00:01:00+07:00
draft: false
authors: ["Gunanto"]
description: "Dinding, lantai, dan tangga membentuk segitiga siku-siku yang paling terkenal di matematika — catatan tentang menggambarnya dengan TikZ, lengkap dengan anak tangga dan tripel Pythagoras 3-4-5 dan 5-12-13."
featuredImage: "featured-image.webp"
tags: ["tikz", "pythagoras", "segitiga siku-siku"]
categories: ["Matematika"]
math:
  enable: true
---

Beberapa hari lalu saya meminjam tangga aluminium gudang sekolah untuk mengganti lampu mati di lorong kelas IX. Dua murid ikut memegangi kakinya, dan salah satu dari mereka bertanya, "Pak, kenapa tangga yang sama bisa mencapai jendela yang berbeda-beda tingginya?" Saya turun dan menyandarkan tangga itu ke dinding, lalu saya tunjuk tiga garisnya: dinding yang tegak, lantai yang mendatar, dan tangga yang miring. Tanpa disadari, kami sedang melihat segitiga siku-siku paling terkenal di matematika.

Soal tangga bersandar di dinding ini muncul di hampir setiap buku paket kelas VIII, tetapi gambarnya di buku kecil dan sering tanpa ukuran yang jelas. Murid menghafal rumusnya tanpa benar-benar melihat segitiganya. Karena itu, minggu ini saya menggambar ulang soal itu dengan TikZ — supaya angkanya bisa saya ubah-ubah, dan supaya murid melihat dulu segitiganya sebelum menghitung.

![Tangga sepanjang 5 meter dengan kaki 3 meter dari dinding mencapai tinggi 4 meter](tangga-3-4-5.png)
*Gambar 1. Tangga 5 m dengan kaki 3 m dari dinding mencapai tinggi 4 m — tripel 3-4-5.*

<!--more-->

## Segitiga yang Tersembunyi di Balik Tangga

Dinding berdiri tegak, lantai membentang mendatar, dan keduanya bertemu di sudut siku-siku. Begitu tangga disandarkan, terbentuklah segitiga siku-siku: titik A di ujung atas tangga, titik B di kaki dinding, dan titik C di kaki tangga. Sudut siku-sikunya ada di B.

Ketiga sisinya punya peran yang berbeda. Sisi AB adalah tinggi yang dicapai tangga di dinding, sisi BC adalah jarak kaki tangga dari dinding, dan sisi AC — tangganya sendiri — adalah sisi miring. Sisi miring selalu menjadi sisi terpanjang, dan inilah yang paling sering tertukar oleh murid. Mereka melihat tangga berdiri hampir tegak, lalu mengira tangga adalah sisi tegaknya. Padahal, selama tangga itu miring, ia tetap sisi miring.

Untuk Gambar 1 saya memakai angka paling ramah di kelas: kaki tangga 3 meter dari dinding, ujungnya 4 meter di atas lantai. Panjang tangganya dihitung dengan Teorema Pythagoras: $c^2 = a^2 + b^2$, sehingga $c^2 = 3^2 + 4^2 = 9 + 16 = 25$, dan $c = 5$ meter. Tiga bilangan 3, 4, dan 5 ini disebut tripel Pythagoras — tiga bilangan bulat yang memenuhi teorema itu.

## Menggambarnya dengan TikZ: Dinding, Lantai, dan Satu Garis Miring

Saya mulai dari dua garis yang paling mudah: lantai mendatar dan dinding tegak, keduanya navy dan tebal, ditambah garis arsir kecil di bawah lantai supaya jelas mana tanahnya.

```latex
% Lantai dan dinding
\draw[navy, very thick] (-0.9,0) -- (4.1,0);
\draw[navy, very thick] (0,0) -- (0,4.9);
% Garis arsir di bawah lantai
\foreach \x in {-0.6,-0.2,...,3.8} {
  \draw[navy, thin] (\x,0) -- (\x-0.15,-0.18);
}
% Tanda siku-siku di kaki dinding
\draw[navy, thick] (0.35,0) -- (0.35,0.35) -- (0,0.35);
```

Tangganya sendiri hanyalah satu garis dari titik A $(0,4)$ ke titik C $(3,0)$, digambar emas dan lebih tebal supaya ia menjadi pusat perhatian — ia memang pemeran utamanya.

```latex
% Tangga dari A=(0,4) ke C=(3,0)
\draw[emas, line width=2.2pt] (0,4) -- (3,0);
```

Ukuran-ukurannya saya letakkan di luar segitiga dengan garis berpanah dua arah berwarna teal: 4 m di sebelah kiri dinding, 3 m di bawah lantai, dan 5 m di sepanjang tangga. Label 5 m saya putar $-53{,}13^\circ$ mengikuti kemiringan tangga, supaya tulisannya sejajar dengan tangganya. Angka itu bukan angka ajaib — ia adalah sudut yang dibentuk tangga dengan lantai, dan murid kelas IX bisa menghitungnya sendiri dari $\tan \theta = \frac{4}{3}$.

## Anak Tangga: Detail Kecil yang Membuat Gambar Hidup

Satu garis miring saja sebenarnya sudah cukup untuk soalnya, tetapi garis itu belum terlihat seperti tangga. Yang membuatnya menjadi tangga adalah anak-anak tangganya — dan di sinilah TikZ terasa menyenangkan: sembilan anak tangga cukup ditulis dalam satu perulangan.

```latex
% Anak tangga: ruas tegak lurus tangga, arah (0.8, 0.6)
\foreach \t in {0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9} {
  \draw[navy, thick]
    ([shift={(0.18,0.135)}]$(0,4)!\t!(3,0)$) --
    ([shift={(-0.18,-0.135)}]$(0,4)!\t!(3,0)$);
}
```

Perulangan itu bekerja dengan dua ide. Pertama, `$(0,4)!\t!(3,0)$` adalah titik yang terletak sepersekian $\t$ di sepanjang tangga, dari A menuju C — jadi $\t = 0{,}1$ dekat dengan ujung atas, $\t = 0{,}9$ dekat dengan kaki. Kedua, setiap titik itu digeser sedikit ke dua arah yang berlawanan dengan `shift`, sehingga terbentuk ruas pendek yang melintasi tangga. Arah gesernya $(0{,}8, 0{,}6)$ tegak lurus terhadap arah tangga $(0{,}6, -0{,}8)$, karena hasil kali titik keduanya nol. Saya senang menunjukkan hitungan kecil ini ke murid: tegak lurus itu bukan soal perasaan, melainkan soal hasil kali titik yang sama dengan nol.

## Variasinya: Tripel 5-12-13

Satu gambar saja tidak cukup untuk meyakinkan murid bahwa polanya berlaku umum. Maka gambar kedua saya buat dengan tripel Pythagoras yang lain: kaki tangga 5 meter dari dinding, ujungnya 12 meter di atas lantai, dan panjang tangganya 13 meter. Periksanya: $5^2 + 12^2 = 25 + 144 = 169 = 13^2$. Cocok.

![Tangga sepanjang 13 meter dengan kaki 5 meter dari dinding mencapai tinggi 12 meter](tangga-5-12-13.png)
*Gambar 2. Tangga 13 m dengan kaki 5 m dari dinding mencapai tinggi 12 m — tripel 5-12-13.*

Karena gambar kedua jauh lebih tinggi, saya menggambarnya dengan skala diperkecil `x=0.34cm, y=0.34cm` supaya tinggi 12 satuan tetap muat di halaman. Isi kodenya sama persis — hanya angka koordinat dan skalanya yang berubah. Inilah keuntungan menggambar dengan kode: untuk soal baru, saya tidak menggambar ulang, hanya mengganti angka. Tangga 6-8-10, 9-12-15, bahkan 8-15-17, semuanya lahir dari pola yang sama.

Di kelas, kedua gambar ini saya pakai berurutan: yang pertama untuk menemukan rumusnya bersama-sama, yang kedua untuk menguji apakah murid berani menebak dulu sebelum menghitung. "Kakinya 5, tingginya 12 — menurut kalian tangganya berapa?" Biasanya ada yang menebak 17, karena 5 ditambah 12 sama dengan 17. Di situlah letak pelajarannya: sisi miring tidak pernah sama dengan jumlah kedua sisi tegaknya, dan kesalahan menebak itu justru yang membuat jawabannya diingat.

Soal untuk dicoba: tangga 10 meter disandarkan ke dinding dengan kaki 6 meter dari dinding. Berapa tinggi yang dicapai ujungnya? Jawabannya 8 meter — tripel 6-8-10. Sebaliknya, kalau jendela yang hendak dicapai berada 8 meter di atas lantai dan tangganya 10 meter, kaki tangga harus diletakkan 6 meter dari dinding. Murid yang paham polanya bisa memeriksa jawabannya sendiri tanpa kalkulator.

Kalau Bapak dan Ibu mengajar Teorema Pythagoras minggu ini, coba mulai dari tangga di gudang sekolah, bukan dari rumus. Biarkan murid melihat segitiganya dulu — dinding, lantai, dan satu garis miring.

> 📎 **Berkas TikZ lengkap:** [tangga-pythagoras.tex](tex/tangga-pythagoras.tex) — dokumen siap kompilasi (butuh paket `tikz`). Silakan ganti angka-angkanya untuk dokumen Anda sendiri.
