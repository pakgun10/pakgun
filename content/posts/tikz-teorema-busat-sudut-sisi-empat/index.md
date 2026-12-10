---
title: "Empat Sudut, Empat Busur: Menggambar Teorema Sudut pada Segi Empat dengan TikZ"
date: 2026-12-10T02:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Cerita kelas tentang miskonsepsi 360 derajat, teorema jumlah sudut segi empat, dan bagaimana TikZ membantu saya menggambar busur sudut yang satu simbolnya sudah jujur."
featuredImage: "featured-image.png"
tags: ["teorema busat sudut segi empat", "tikz", "geometri", "miskonsepsi"]
categories: ["Matematika"]
math:
  enable: true
---

Kesalahan kecil itu sering lewat begitu saja di lembar ulangan: jawaban benar, simbol busurnya yang salah. Bayang-bayang segitiga selalu muncul ketika saya membaca artikel-blog-sebelumnya tentang jumlah sudut segi tiga, tetapi kini bayangan itu berpindah: bagaimana dengan empat sudut? Di kelas, anak-anak hafal 360 derajat, tetapi simbol busurnya sering mereka anggap sama saja.

<!--more-->

## Soal Ulangan yang Membocorkan Kebiasaan

Suatu hari saya mengoreksi jawaban siswa tentang sudut pada bangun datar empat sisi. Jawaban angkanya benar semua, tetapi simbol busur sudutnya salah: mereka menandai sudut 95 derajat dengan simbol yang seharusnya untuk sudut 85 derajat. Saya bertanya balik: 'Kenapa simbolnya sama?' Mereka menjawab bercanda: 'Biar hemat tinta, Pak.'

Di titik itu saya sadari bahwa hafalan rumus jumlah sudut segi empat tidak cukup. Saya perlu memperlihatkan konsekuensinya: kalau semua sudut ditandai simbol busur tunggal, dua sudut menjadi kelihatan sama besar padahal bedanya bisa 20 derajat.

## Menggambar Bangun dengan Simbol Busur yang Jujur

Untuk pelajaran berikutnya saya siapkan gambar jujur: satu bangun segi empat dengan simbol busur tunggal pada sudut pertama dan busur ganda pada sudut lainnya. Kontras ini yang membuat siswa berhenti dan membaca. Kuncinya: dua simbol berbeda harus terlihat jelas.

Diagramnya saya buat dengan TikZ. Posisi titik dan busurnya saya gambar dengan koordinat yang proporsional, bukan yang asal-asalan.

```latex
\begin{tikzpicture}[scale=1]
  \draw[thick] (0,0) -- (4,0) -- (4,3) -- (1,3) -- cycle;
  \draw (0,0) node[below left] {$A$}
        (4,0) node[below right] {$B$}
        (4,3) node[above right] {$C$}
        (1,3) node[above left] {$D$};
  \draw[fill=F7B538!40] (0,0) -- (0.7,0) arc[start angle=0, end angle=36.87, radius=0.7] -- cycle;
  \draw (0.7,0) arc[start angle=0, end angle=36.87, radius=0.7];
\end{tikzpicture}
```

Gambar di atas baru menunjukkan satu sudut. Saya tambahkan busur untuk sudut-sudut lainnya dengan radius berbeda supaya tidak tumpang tindih:

```latex
\begin{tikzpicture}[scale=1]
  \draw[thick] (0,0) -- (4,0) -- (4,3) -- (1,3) -- cycle;
  \draw (0,0) node[below left] {$A$}
        (4,0) node[below right] {$B$}
        (4,3) node[above right] {$C$}
        (1,3) node[above left] {$D$};
  \draw[fill=F7B538!40] (0,0) -- (0.7,0) arc[start angle=0, end angle=36.87, radius=0.7] -- cycle;
  \draw (0.7,0) arc[start angle=0, end angle=36.87, radius=0.7];
  \draw (4,0) ++(0,0.7) arc[start angle=90, end angle=143.13, radius=0.7];
  \draw (4,3) ++(0,-0.7) arc[start angle=270, end angle=216.87, radius=0.7];
  \draw (1,3) ++(0,-0.7) arc[start angle=270, end angle=180, radius=0.7];
\end{tikzpicture}
```

Hasilnya seperti berikut:

![](busur-sudut.png)
*Empat busur sudut pada segi empat ABCD. Busur satu garis untuk sudut pertama, dua garis untuk sudut lainnya — perbedaan yang terlihat, bukan cuma dibaca.*

## Teorema Jumlah Sudut Segi Empat

Sekarang teorema pengujungnya: jumlah keempat sudut segi empat selalu $360^\circ$.

$$\angle A + \angle B + \angle C + \angle D = 360^\circ$$

Saya tarik garis diagonal $AC$ untuk memecah segi empat menjadi dua segitiga. Setiap segitiga menyumbang $180^\circ$, jadi dua segitiga = $360^\circ$. Ide ini yang membuat teorema terasa seperti penemuan, bukan hafalan.

![](diagonal-segitiga.png)
*Garis diagonal $AC$ memecah segi empat menjadi dua segitiga. Jumlah sudutnya menjadi dua kali $180^\circ$.*

## Aktivitas Kelas: Menebak lalu Membuktikan

Di kelas VII B saya mencoba alur sederhana. Pertama, siswa menebak besaran keempat sudut dari gambar. Kedua, mereka mengukur dengan busur derajat. Ketiga, mereka menjumlah. Selisih antara tebakan dan hasil ukuran biasanya kecil — tetapi justru selisih kecil itulah yang membuat mereka merasa ukurannya bermakna.

Sekitar pertengahan jam pelajaran, salah satu kelompok berdebat sendiri. Mereka tidak sepakat berapa besar sudut $D$ sebelum mengukurnya. Satu anak bersikeras sekitar $100^\circ$, temannya yakin lebih kecil. Ketika busur derajat akhirnya menyentuh kertas dan jarumnya berhenti di $95^\circ$, keduanya tertawa — dua-duanya keliru, dan justru itu yang membuat mereka ingat. Angka $95^\circ$ itu kemudian mereka tulis dengan simbol busur tunggal, sementara sudut lainnya mereka beri simbol berbeda. Tidak ada yang mengoreksi mereka lagi soal simbol hari itu.

Alurnya saya rangkum dalam tiga langkah sederhana:

![](alur-kelas.png)
*Tiga langkah kegiatan: menebak, mengukur, lalu membandingkan.*

Untuk soal latihan, saya pakai pola yang berulang:

Untuk soal latihan, saya pakai pola yang berulang:

> Diketahui segi empat $ABCD$ dengan $\angle A = 95^\circ$, $\angle B = 85^\circ$, dan $\angle C = 100^\circ$. Tentukan $\angle D$.

Langkah penyelesaian yang saya inginkan bukan langsung $360$ dikurangi sembarangan, tetapi siswa menulis dulu teorema, menyusun langkah, dan menutup dengan satuan derajat yang jelas.

## Kesimpulan

Simbol busur yang benar bukan perkara kosmetik. Ia adalah bagian dari bahasa geometri yang bisa dibaca ulang orang lain. Ketika siswa menandai sudut dengan simbol yang tepat, mereka juga sedang melatih kebiasaan menyimpan informasi dalam bentuk yang bisa dipercaya. Dan TikZ, dengan segala keterbatasannya, memaksa saya menggambar dengan koordinat yang jujur — sesuatu yang tidak selalu saya dapat dari sketsa papan tulis yang buru-buru.

## Ketika Simbol Busur Menjadi Bahasa Bersama

Ada satu kejadian kecil di akhir pelajaran yang tidak akan saya lupa. Seorang siswa menunjuk gambar di papan, lalu bertanya, "Pak, kalau simbol busurnya diganti, apakah angkanya ikut berubah?" Pertanyaan itu sebenarnya menyentuh inti persoalan. Saya balik: "Kalau angkanya berubah, apa yang harus berubah?" Kelas hening sejenak, lalu seseorang menjawab, "Simbolnya, Pak. Soalnya dua sudut yang beda besar tidak boleh satu simbol."

Dari percakapan sesederhana itu, saya tahu konsepnya mendarat. Bukan karena saya menjelaskan dengan fasih, tetapi karena mereka sempat mengamati gambar lebih lama daripada biasanya. Gambar TikZ yang tergantung di proyektor itu diam-diam bekerja: setiap busur, setiap label, setiap posisi titik sudah dipikirkan sebelumnya, sehingga siswa tidak sibuk mencari-cari kesalahan gambar dan bisa langsung menuju isinya.

## Penutup Kecil: Kertas dan Layar

Saya tidak mengganti semua kegiatan gambar tangan di kelas dengan TikZ. Jauh dari itu. Siswa tetap perlu merasakan busur derajat di tangan mereka, garis yang miring karena tangan yang gemetar, dan coretan yang dihapus lima kali. Yang saya lakukan hanyalah memberi mereka contoh gambar yang benar terlebih dahulu — gambar yang jujur pada koordinat, pada proporsi, dan pada simbolnya. Setelah itu, tangan mereka yang bekerja di kertas. Perbedaan hasilnya nyata: gambar tangan siswa yang tadinya sering mengganti besar-kecil sudut sesuka hati kini lebih sering saya lihat mereka mengukur dulu, menggambar kemudian.

Dan kalau Bapak/Ibu Guru ingin mencoba, mulailah dari satu bangun saja — segi empat dengan empat busurnya. Cukup satu malam untuk membuat berkasnya, dan manfaatnya terasa di beberapa pertemuan berikutnya.

> 📎 **Berkas TikZ lengkap:** [tikz-teorema-busat-sudut-sisi-empat.tex](tex/tikz-teorema-busat-sudut-sisi-empat.tex) — siap kompilasi (butuh paket `tikz`).
