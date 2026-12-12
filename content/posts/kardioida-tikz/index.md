---
weight: 1
title: "Kardioida: Lengkungan Hati dari Gerbang Minus Cos"
date: 2026-12-12T02:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Menggambar kardioida r = 2(1 - cos θ) dengan TikZ: satu cusp, satu lingkaran bantu, dan persoalan orientasi kutub yang nyaris membuat saya menyerah."
featuredImage: "featured-image.webp"
tags: ["Kardioida", "Koordinat Kutub", "Kurva", "TikZ"]
categories: ["Matematika"]

math:
  enable: true
---

Di antara semua kurva yang pernah saya gambar dengan TikZ untuk blog ini, kardioida mungkin yang paling romantis sekaligus paling jahil. Romantis karena bentuknya menyerupai hati — dan murid-murid saya langsung tertarik begitu melihatnya. Jahil karena untuk mendapatkan bentuk hati itu, saya harus kalah dulu dua kali dalam pertarungan dengan tanda negatif di gerbang $-\cos\theta$. Tulisan ini adalah cerita bagaimana kurva $r = 2(1-\cos\theta)$ akhirnya bersedia digambar dengan jujur.

<!--more-->

## Berawal dari peta konsep kelas VII

Beberapa minggu lalu saya menulis tentang koordinat kutub: titik yang punya alamat berupa jarak dan arah, bukan jarak horizontal dan vertikal. Ketika arsip blog itu saya baca ulang, saya menyadari satu kekurangan. Semua kurva kutub yang saya bahas sampai sekarang — lingkaran, elips, hiperbola — sebenarnya kurva-kurva lama yang kita kenal di koordinat Kartesius. Padahal bidang kutub punya "penduduk asli" yang justru paling cantik justru di sana: kurva-lima-kelopak, spiral Archimedes, dan yang paling terkenal, kardioida.

Ide itu saya bawa ke kelas. Saya gambar dulu bentuknya di papan tanpa rumus, lalu saya tanya, "Menurut kalian, kurva seperti apa yang bisa menghasilkan bentuk ini?" Jawaban yang datang lucu-lucu: ada yang bilang gambar apel, ada yang bilang pantat bebek. Seorang siswi di baris belakang berkata tenang, "Kayak hati, Pak, tapi miring." Dia benar — dan dari komentar itu saja kelas sudah punya alasan untuk ikut bertahan sampai akhir jam pelajaran.

## Dari mana kardioida lahir

Kardioida — dari bahasa Yunani *kardia*, jantung — adalah kurva yang dilukis oleh sebuah titik di pinggir roda kecil yang menggelinding di sekeliling roda besar yang sama ukurannya dengan dia. Dua lingkaran kembar, satu menggelinding menyusuri tepi yang lain, dan satu titik di tepinya mencatat jejak. Jejak itulah kardioida.

Karena itulah dalam koordinat kutub rumusnya begitu sederhana. Untuk kardioida berjari-jari lingkaran pembentuk $a$:

$$r = a + a\cos\theta = a(1+\cos\theta)$$

Maknanya bisa dibaca langsung dari rumusnya. Saat $\theta = 0$ (arah timur), jarak dari kutub maksimum: $r = 2a$. Saat $\theta = 180^\circ$ (arah barat), jaraknya nol — kurva kembali ke kutub dan membentuk ujung runcing yang disebut *cusp*. Di antara keduanya, jaraknya berubah mulus mengikuti $1+\cos\theta$. Bentuk hati itu tidak dihias di luar; ia lahir langsung dari cara jaraknya berubah.

![Kardioida dengan lingkaran bantu: cusp di kutub, jarak maksimum 4a](konsep-kardioida.png)

Satu detail yang menurut saya bagus untuk dibaca perlahan: kardioida $r = a(1+\cos\theta)$ juga bisa dilihat sebagai kurva yang *mengejar* lingkaran bantu. Jarak titik kurva ke kutub selalu sama dengan jarak dari titik itu ke lingkaran bantu berjari-jari $a$ yang menyinggung kutub. Sifat ini — yang namanya *cissoid* dalam literatur — membuat kardioida bisa dikonstruksi cukup dengan jangka dan penggaris, tanpa menghitung apa pun.

## Pertarungan dengan tanda negatif

Sekarang bagian yang memalukan. Untuk artikel ini saya sengaja memilih orientasi yang cusp-nya berada di kutub dan perut kurva menghadap ke bawah, supaya bentuk hatinya terlihat "berdiri" di atas ujung runcingnya. Pilihan itu memaksa saya memakai rumus dengan tanda minus:

$$r = 2(1-\cos\theta)$$

Penulisan TikZ untuk kurva kutub yang biasa saya pakai seperti ini:

```latex
\draw[kuning, very thick, domain=0:360, samples=280, smooth]
  plot ({2*(1-cos(\x))*sin(\x)}, {2*(1-cos(\x))*cos(\x)});
```

Perhatikan bahwa saya menulis $x = r\sin\theta$ dan $y = r\cos\theta$, bukan $x = r\cos\theta$ dan $y = r\sin\theta$ yang lebih sering muncul di buku. Penjelasan singkatnya: di TikZ, sumbu $y$ menghadap ke atas layar, sedangkan sudut kutub tradisional diukur dari sumbu timur. Kalau saya ingin $\theta = 90^\circ$ berarti "arah utara" (ke atas), maka fungsi jaraknya perlu berpasangan dengan $\sin$ untuk $x$ dan $\cos$ untuk $y$ — setara dengan memutar seluruh bidang $90^\circ$ berlawanan arah jarum jam.

Dan di sinilah saya tersandung. Percobaan pertama, saya menulis $r = 2(1+\cos\theta)$ dengan pemetaan itu — hasilnya cusp justru muncul di bawah, dan bentuk hatinya terbalik, seperti apel yang digantung. Percobaan kedua, saya mengganti tanda plus menjadi minus tapi lupa menggeser pemetaannya, dan kurva yang keluar malah simetris di kiri-kanan dengan cusp di atas tapi perut menghadap ke atas. Dua jam malam untuk satu tanda negatif.

Pelajaran yang sama yang selalu saya sampaikan ke murid: saat gambar tidak cocok dengan ekspektasi, jangan langsung mengubah angka di sini dan di sana sampai "kelihatannya benar". Tanyakan dulu, *konvensi mana yang berbeda?* Di kasus saya, konvensi arah sudut kutublah yang perlu diperjelas di kepala sebelum satu pun koordinat ditulis ulang.

## Verifikasi dengan satu titik

Cara paling cepat untuk memastikan kardioida digambar dengan jujur adalah menguji satu titik. Ambil $\theta = 120^\circ$:

$$r = 2(1-\cos 120^\circ) = 2(1-(-0{,}5)) = 3$$

Jadi pada arah $120^\circ$ (seratus dua puluh derajat dari arah utara, mengarah ke tenggara kalau $\theta$ diukur searah jarum jam), titik pada kurva harus berjarak 3 dari kutub. Dalam gambar TikZ, saya tambahkan titik itu secara eksplisit:

```latex
\fill[teks] ({2*(1-cos(120))*sin(120)}, {2*(1-cos(120))*cos(120)}) circle (1.8pt);
\draw[gray!55, ->] (0,0) -- ({2*(1-cos(120))*sin(120)}, {2*(1-cos(120))*cos(120)})
  node[midway, sloped, above] {$\theta=120^\circ$};
```

![Kardioida r = 2(1 - cos θ) dengan lingkaran bantu berjari-jari 2 dan titik contoh pada θ = 120°](kardioida-diagram.png)

Gambar di atas hasil kompilasi TikZ lengkapnya. Ada tiga hal yang sengaja saya tampilkan sekaligus supaya murid bisa memeriksa sendiri: lingkaran bantu berjari-jari 2 (garis putus-putus), vektor ke titik $\theta = 120^\circ$ dengan panjang 3 (terlihat jelas keluar dari lingkaran bantu karena $r = 3 > 2$), dan label rumus di bawahnya. Kalau ada satu saja tanda di rumus yang salah, ketiga hal itu tidak akan cocok satu sama lain — gambar akan "membocorkan" kesalahannya sendiri.

## Kardioida di tempat yang tidak kita duga

Setelah kurva jadi, biasanya saya ajak murid mencari bentuk ini di dunia nyata. Jawaban favorit saya adalah *mikrofon* — bukan benda apa pun yang berbentuk hati, tapi pola kerjanya. Mikrofon unidireksional menangkap suara paling kuat dari satu arah dan paling lemah dari arah belakang. Kalau sensitivitasnya dilukis sebagai jarak dari titik pusat ke segala arah, hasilnya persis kardioida. Bahkan ada tipe *cardioid microphone* yang namanya diambil langsung dari kurva ini.

Contoh lain yang lebih dekat dengan keseharian kelas: gelombang suara sederhana yang dipantulkan dinding konsertina (seperti dinding panggung bergerigi) menghasilkan pola pantulan berbentuk kardioida. Dan kalau ada murid yang bawa HP ke kelas, kamera ganda di beberapa jenis HP memakai sistem lensa *cardioid array* untuk meredam suara angin. Saya tidak berharap mereka hafal rumusnya. Cukup kalau mereka ingat bahwa satu kurva yang lahir dari "lingkaran yang menggelinding di lingkaran" ternyata bekerja diam-diam di alat-alat yang mereka pegang setiap hari.

## Berakhir di satu tanda yang jujur

Kardioida tidak akan muncul di ujian akhir semester kelas saya. Tidak ada kisi-kisi yang memintanya. Tetapi setiap kali saya menggambar kurva satu jam pelajaran penuh, murid-murid saya belajar sesuatu yang lebih tahan lama daripada rumus: bahwa bentuk yang cantik biasanya lahir dari perjanjian yang sederhana, dan bahwa perjanjian itu boleh dibaca, diuji, dan dilawan kalau kita berani menghitung sendiri.

Dan untuk saya pribadi, artikel ini adalah pengingat bahwa dua jam malam kehilangan tidur karena tanda negatif bukan waktu yang hilang. Itu waktu yang saya bayar untuk bisa menulis kalimat ini dengan tenang: kardioida itu bukan bentuk hati yang dihias-hias, dia bentuk yang *dihitung*. Cukup satu gerbang $-\cos\theta$ yang diletakkan di tempat yang benar.

> 📎 **Berkas TikZ lengkap:** [kardioida-tikz.tex](tex/kardioida-tikz.tex) — siap kompilasi (butuh paket `tikz`).
