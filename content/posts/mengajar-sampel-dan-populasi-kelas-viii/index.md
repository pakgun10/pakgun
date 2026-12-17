---
weight: 1
title: "Bertanya kepada Enam Puluh Anak untuk Membaca 480 Siswa: Mengajar Sampel dan Populasi di Kelas VIII"
date: 2026-12-18T05:40:00+07:00
draft: false
authors: ["Gunanto"]
description: "Kita hampir tidak pernah bisa bertanya kepada semua orang. Sampel yang dipilih dengan adil memungkinkan kita memperkirakan isi populasi — asal kita jujur tentang siapa yang tidak sempat ditanya."
featuredImage: "featured-image.webp"
tags: ["Statistika", "Sampel", "Populasi", "Analisis Data", "Kelas VIII"]
categories: ["Matematika"]

math:
  enable: true
---

"Pak, kalau mau tahu pendapat semua siswa, ya tanya saja semuanya. Kenapa harus pakai sampel?" Pertanyaan itu muncul setiap kali saya membuka materi statistika, dan menurut saya itu pertanyaan yang sehat. Bertanya kepada semua orang memang terdengar paling adil dan paling pasti. Masalahnya, "semua orang" itu sering kali jauh lebih banyak daripada waktu yang kita punya.

Bayangkan sekolah ingin tahu apakah siswa setuju jam istirahat digeser sepuluh menit lebih siang. Ada 480 siswa di sekolah itu. Menanyai satu per satu, mencatat jawabannya, lalu menghitungnya — bisa saja dilakukan, tetapi akan memakan waktu berhari-hari, dan hasilnya mungkin sudah tidak dibutuhkan lagi ketika selesai dihitung. Di sinilah statistika menawarkan jalan tengah yang cerdik: tanya sebagian, lalu perkirakan keseluruhan. Sebagian yang ditanya itu namanya **sampel**, dan keseluruhan yang ingin kita ketahui namanya **populasi**.

<!--more-->

## Populasi adalah pertanyaan, sampel adalah cara menjawabnya

Dua istilah ini sering tertukar karena terdengar mirip-mirip ilmiah. Saya biasanya memulainya bukan dari definisi, melainkan dari pertanyaan penelitiannya. Kalau pertanyaannya "apakah siswa sekolah ini setuju jam istirahat digeser?", maka populasinya adalah seluruh 480 siswa sekolah itu — semua orang yang pendapatnya ingin kita ketahui. Sampelnya adalah 60 siswa yang benar-benar kita tanyai.

Perhatikan bahwa populasi tidak selalu berarti penduduk satu negara. Populasi adalah *seluruh kelompok yang sedang kita bicarakan*. Kalau pertanyaannya tentang siswa kelas VIII saja, populasinya menyusut menjadi siswa kelas VIII. Kalau pertanyaannya tentang lampu yang diproduksi sebuah pabrik dalam sebulan, populasinya adalah lampu-lampu itu, bukan orang. Populasi ditentukan oleh pertanyaan, bukan oleh kamus.

Sampel, sebaliknya, adalah bagian kecil yang benar-benar kita amati. Kata kuncinya: *bagian*. Setiap anggota sampel adalah anggota populasi, tetapi tidak sebaliknya. Enam puluh anak yang kita tanyai adalah bagian dari 480 siswa; 420 sisanya tetap bagian dari populasi, hanya saja tidak sempat ditanya.

![Diagram titik populasi 480 siswa dengan sampel 60 siswa, dan proporsi setuju pada sampel serta estimasi populasinya](diagram-sampel-populasi.png)

## Dari 42 dari 60 menjadi perkiraan 336 dari 480

Misalkan dari 60 siswa yang ditanya, 42 anak setuju jam istirahat digeser. Berapa kira-kira siswa yang setuju di seluruh sekolah?

Langkah pertama adalah membaca hasil sampel sebagai proporsi, bukan sebagai jumlah mentah:

$$\frac{42}{60} = 0{,}70 = 70\%$$

Artinya, tujuh dari setiap sepuluh siswa yang ditanya menyatakan setuju. Langkah kedua adalah meminjam proporsi itu untuk populasi. Jika pola yang sama berlaku untuk 480 siswa, perkiraannya:

$$70\% \times 480 = 336$$

Jadi kita memperkirakan sekitar 336 siswa setuju. Kata yang tidak boleh hilang dari kalimat itu adalah *memperkirakan* dan *sekitar*. Kita tidak menghitung 336 anak satu per satu; kita meminjam pola dari 60 anak dan menerapkannya ke 480 anak. Hasilnya adalah dugaan yang beralasan, bukan kepastian. Kalau besok kita menanyai 60 anak lain, hasilnya bisa 40, bisa 45 — dan perkiraannya ikut bergeser sedikit. Itu bukan kegagalan; itu sifat alami dari bekerja dengan sampel.

Di diagram di atas, titik-titik oranye dan biru tua adalah 60 anak yang ditanya, tersebar di antara 420 titik abu-abu yang tidak ditanya. Batang di sebelah kanan menunjukkan hal yang sama dalam dua skala: 42 dari 60 dan 336 dari 480 adalah proporsi yang sama, 70%, hanya skalanya yang berbeda delapan kali lipat.

## Sampel yang besar tetapi miring tetap menyesatkan

Bagian terpenting dari materi ini justru bukan hitungannya, melainkan cara memilih siapa yang ditanya. Saya suka memberi contoh yang sengaja salah. Misalkan survei jam istirahat tadi hanya dilakukan kepada 30 anggota ekstrakurikuler futsal, dan 27 di antaranya setuju istirahat digeser — masuk akal, mereka ingin waktu bermain lebih panjang. Proporsinya 90%, dan kalau dipinjam ke populasi, perkiraannya menjadi 432 siswa setuju. Angka itu tampak meyakinkan, tetapi menyesatkan: kita hanya bertanya kepada kelompok yang sejak awal cenderung setuju.

Sampel seperti itu disebut sampel yang **bias** — miring ke satu arah. Perhatikan bahwa masalahnya bukan pada jumlahnya. Tiga puluh anak bukan jumlah yang kecil-kecil amat; masalahnya adalah *siapa* mereka. Menambah jumlah responden dari kelompok yang sama tidak memperbaiki kemiringannya, sama seperti menimbang dengan timbangan yang miring berkali-kali tidak membuat hasilnya benar.

Sampel yang baik memberi kesempatan yang adil kepada setiap anggota populasi untuk terpilih. Dalam praktik kelas, cara paling sederhana adalah undian: tulis nama atau nomor absen semua siswa, aduk, ambil tanpa melihat. Cara lain adalah mengambil perwakilan dari tiap kelas secara proporsional — misalnya lima anak dari setiap kelas, dipilih acak — supaya tidak ada kelas yang suaranya hilang sama sekali. Yang penting bukan tekniknya yang rumit, melainkan prinsipnya: yang terpilih tidak boleh hanya yang paling mudah ditemui, paling dekat dengan kantin, atau paling sependapat dengan kita.

## Membaca berita dengan kacamata sampel

Materi ini adalah salah satu yang paling cepat terasa gunanya di luar kelas, karena hampir semua angka di berita berasal dari sampel. "Survei menunjukkan 70% remaja lebih suka belajar dengan video" — pertanyaan lanjutannya selalu sama: 70% dari siapa? Berapa orang yang ditanya? Bagaimana mereka dipilih? Remaja di satu kota, atau di seluruh negeri? Yang ditanya pengunjung sebuah situs belajar, atau remaja pada umumnya?

Murid yang terbiasa menanyakan hal-hal itu sedang berlatih sesuatu yang lebih besar daripada statistika: mereka belajar bahwa sebuah angka tidak berdiri sendiri. Angka selalu datang bersama cerita tentang siapa yang dihitung dan siapa yang tertinggal. Di Fase D, analisis data memang diarahkan ke sana — bukan sekadar menghitung rata-rata atau menggambar diagram, tetapi membaca data secara kritis dan mengambil kesimpulan yang jujur dari data yang tidak lengkap.

Ada satu kebiasaan kecil yang saya minta dari murid setiap kali mereka menyimpulkan hasil survei: sebutkan sampelnya di dalam kesimpulan. Bukan "70% siswa setuju", melainkan "dari 60 siswa yang kami tanyai secara acak, 42 anak atau 70% setuju, sehingga kami memperkirakan sekitar 336 dari 480 siswa sekolah ini setuju". Kalimatnya lebih panjang, tetapi jauh lebih jujur. Pembaca tahu persis seberapa kuat dugaan itu berdiri.

## Latihan singkat untuk dicoba

1. Sebuah sekolah memiliki 450 siswa. Dari sampel acak 50 siswa, 18 anak berangkat naik sepeda. Berapa persen itu, dan berapa perkiraan siswa yang naik sepeda di seluruh sekolah?

   *Pembahasan:* $\frac{18}{50} = 36\%$, sehingga perkiraannya $36\% \times 450 = 162$ siswa.

2. Sebuah survei tentang menu kantin hanya menanyai siswa yang sedang antre di kantin pada jam istirahat pertama. Mengapa hasilnya bisa bias, dan siapa yang suaranya tidak terwakili?

   *Pembahasan:* yang terpilih hanya siswa yang memang membeli makanan di kantin dan datang pada jam pertama. Siswa yang membawa bekal, jajan di luar, atau istirahat pada jam kedua tidak punya kesempatan terpilih, padahal pendapat mereka tentang menu kantin bisa sangat berbeda.

3. Dari sampel acak 80 siswa, 56 anak setuju perpustakaan dibuka sampai sore. Populasi sekolah 720 siswa. Perkirakan banyak siswa yang setuju, lalu jelaskan mengapa jawabanmu adalah perkiraan, bukan jumlah pasti.

   *Pembahasan:* $\frac{56}{80} = 70\%$, perkiraannya $70\% \times 720 = 504$ siswa. Disebut perkiraan karena 640 siswa lain tidak ditanya; kita hanya meminjam proporsi dari sampel, dan sampel lain bisa memberi proporsi yang sedikit berbeda.

Menutup pelajaran ini, saya biasanya kembali ke pertanyaan di awal: kenapa tidak tanya semuanya saja? Karena hidup jarang memberi kita kesempatan itu. Yang bisa kita lakukan adalah bertanya kepada sebagian dengan cara yang adil, lalu menyimpulkan dengan jujur — menyebut siapa yang ditanya, berapa banyak, dan seberapa jauh kesimpulan itu boleh melangkah. Enam puluh anak yang dipilih dengan benar bisa bercerita banyak tentang 480 anak. Enam puluh anak yang dipilih dengan miring hanya bercerita tentang dirinya sendiri.
