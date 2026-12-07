---
title: "Menggambar Lingkaran beserta Persamaannya di Bidang Koordinat dengan TikZ"
date: 2026-12-06T16:30:00+07:00
draft: false
authors: ["Gunanto"]
description: "Dari titik pusat dan jari-jari ke persamaan x² + y² = r²: bagaimana TikZ membantu saya menggambar lingkaran di bidang koordinat yang jujur pada koordinatnya."
featuredImage: "featured-image.webp"
tags: ["TikZ", "Geometri", "Aljabar", "Lingkaran"]
categories: ["Matematika"]
math:
  enable: true
---

Ada satu momen yang tidak pernah saya lupa: waktu mengajar lingkaran di kelas VIII, seorang siswa bertanya, "Pak, kalau lingkarannya digeser, persamaannya ikut pindah nggak?" Pertanyaan itu sederhana, tapi menohok. Selama berhari-hari kami sudah menggambar lingkaran di papan tulis, mengukur jari-jari dengan jangka, dan menghitung keliling — tapi persamaannya baru muncul di bab berikutnya, seolah-olah dua hal itu hidup di dunia yang berbeda. Lingkaran yang digambar bebas, persamaan yang dicatat bebas pula, tidak pernah bertemu di satu bidang yang sama.

<!--more-->

Padahal justru di situlah letak kekuatan matematikanya. Lingkaran bukan sekadar bentuk yang bulat; ia adalah kumpulan titik-titik yang punya janji yang sama: jaraknya ke satu titik pusat selalu sama. Ketika janji itu ditulis dengan bahasa aljabar, lahirlah persamaan. Dan ketika saya mulai menggambar lingkaran di bidang koordinat dengan TikZ, saya sadar bahwa gambar yang baik memaksa saya berpikir seperti persamaannya.

## Lingkaran yang Punya Alamat

Bedanya dengan gambar lingkaran di kertas kosong: di bidang koordinat, lingkaran punya alamat. Pusatnya di titik tertentu, jari-jarinya sepanjang angka tertentu. Sebuah lingkaran berpusat di $O(0,0)$ dengan jari-jari $r$ adalah kumpulan semua titik $P(x,y)$ yang jaraknya ke pusat tepat $r$:

$$\sqrt{(x-0)^2 + (y-0)^2} = r \quad\Longleftrightarrow\quad x^2 + y^2 = r^2$$

Ketika pusatnya pindah ke $(a,b)$, tinggal mengganti titik acuan:

$$(x-a)^2 + (y-b)^2 = r^2$$

Ini persis pertanyaan siswa saya waktu itu. Jawabannya: ya, geser lingkarannya, persamaannya ikut pindah — karena $a$ dan $b$ menuliskan alamat pusatnya. Tetapi menjelaskan dengan kalimat saja rasanya kurang. Saya ingin gambar yang menunjukkan hal itu, bukan sekadar menutupi.

## Kode TikZ yang Saya Pakai

Untuk gambar di artikel ini, lingkarannya sengaja saya buat paling sederhana dulu: pusat di titik asal, jari-jari 5, pada bidang koordinat $-10$ sampai $10$.

```latex
\begin{tikzpicture}[scale=0.55]
  \draw[very thin] (-10,-10) grid (10,10);
  \draw[->,thick] (-10,0) -- (10,0) node[below left] {$x$};
  \draw[->,thick] (0,-10) -- (0,10) node[below left] {$y$};
  \draw[thick] (0,0) circle (5);
  \fill (0,0) circle (3pt) node[below right] {$O(0,0)$};
\end{tikzpicture}
```

Perhatikan baris `\draw (0,0) circle (5);`. Di sinilah kejujuran TikZ terasa: angka $5$ itu bukan sekadar "besar kecilnya lingkaran", melainkan jari-jari dalam satuan koordinat. Karena skala $0.55$ cm per satuan, lingkaran yang muncul di kertas benar-benar berjari-jari $5$ satuan pada bidang tersebut. Kalau saya ubah pusatnya jadi `(3,2)`, gambar akan bergeser, dan secara aljabar persamaannya berubah jadi $(x-3)^2 + (y-2)^2 = 25$. Gambar dan persamaan bergerak berbarengan — tidak ada ruang untuk gambar yang bohong.

![](diagram-lingkaran.png)
*Gambar lingkaran yang saya hasilkan dari kode di atas, lengkap dengan titik $P(3,4)$, jari-jari, dan garis singgung di titik itu. Berkas sumber lengkapnya tersedia di bawah.*

## Menguji Titik di Bawah Kompas TikZ

Gambar jadi lebih hidup ketika saya menaruh satu titik pada lingkaran. Saya pilih $P(3,4)$ — trio Pythagoras favorit saya, karena $3^2 + 4^2 = 5^2$, jadi titik itu memang tepat berada di lingkaran $x^2 + y^2 = 25$. Titik seperti ini juara untuk mengajar: siswa bisa memverifikasi sendiri.

\begin{align}
3^2 + 4^2 &= 9 + 16 = 25 \\
&= 5^2
\end{align}

Dari titik $P$ ini ada dua cerita yang bisa ditarik di kelas. Pertama, segitiga siku-siku yang terbentuk dari pusat $O$, proyeksi koordinatnya, dan titik $P$: sisi-sisinya 3, 4, dan 5. Kedua, garis singgung di $P$. Saya selalu terkejut betapa jarang siswa sadar bahwa gradien garis singgung bisa dihitung, bukan ditebak dengan memutar penggaris. Jari-jari $OP$ punya gradien $\tfrac{4}{3}$, dan garis singgung tegak lurus jari-jari, sehingga gradiennya $-\tfrac{3}{4}$:

$$y - 4 = -\tfrac{3}{4}(x - 3) \quad\Longleftrightarrow\quad 3x + 4y = 25$$

Bentuk $3x + 4y = 25$ ini cantik sekali — angka 3 dan 4 dari koordinat titik singgung, angka 25 dari $r^2$. Saya sengaja menarik garis singgung itu di gambar TikZ, dengan koordinat ujung segmen yang juga dihitung dari persamaannya (bukan dikira-kira). Kalau garis itu tidak menyinggung lingkaran tepat di $P$, kompiler tidak akan protes — tapi mata saya dan mata siswa akan. Justru kesalahan gambar yang terlihat seperti ini yang menjadi bahan diskusi kelas yang baik.

## Ketika Pusatnya Tidak di Titik Asal

Minggu berikutnya, kami lanjut ke lingkaran yang pusatnya tidak di $(0,0)$. Di TikZ, perbedaannya hanya satu angka: `(0,0)` menjadi `(a,b)`. Tetapi di persamaan, yang muncul adalah bentuk $(x-a)^2 + (y-b)^2 = r^2$ — dan di sinilah miskonsepsi klasik menyerang.

Banyak siswa membaca $(x-2)^2 + (y+1)^2 = 9$ sebagai "pusat di $(2,1)$". Tanda $-2$ dan $+1$ yang berbeda arah itu memang menjebak. Cara saya mengatasinya lewat gambar: saya minta mereka membayangkan menggeser lingkaran $(x)^2 + (y)^2 = 9$ dua satuan ke kanan dan satu satuan ke bawah di layar. $+1$ dalam tanda $(y+1)$ berarti turun, bukan naik — karena pusat yang turun membuat $y$-nya selalu lebih kecil $1$ dibanding titik-titik di lingkaran aslinya. Menulis $(y - (-1))$ berdampingan dengan $(y+1)$ biasanya membuat kelas sepakat: bentuk baku itu memang membaca *kebalikan* dari arah geraknya.

Ada juga nilai tambah ketika persamaan dikembalikan ke bentuk akar. Panjang jari-jari dari $(x-2)^2 + (y+1)^2 = 9$ adalah $r = \sqrt{9} = 3$. Kalau soalnya disulap jadi $(x-2)^2 + (y+1)^2 = 17$, jari-jarinya jadi $\sqrt{17}$ — bilangan irasional yang tidak "rapi". Justru di sini siswa belajar bahwa gambar lingkaran tidak peduli angkanya rapi atau tidak: selama persamaannya jujur, lingkarannya juga jujur.

## Kenapa Saya Makin Yakin pada Gambar yang Dihitung

Menggambar lingkaran dengan jangka di papan tulis tidak pernah salah secara geometri — jangka itu memang menunjukkan jarak. Tetapi jangka tidak tahu koordinat. Begitu lingkaran harus hidup di bidang koordinat dan berdamai dengan persamaannya, ketelitian yang dibutuhkan berubah: pusat harus di titik yang benar, jari-jari harus dalam satuan yang benar, dan titik-titik kunci (seperti titik singgung) harus benar-benar terletak di lingkaran.

TikZ memaksa saya memenuhi semua itu, karena setiap objek saya tulis sebagai koordinat. Dan justru keterpaksaan itulah yang membuatnya jadi media mengajar yang jujur. Ketika siswa melihat garis singgung $3x + 4y = 25$ menyentuh lingkaran di satu titik saja — titik yang persis sama dengan $P(3,4)$ yang mereka verifikasi sendiri lewat Pythagoras — mereka tidak lagi menghafal bahwa "garis singgung menyentuh di satu titik". Mereka melihat janji aljabar yang ditepati oleh gambar.

Pertanyaan siswa saya tentang lingkaran yang digeser akhirnya saya jawab di kelas berikutnya dengan dua gambar berdampingan: satu berpusat di titik asal, satu bergeser. Keduanya saya gambar dengan kode yang hanya berbeda satu angka. Saya tidak perlu berkata banyak; siswa yang bertanya itu sendiri yang menyimpulkan, "Oh, jadi persamaannya itu kayak alamatnya, Pak."

Alamat. Saya tidak akan menemukan analogi yang lebih pendek dari itu sendiri.

> 📎 **Berkas TikZ lengkap:** [persamaan-lingkaran-tikz.tex](tex/persamaan-lingkaran-tikz.tex) — siap kompilasi (butuh paket `tikz`).
