---
title: "Grafik Jarak-Waktu: Kapan Dua Pejalan Kaki Berpapasan?"
date: 2026-11-29T21:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Menggambar grafik jarak-waktu dua perjalanan yang berpapasan dengan TikZ — dan kenapa diagram ini jadi pintu masuk terbaik untuk membaca kemiringan garis."
featuredImage: "featured-image.webp"
tags: ["TikZ", "grafik", "jarak-waktu", "kecepatan", "statistika"]
categories: ["Matematika"]
math:
  enable: true
---

Minggu lalu saya mengajak kelas VIII bermain peran sederhana. Andi berjalan dari rumah ke arah sekolah, Beni juga. Andi rumahnya 300 meter dari sekolah, jalan kaki pelan. Beni rumahnya 100 meter, tapi dia naik sepeda. Pertanyaan saya cuma satu: *mereka berpapasan di mana dan kapan?*

Tidak ada yang menghitung apa-apa di awal. Anak-anak malah berebut menebak — "Andi pasti ketemu Beni dekat rumah Beni, Pak, dia ketinggalan!" Sebagian bilang di tengah jalan. Betul semua, tebakan. Tapi tebakan bukan matematika. Lalu saya papan tulis, dan kita berhenti menebak.

<!--more-->

## Grafik yang Membisikkan Jawaban

Sebelum bicara rumus kecepatan $v = \dfrac{s}{t}$, saya lebih dulu menggambar dua garis di papan. Sumbu mendatar: waktu, dalam menit. Sumbu tegak: jarak dari rumah, dalam ratusan meter. Lalu Andi jadi garis kuning yang mulai dari angka 3 — karena rumahnya memang 300 meter dari titik awal, dan di gambar ini 3 berarti 3 ratusan meter. Beni jadi garis biru yang mulai dari 1.

Keduanya bergerak *mendekati* sekolah. Di grafik seperti ini biasanya garis jarak justru menurun — makin lama makin dekat sekolah. Tapi di kelas saya, kami sepakat saja membaca jarak *yang sudah ditempuh dari rumah*, supaya garisnya naik dan kemiringannya bisa dibaca sebagai kecepatan. Yang penting bukan arahnya, tapi konsistensi: satu sumbu, satu perjanjian, disepakati seluruh kelas sebelum garis pertama digambar.

![Grafik jarak-waktu perjalanan Andi dan Beni. Garis kuning (Andi) berangkat dari 3, garis biru (Beni) dari 1, dan keduanya berpapasan pada menit ke-4 di jarak 4,8 ratusan meter.](grafik-jarak-waktu.png)

Titik di mana dua garis itu bertemu itulah jawaban dari pertanyaan kita. Bukan di rumah Beni, bukan di tengah — tapi di menit ke-4, pada jarak 4,8 ratusan meter (480 meter). Anak-anak yang tadinya berebut menebak jadi diam sebentar. Ada yang bilang, "Oh, gitu ya caranya."

Nah, diam sebentar itu yang saya cari.

## Dari Gambar ke Hitungan, Bukan Sebaliknya

Saya sengaja menahan diri untuk tidak langsung menulis persamaan. Grafik jarak-waktu itu unik: dia menyimpan seluruh cerita perjalanan dalam satu gambar, dan setiap bagian gambar punya arti.

Kemiringan garis Andi, misalnya. Dia menempuh 2,25 ratusan meter (225 meter) dalam 5 menit, jadi kemiringannya

$$m_{\text{Andi}} = \frac{5{,}25 - 3}{5} = 0{,}45 \text{ (ratusan m/menit)}.$$

Itu kecepatannya. Bukan angka yang dihafal, tapi arti dari kemiringan garis di grafik. Saya tanya ke kelas: "Kalau garisnya makin curam, artinya apa?" Mereka jawab pelan-pelan: "Makin cepat." Persis. Satu kalimat itu yang biasanya hilang kalau kita langsung loncat ke rumus.

Titik berpapasan sendiri bisa dicari dengan persamaan garis. Andi bergerak dari titik $(0, 3)$ dengan laju 0,45 (ratusan meter per menit), jadi posisinya pada menit ke-$t$ adalah

$$j_{\text{Andi}}(t) = 3 + 0{,}45\,t.$$

Beni mulai dari $(0, 1)$ dengan laju 0,95:

$$j_{\text{Beni}}(t) = 1 + 0{,}95\,t.$$

Mereka berpapasan ketika posisi mereka sama:

$$3 + 0{,}45\,t = 1 + 0{,}95\,t \;\Rightarrow\; 2 = 0{,}5\,t \;\Rightarrow\; t = 4 \text{ menit}.$$

Masukkan kembali: $j = 3 + 0{,}45 \times 4 = 4{,}8$. Pas. Dan di sinilah kekuatan gambar yang digambar dengan koordinat yang benar: angka di titik potong grafik persis sama dengan angka hasil hitungan, tanpa selisih sebesar apa pun. Kalau saya sketsa asal di papan dan titik potongnya bergeser dua milimeter, murid yang menghitung dari gambar akan mendapat jawaban lain — dan kepercayaan pada gambar itu runtuh. Itu pelajaran yang saya pelajari dengan cara yang kurang menyenangkan dulu: grafik yang digambar asal-asalan bisa berbohong, dan murid kita cukup tajam untuk menyadarinya.

## Kenapa TikZ, Bukan Sketsa Bebas

Kalau Anda pernah menggambar grafik seperti ini dengan tangan di papan tulis atau di kertas, Anda tahu masalahnya: garis Andi dan Beni jarang berpapasan persis di tempat yang seharusnya. Satu milimeter miring, dan titik potongnya bergeser — lalu murid menghitung dari gambar yang bohong.

Dengan TikZ, saya tinggal menulis koordinat yang benar:

```latex
% Andi: mulai (0,3), laju 0,45 ratusan m/menit -> titik (5, 5.25)
\draw[aksen, very thick] (0,3) -- (5,5.25) node[right] {Andi};

% Beni: mulai (0,1), laju 0,95 ratusan m/menit -> titik (5, 5.75)
\draw[biru, very thick] (0,1) -- (5,5.75) node[right] {Beni};

% titik berpapasan di (4, 4.8)
\fill[white] (4,4.8) circle (2.5pt);
\draw[white, dashed] (4,0) node[below] {4} -- (4,4.8);
```

Angka di koordinat adalah angka yang sama dengan yang dihitung murid. Tidak ada jarak antara "yang di papan" dan "yang di kertas soal". Dan supaya Anda bisa memeriksa, memodifikasi, atau memakainya langsung, berkas lengkapnya saya sertakan di bawah.

Satu hal lagi yang saya suka dari grafik seperti ini: dia memaksa kita jujur pada data. Kalau Andi berhenti sebanyak — istirahat warung, misalnya — garisnya harus mendatar. Kalau dia balik arah, garisnya turun. Grafik jarak-waktu tidak bisa mengarang. Itu pelajaran karakter yang jarang saya dapatkan dari materi lain.

## Di Kelas, Grafik Ini Jadi Jembatan

Setelah sesi peran dan gambar itu, saya memberi latihan sederhana: tiga pasang perjalanan, tinggal menentukan di mana dan kapan berpapasan. Yang menarik, murid yang biasanya tertinggal justru paling cepat menangkap konsepnya — karena mereka melihat dulu, baru menghitung. Yang tidak terbiasa dengan aljabar bisa membaca jawaban langsung dari titik potong di gambar; yang sudah lancar memverifikasi dengan persamaan. Keduanya sampai ke tempat yang sama, lewat pintu yang berbeda.

Dan ada bonus yang tidak saya rencanakan. Grafik jarak-waktu ini, diam-diam, adalah fondasi dari sistem persamaan linear dua variabel yang mereka temui di kelas IX — dan juga dari membaca grafik gerak di pelajaran IPA. Ketika nanti materi itu datang, mereka bukan mencintanya dari nol; mereka cuma mengenali wajah lama.

Saya sering berpikir, banyak murid yang tidak suka matematika bukan karena matematikanya sulit, tapi karena mereka terlalu cepat dipaksa menghitung sebelum sempat *melihat*. Grafik jarak-waktu adalah salah satu cara memberi mereka waktu untuk melihat dulu. Dua garis yang berpapasan di satu titik — sederhana, jujur, dan bisa digambar dengan benar oleh siapa saja yang mau menuliskan koordinatnya dengan teliti.

Kalau Bapak/Ibu mau mencoba di kelas, mulailah dari peran dulu — dua murid berjalan, satu dihitung waktunya — baru gambar. Jangan mulai dari rumus. Rumus akan datang sendiri, tepat pada saat mereka bertanya, "Pak, gimana caranya hitungnya tanpa gambar?" Itu pertanyaan terbaik yang bisa diminta seorang guru matematika.

> 📎 **Berkas TikZ lengkap:** [grafik-jarak-waktu.tex](tex/grafik-jarak-waktu.tex) — siap kompilasi (butuh paket `tikz`).
