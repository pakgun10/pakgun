---
title: "Koordinat Kutub dengan TikZ: Ketika Titik Punya Jarak dan Arah"
date: 2026-12-10T14:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Mengenalkan koordinat kutub lewat kurva bunga r = 2,2 cos 5θ, digambar jujur dengan TikZ — dan kejutan r negatif yang justru melukis kelopak."
featuredImage: "featured-image.png"
tags: ["tikz", "koordinat-kutub", "geometri", "trigonometri"]
categories: ["Matematika", "TikZ-Koordinat-Kutub"]
math:
  enable: true
---

Sepuluh menit terakhir pelajaran matematika kelas VIII pekan lalu, saya iseng menggambar di papan: satu titik di tengah, lalu saya tarik garis sepanjang 4 cm ke kanan. "Titik ini alamatnya di mana?" Pertanyaan bodoh, mungkin. Tapi jawaban anak-anak menarik. Sebagian besar bilang, "Empat sentimeter ke kanan, Pak." Bukan "empat cm ke sumbu-x-nya satu, sumbu-y-nya nol" seperti yang tertulis di buku.

Saat itu saya sadar: anak-anak secara naluriah berpikir dalam *jarak dan arah*. Padahal semua yang mereka pelajari sejauh ini — bidang koordinat Cartesius — bicara soal *geser ke samping, geser ke atas*. Dua bahasa yang berbeda untuk alamat yang sama. Dan selama ini kita hanya mengajarkan satu di antaranya.

<!--more-->

## Dua Bahasa untuk Satu Alamat

Koordinat Cartesius menyebut alamat sebuah titik dengan dua pergeseran: sejauh $x$ ke mendatar, sejauh $y$ ke tegak. Sistem yang luar biasa — sampai kita bertemu dengan situasi yang tidak bergeser, melainkan *memutar*. Jam. Kipas angin. Roda berputar. Untuk gerakan seperti itu, "geser 3 ke kanan, geser 4 ke atas" terasa seperti menjelaskan arah rumah dengan menyebut panjang lorong dan lebar koridor, padahal yang orang tanya cuma: "jalan lurus saja berapa meter, lalu belok ke mana?"

Di situlah koordinat kutub masuk. Sebuah titik diberi alamat $(r, \theta)$: jarak $r$ dari titik pusat, lalu diputar sebesar $\theta$ dari sumbu mendatar. Titik yang tadi saya gambar di papan, alamat kutubnya sederhana: $(4\,\text{cm};\ 0^\circ)$.

Anak-anak biasanya langsung "klik" di bagian ini. Jarak dan arah adalah bahasa yang mereka pakai setiap hari di lapangan, di jalan, di rumah.

## Masalahnya di Sumbu

Tantangan mengajarkan koordinat kutub bukan konsepnya, melainkan gambarnya. Kalau saya cuma menempel gambar jadi di proyektor, siswa melihat bunga, titik, dan garis — tapi tidak melihat *perjanjiannya*: di mana sudut dihitung nol, ke arah mana positif, satuan jarak berapa. Gambar yang baik harus memperlihatkan perjanjian itu, bukan menyembunyikannya.

Seperti biasa di blog ini, saya percaya gambar untuk bahan ajar harus digambar dengan perintah yang jujur — dan bagi saya itu berarti TikZ. Ini kode intinya:

```latex
\draw[aksen, very thick, samples=500, smooth, domain=0:360, variable=\t]
  plot ({2.2*cos(\t)*cos(5*\t)}, {2.2*cos(\t)*sin(5*\t)});
```

Perhatikan satu hal yang mungkin membuat Bapak/Ibu menyipitkan mata: saya tidak memakai paket khusus polar. TikZ memang punya sintaks koordinat polar bawaan — `(45:2)` berarti sudut $45^\circ$, jarak 2 — dan itu nyaman untuk meletakkan *titik*. Tapi untuk melukis *kurva* yang $r$-nya berubah-ubah terhadap $\theta$, saya lebih suka jujur pada matematisnya: parametrisasi Cartesius $x = r\cos\theta$, $y = r\sin\theta$, dengan $r$ sebagai fungsi dari $\theta$. Panjang, tapi tidak ada sihir yang disembunyikan — dan setiap suku bisa saya jelaskan ke siswa yang bertanya.

Hasilnya begini:

![Kurva bunga $r = 2{,}2\cos 5\theta$ dengan sumbu polar, garis bantu sudut, dan titik puncak kelopak](kurva-bunga.png)

Perjanjiannya terbaca semua: garis putus-putus menandai arah $45^\circ$, $90^\circ$, dan seterusnya; lingkaran tipis adalah "pagar" jarak maksimum $2{,}2$; titik kuning menandai puncak setiap kelopak. Siswa bisa menelusuri dengan jari: dari pusat, tarik sejauh $2{,}2$, diputar $0^\circ$ — di sanalah ujung kelopak pertama.

## Kurva yang "Menolong" Diri Sendiri

Kurva yang saya pilih, $r = 2{,}2\cos 5\theta$, punya hadiah kecil yang selalu membuat kelas merinding sedikit. Kalau kita iseng menghitung nilainya:

![Tabel nilai $r$ untuk beberapa $\theta$, beserta titik-titik nol kurva](g3-tabel.png)

Perhatikan baris $\theta = 36^\circ$: nilainya $-2{,}20$ — **negatif**. Lalu apa artinya "mundur sejauh 2,2"? Di Cartesius, tidak ada koordinat negatif yang bermakna gerakan; di kutub, $r$ negatif punya makna yang jelas dan fisik: berbalik arah. Titik $(-2{,}2;\ 36^\circ)$ sama persis dengan titik $(2{,}2;\ 216^\circ)$ — jalan mundur 2,2 langkah ke arah $36^\circ$ sama dengan jalan maju 2,2 langkah ke arah $216^\circ$.

Dan inilah kejutannya. Saya dulu menyangka, untuk melukis bunga lima kelopak penuh, saya harus menyapu $\theta$ dari $0^\circ$ sampai $360^\circ$. Ternyata cukup sampai $180^\circ$:

![Perbandingan sapuan $\theta$ dari $0^\circ$–$180^\circ$ dan $0^\circ$–$360^\circ$ — hasilnya lima kelopak yang sama](g2-drawing.png)

Saat $\theta$ melewati daerah di mana $\cos 5\theta$ negatif, pena "mundur" — dan mundurnya itu persis melukis kelopak-kelopak yang tersisa. Kurva menolong dirinya sendiri. Pertama kali saya menemukan ini, saya langsung bawa ke kelas: "Coba tebak, kalau sudutnya cuma dihitung sampai 180 derajat, kelopaknya berapa yang jadi?" Jawaban kelas: "Dua setengah, Pak." Wajah mereka saat gambar jadi utuh — itu yang tidak bisa saya ganti dengan slide jadi.

## Dari Bunga ke Pertanyaan yang Lebih Dalam

Setelah kurva jadi, diskusi biasanya mengalir sendiri. Kenapa lima kelopak, bukan enam? (Karena koefisien di depan $\theta$ adalah 5 dan ganjil — kalau genap, misalnya $\cos 4\theta$, kelopaknya delapan, dan menariknya sapuan $180^\circ$ *tidak cukup* lagi.) Kalau angkanya diganti $\sin 5\theta$, bunganya miring ke mana? Kalau koefisiennya 6 — genap — apa yang berbeda?

Pertanyaan-pertanyaan ini mustahil muncul kalau siswa hanya menerima gambar jadi. Mereka muncul karena siswa melihat *proses*: angka di rumus, garis di gambar, dan hubungan keduanya yang bisa dicek satu per satu di tabel nilai.

Saya tidak menuntut siswa kelas VIII menguasai koordinat kutub — itu materi lanjutan. Tapi perkenalan semacam ini meninggalkan jejak: bahwa sistem koordinat itu *perjanjian manusia*, bukan hukum alam yang turun dari langit. Cartesius dipilih karena cocok untuk gerakan bergeser; kutub dipilih karena cocok untuk gerakan memutar. Suatu saat di SMA, saat mereka bertemu bilangan kompleks atau grafik polar sungguhan, perjanjian itu sudah pernah mereka pegang.

## Penutup: Gambar yang Bisa Diaudit

Ada rasa aman tersendiri saat bahan ajar digambar dengan perintah yang bisa dibaca ulang. Kalau besok saya ingin bunganya enam kelopak, saya tinggal mengganti satu angka. Kalau ada siswa curiga gambar saya "ditipu", kita bisa buka kodenya bersama dan menghitung ulang. Gambar tidak lagi menjadi pernyataan yang harus dipercaya — ia menjadi klaim yang bisa dibuktikan.

Dan itu, menurut saya, pelajaran matematika yang paling sederhana sekaligus paling penting dari semua: *jangan percaya, hitung.*

> 📎 **Berkas TikZ lengkap:** [koordinat-kutub-tikz.tex](tex/koordinat-kutub-tikz.tex) — siap kompilasi (butuh paket `tikz`).
