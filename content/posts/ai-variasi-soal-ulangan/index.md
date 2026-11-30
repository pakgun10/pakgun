---
title: "Satu Soal, Sepuluh Wajah: AI Membuat Variasi Soal Ulangan"
date: 2026-11-28T20:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Pengalaman saya meminta AI membuat variasi soal ulangan dari satu soal inti, lalu memeriksanya satu-satu sebelum dicetak."
featuredImage: "featured-image.webp"
tags: ["AI", "asesmen", "perangkat pembelajaran"]
categories: ["AI dalam Pendidikan"]
math:
  enable: true
---

Sabtu sore dua minggu lalu, saya duduk di depan laptop dengan satu soal ulangan yang sudah selesai — dan satu masalah yang lama: ulangan kelas VII di rombel 7A dan 7B bertepatan hari yang sama. Anak-anak dua kelas itu berteman akrab di luar jam sekolah. Kalau saya mengulangkan soal yang sama, sebelum bel jam istirahat berbunyi, jawabannya sudah berpindah kelas lewat grup WhatsApp. Kalau saya menulis satu set soal baru, itu berarti tambahan satu jam kerja di akhir pekan yang sudah lama saya utang ke keluarga.

Malam itu saya mencoba jalan yang beberapa waktu terakhir mulai saya andalkan: saya minta AI membuat variasi soal itu. Bukan menyalinnya ke kelas lain begitu saja — itu terlalu mudah ditebak dan terlalu tidak jujur. Yang saya minta adalah sepuluh wajah berbeda dari satu soal yang sama: struktur berpikirnya tetap, konteks dan angkanya berganti.

## Soal inti yang saya punya

Soal aslinya sederhana, tentang nilai satuan:

> Harga 8 kg jeruk adalah Rp56.000. Berapa harga 3 kg jeruk?

Dari sudut pandang kompetensi, soal ini menguji satu hal: siswa mampu menemukan harga per kilogram dulu, lalu mengalikannya. Langkahnya: $56.000 : 8 = 7.000$, lalu $7.000 \times 3 = 21.000$. Tampak sepele, tapi di lembar jawaban kelas saya, soal semacam ini selalu membagi siswa menjadi dua kelompok: yang langsung menyadari harus mencari harga satuan, dan yang asal mengalikan atau mengurangkan kedua angka yang terlihat.

Saya meminta AI membuat lima variasi dengan dua syarat yang saya tulis eksplisit. Pertama, struktur penyelesaian harus identik: harus lewat nilai satuan. Kedua, konteksnya harus masuk akal untuk anak SMPN 1 Punggur — bukan harga jet pribadi atau saham di bursa. Hasilnya, setelah saya periksa dan sunting, kira-kira begini:

![Contoh variasi soal yang dihasilkan](contoh-variasi.png)

*Contoh variasi: konteks dan angka berubah, struktur berpikir yang diuji tetap sama.*

Ada satu variasi yang justru saya suka: soal D tentang air yang mengisi bak. Angka kecepatan pengisian tidak pernah muncul di soal secara langsung sebagai "harga satuan", sehingga siswa harus menyusun sendiri relasi $6 \text{ liter} : 15 \text{ menit}$. Ini variasi yang tidak bisa dijawab dengan mengenali pola soal — siswa benar-benar harus memahami bahwa semua soal itu bertanya hal yang sama: berapa satu satuan?

## Yang tidak saya serahkan ke AI

Di titik ini, teman-teman guru yang membaca mungkin berpikir: beres, tinggal cetak. Tidak. Justru di sinilah pekerjaan saya mulai. Lima variasi mentah dari AI biasanya punya tiga jenis cacat, dan ketiganya pernah saya temui dalam satu sesi yang sama.

Pertama, angka yang tidak konsisten. Saya pernah mendapat soal yang bilang "harga 6 buku Rp42.000" lalu di pertanyaannya minta harga 10 buku dengan jawaban yang tidak bulat. Untuk ulangan, saya ingin jawaban tetap bersih — bukan karena saya takut anak berhitung, tapi karena ujian ini menguji pemahaman nilai satuan, bukan ketahanan aritmetika panjang. Jadi saya menetapkan sendiri angkanya dan meminta AI menyusun ulang kalimatnya.

Kedua, konteks yang aneh di tanah Lampung. Ada variasi tentang harga tiket bioskop IMAX di mall besar — anak-anak beberapa di antaranya belum pernah ke sana, dan yang penting soal seperti ini terasa bukan milik dunia mereka. Saya ganti dengan konteks warung bu Bu, harga bensin eceran, atau upah jasa angkut panen. Satu-dua kalimat suntingan, tapi soalnya langsung terasa seperti soal kelas saya.

Ketiga, dan paling berbahaya: jawaban yang tidak sengaja bisa ditebak tanpa berhitung. Satu variasi memakai angka 10 dan 60 — siswa yang terbiasa melihat pola bisa langsung menulis 6 tanpa melakukan pembagian apa pun. Ini cacat yang tidak terlihat kalau kita hanya membaca soal; baru terlihat kalau kita mengerjakannya sendiri. Jadi kebiasaan saya: setiap variasi, saya kerjakan dulu di kertas mentah di samping laptop. Empat sampai lima menit untuk semua. Tidak ada yang saya cetak sebelum lolos uji ini.

## Kenapa variasi lebih baik daripada dua soal berbeda

Semula saya pikir ini hanya soal efisiensi. Tapi setelah dua kali memakai metode ini, saya menemukan manfaat yang tidak saya rencanakan.

Karena semua soal ulangan punya struktur yang sama, saya bisa mendiskusikan ulangannya dengan lebih jujur. Saat pembahasan, saya tampilkan dua variasi sekaligus di papan dan bertanya: "Apa yang sebenarnya ditanya dua soal ini?" Anak-anak yang tadinya melihat soal matematika sebagai kumpulan cerita acak mulai melihat sesuatu yang lebih dalam: bahwa di balik konteks yang berbeda-bada ada satu pertanyaan inti yang sama. Ini latihan abstraksi yang sulit saya dapatkan kalau soal ulangan keduanya benar-benar berbeda materi.

Manfaat keduanya untuk saya sendiri: set soal yang strukturnya konsisten membuat kunci jawaban saya rapi, dan ketika ada siswa yang protes "kok soalnya beda dengan punya teman saya", saya bisa menjelaskan dengan tampil: angkanya memang beda, tapi kalian diminta hal yang sama. Keberatan itu justru membuka diskusi yang baik.

## Bagaimana prompt-nya sebenarnya

Beberapa rekan guru menanyakan bentuk permintaannya. Tidak ada mantra ajaib; hanya perintah yang spesifik. Kira-kira begini yang saya tulis:

> Saya punya soal: [teks soal]. Buat 5 variasi dengan syarat: (1) cara penyelesaian harus sama persis — lewat nilai satuan; (2) konteksnya kehidupan siswa SMP di Lampung Tengah: warung, angkutan, kebun, upah jasa; (3) semua angka harus menghasilkan jawaban bulat rupiah; (4) tidak boleh ada angka yang membuat jawaban bisa ditebak tanpa berhitung. Tulis juga jawaban tiap variasi.

Empat syarat itu bukan bawaan template, semuanya lahir dari cacat yang pernah saya alami. Kalau saya mulai lagi dari nol di kelas lain, daftar syaratnya akan tumbuh lagi sesuai jenis soalnya. Dan itulah sebenarnya intinya: AI hanya sekuat rincian yang kita tuntut darinya.

![Alur kerja satu soal menjadi ulangan](alur-variasi.png)

*Alurnya sederhana: soal inti, variasi, pemeriksaan, baru cetak. Langkah ketiga tidak pernah dilewati.*

## Satu hal yang tetap saya pegang

Ada kekhawatiran yang sering saya dengar di ruang guru: kalau AI bisa membuat soal, apakah guru akan menjadi penonton pekerjaan sendiri? Pengalaman setengah semester ini menjawab sebaliknya. Yang berubah bukan tanggung jawab saya, melainkan bentuknya. Dulu energi saya habis untuk menyalin dan mengubah angka; sekarang energi itu habis untuk hal yang lebih khas guru: memeriksa apakah soal jujur, konteksnya dekat dengan murid saya, dan jebakannya layak diberikan.

Satu soal, sepuluh wajah. Sepuluh wajah itu semua harus melewati mata saya dulu sebelum boleh menghadap murid-murid saya. Di situ saya masih guru; AI cuma asisten yang mengetik lebih cepat.

> 📎 **Catatan:** Artikel ini tidak menyertakan berkas TikZ karena tidak membahas gambar geometri. Template permintaan di atas silakan disalin dan disesuaikan dengan konteks sekolah masing-masing.
