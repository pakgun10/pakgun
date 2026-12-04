---
weight: 1
title: "Satu Jam yang Hilang: Cerita Bug Zona Waktu di GezyCBT"
date: 2026-12-03T17:30:00+07:00
draft: false
authors: ["Gunanto"]
description: "Ulangan CBT yang berakhir seharusnya justru masih berjalan — dan sebaliknya. Cerita bagaimana satu perbedaan zona waktu antara server dan kelas nyaris membuat satu kelas kehilangan lima menit terakhirnya, dan apa yang saya pelajari dari memperbaikinya."
featuredImage: "featured-image.png"
tags: ["GezyCBT", "Bug", "Zona Waktu", "Teknologi Pendidikan"]
categories: ["Teknologi Pendidikan"]

math:
  enable: true
---

Paginya cerah, siswa kelas VIII-F sudah duduk rapi, laptop-laptop bekas kembali dinyalakan satu per satu. Saya buka GezyCBT, pasang durasi 45 menit, tekan mulai. Semua berjalan normal sampai menit ke-40, ketika Raka angkat tangan sambil setengah panik: "Pak, waktu saya tinggal satu menit padahal baru di soal tiga!" Saya lihat layar. Benar. Di papan dinding jam kelas baru berjalan 40 menit, tapi timer di aplikasinya sudah 44. Bedanya sekitar satu jam — atau, tepatnya, satu jam yang dihitung dua kali dengan dua cara yang berbeda.

<!--more-->

## Dari Mana Satu Jam Itu Datang

Kebanyakan orang mungkin akan langsung menyalahkan aplikasinya. Tapi justru di situ letak menariknya: aplikasi tidak salah menghitung, aplikasi salah **menyepakati**. GezyCBT menyimpan waktu mulai ulangan sebagai satu angka besar — jumlah detik sejak 1 Januari 1970, yang di dunia pemrograman disebut *timestamp*. Angka itu sendiri netral; ia tidak punya zona waktu. Yang punya zona waktu adalah **cara orang membacanya**.

Masalahnya: server tempat GezyCBT saya jalankan membaca timestamp itu dengan jam UTC, sedangkan saya — dan kelas VIII-F — hidup di WIB, tujuh jam di depannya. Ketika saya membuat sesi ulangan pukul 07.00 WIB, server mencatatnya sebagai pukul 00.00 UTC. Lalu di suatu titik dalam kode, waktu berakhir dihitung dengan mencampur keduanya: waktu mulai dibaca sebagai WIB, durasi dihitung terhadap jam UTC. Hasilnya, ulangan seolah dimulai tujuh jam lebih telat — atau berakhir tujuh jam lebih cepat, tergantung dari sisi mana kekeliruannya mengintip.

![Waktu yang sama, dibaca dua jam berbeda](dua-jam-satu-waktu.png)

Gambar di atas memperlihatkan inti masalahnya: satu momen yang sama di kelas — misalnya pukul 07.00 WIB — punya dua "nama" tergantung jam mana yang membacanya. Selama kode tidak menyepakati satu jam acuan, dua nama itu bisa saling dicampur.

Kasus Raka itu kebetulan menguntungkan lewat arah yang salah: di soal yang di-*reroll* oleh keanehan lain, timer yang selisih tujuh jam itu muncul dalam bentuk yang lebih jinak. Tapi arah sebaliknya jauh lebih berbahaya. Bayangkan ulangan yang **masih berjalan** padahal waktunya seharusnya habis, atau sebaliknya, sesi yang berhenti ditengah-tengah karena server menganggap waktu sudah lewat. Kepercayaan siswa pada aplikasi ulangan sangat rapuh; satu kejadian timer yang tidak masuk akal cukup untuk membuat mereka menghitung sendiri di kertas — dan itu menandai kegagalan yang lebih dalam daripada bug itu sendiri.

## Memisahkan Dua Jam yang Dicampur

Perbaikannya ternyata bukan soal menemukan angka yang salah, tapi soal **menegakkan satu aturan**: di dalam kode, semua waktu disimpan dalam UTC, tanpa kecuali. Baru di lapisan tampilan — di layar siswa, di panel guru — angka itu dikonversi ke WIB. Aturannya sederhana, tapi berdampak luas: tidak ada lagi kode yang mencampur "jam dinding kelas" dengan "jam server".

Saya perlu jujur: menegakkan aturan itu tidak dilakukan dalam satu malam. Ada beberapa baris kode yang saya anggap sudah aman, ternyata memakai jam lokal komputer saya — komputer yang kebetulan juga diatur WIB — sehingga di laptop saya semuanya tampak benar. Bug ini jenis yang licik: ia tidak muncul ketika semua alat yang dipakai pengembang hidup di zona waktu yang sama dengan penggunanya. Ia muncul ketika ada satu saja komponen yang hidup di tempat lain. Dan server saya, tentu saja, hidup di tempat lain.

Ada satu hal lain yang saya pelajari dan tidak terduga: waktu itu ternyata punya banyak "wajah" yang kelihatan sama tapi tidak sama. Ada timestamp mentah. Ada string `2026-12-03T07:00:00`. Ada string dengan akhiran `Z` yang berarti UTC. Ada string dengan akhiran `+07:00`. Empat bentuk itu semua bisa **menunjuk waktu yang sama** atau **empat waktu yang berbeda**, tergantung siapa yang membacanya. Sebelum insiden kelas VIII-F, saya menganggap perbedaan itu urusan teknis yang bisa diabaikan. Setelahnya, saya mulai melihatnya seperti saya melihat satuan dalam soal matematika: satu angka tanpa satuan itu belum lengkap; satu waktu tanpa zona waktu itu belum jelas.

## Paralel dengan Soal Matematika

Kebetulan yang tidak saya rencanakan: bug ini ternyata sangat mirip dengan miskonsepsi yang sering saya temui di kelas. Siswa sering menghitung 30 menit ditambah 30 menit dan menjawab 1 jam, tapi lupa bahwa "1 jam" yang mereka maksud bukan selalu "60 menit berturut-turut di hari yang sama" — ada soal yang melintasi tengah hari, ada yang melintasi tengah malam. Perpindahan hari itu, dalam versi digitalnya, adalah perpindahan zona waktu.

Atau contoh yang lebih dekat: konversi satuan. Siswa tahu 1 meter = 100 cm, tapi ketika soal mencampur meter dan sentimeter dalam satu persamaan tanpa memberi tahu, banyak yang langsung menghitung tanpa menyamakan satuan dulu. Bug saya persis begitu: dua angka waktu yang dijumlahkan tanpa menyamakan "satuan" (zona waktu) dulu. Ketika saya menjelaskan ini ke siswa kelas VIII-F — ya, saya ceritakan insiden itu ke mereka, buang rasa malu sedikit demi sedikit — beberapa anak yang biasanya pasif di pelajaran perbandingan malah ikut bicara: "Berarti kayak cm sama meter, Pak, harus disamakan dulu." Kalimat itu lebih berharga daripada berjam-jam ceramah tentang pentingnya satuan.

## Yang Saya Lakukan Setelahnya

Dari insiden itu saya menambahkan satu kebiasaan kecil ke rutinitas saya sebelum setiap ulangan CBT: cek sepuluh detik. Sebelum sesi dimulai, saya buka satu akun siswa uji, lihat timer, dan bandingkan dengan jam dinding. Sepuluh detik ini sudah dua kali menyelamatkan kelas dari kekacauan serupa — sekali karena saya lupa bahwa saya pernah memindahkan sesi ke server berbeda yang setelan waktunya belum saya sesuaikan.

Saya juga menambahkan satu perubahan kecil di aplikasi yang kelihatannya sepele tapi penting: di panel guru, sekarang ada baris kecil yang mencantumkan zona waktu server secara eksplisit, misalnya "server: UTC+00:00 · kelas: WIB (+07:00)". Kalau dua angka itu berbeda, aplikasi menampilkannya dengan warna yang berbeda. Saya tidak ingin pengguna lain — kalau nanti ada guru lain yang memakai GezyCBT — mengalami hal yang sama sambil tidak tahu harus melihat ke mana.

## Penutup: Jam yang Jujur

Kalau saya boleh menutup dengan satu kesimpulan, mungkin ini: **bug terburuk bukan yang membuat aplikasi mati, tapi yang membuat aplikasi berbohong dengan tenang**. Timer yang jalan tapi salah itu tidak memunculkan pesan error. Ia hanya diam-diam mengubah lima menit terakhir seorang siswa menjadi kepanikan yang tidak seharusnya terjadi.

Sejak hari itu, setiap kali saya menulis kode yang menyentuh waktu, saya berhenti sebentar dan bertanya: angka ini dibaca oleh siapa, di zona waktu mana? Pertanyaan yang sama, ternyata, bisa saya ajak ke kelas: angka ini berbicara tentang satuan apa, dan dengan siapa ia harus disepakati? Matematika dan pemrograman, di titik ini, tidak terasa seperti dua dunia. Keduanya sama-sama soal perjanjian tentang makna — dan sama-sama hancur ketika perjanjian itu tidak ditulis jelas.

