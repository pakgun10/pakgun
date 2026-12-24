---
weight: 1
title: "Naik Empat Poin, Kelihatan Dua Kali Lipat: Sumbu yang Dipotong pada Diagram Batang"
date: 2026-12-25T05:40:00+07:00
draft: false
authors: ["Gunanto"]
description: "Persentase siswa yang mengumpulkan tugas tepat waktu naik dari 78% menjadi 82%. Itu kenaikan empat poin persentase, sekitar 5,1% secara relatif. Tetapi kalau sumbu tegak diagram batangnya dimulai dari 74, batang kedua terlihat tepat dua kali lebih tinggi — dan mata kita percaya gambarnya sebelum membaca angkanya."
featuredImage: "featured-image.webp"
tags: ["Statistika", "Diagram Batang", "Analisis Data", "Literasi Data", "Kelas VIII"]
categories: ["Matematika"]

math:
  enable: true
---

"Pak, naiknya dua kali lipat!" Kalimat seperti itu gampang sekali muncul di kelas ketika sebuah diagram batang ditampilkan di layar. Batang kedua memang menjulang jauh di atas batang pertama, jadi kesimpulan itu terasa wajar. Masalahnya, mata kita membaca *panjang batang*, sedangkan data sebenarnya tertulis kecil-kecil di sumbunya. Kalau sumbu itu tidak dimulai dari nol, panjang batang berhenti bercerita jujur tentang nilai datanya — dan kenaikan kecil bisa tampak seperti lompatan besar.

<!--more-->

## Dua gambar, data yang sama persis

Ambil contoh sederhana yang sering saya pakai untuk membuka diskusi. Misalkan persentase siswa yang mengumpulkan tugas tepat waktu naik dari 78% pada bulan pertama menjadi 82% pada bulan kedua. Kabar baik, tentu, tetapi kenaikannya hanya empat poin. Sekarang data yang sama itu digambar dua kali. Gambar kiri sumbu tegaknya dimulai dari 0, gambar kanan dimulai dari 74.

![Dua diagram batang untuk data 78 persen dan 82 persen, yang satu sumbunya mulai dari nol dan yang lain mulai dari 74](diagram-sumbu-nol-vs-dipotong.png)

*Gambar: Data yang sama, 78% dan 82%, digambar dengan sumbu mulai dari 0 (kiri) dan mulai dari 74 (kanan). Di gambar kanan batang kedua terlihat dua kali lebih tinggi, padahal nilainya hanya naik empat poin.*

Di gambar kiri, kedua batang hampir sama tinggi, dan memang begitulah kenyataannya: 82 tidak jauh dari 78. Di gambar kanan, batang kedua tampak dua kali batang pertama. Tidak ada angka yang diubah, tidak ada data yang ditambah. Yang diubah hanya titik awal sumbunya. Seluruh kesan dramatis itu lahir dari satu keputusan kecil yang nyaris tidak terlihat oleh pembaca yang terburu-buru.

## Mengapa mata kita tertipu

Pada diagram batang, pesan utamanya disampaikan oleh panjang batang. Kita membandingkan dua batang seperti membandingkan dua penggaris: yang satu dua kali lebih panjang, berarti nilainya dua kali lebih besar. Perbandingan itu hanya sah kalau kedua batang diukur dari nol yang sama.

Begitu sumbu dimulai dari 74, yang terlihat bukan lagi 78 dan 82, melainkan sisa di atas 74. Batang pertama yang tampak tingginya $78 - 74 = 4$ satuan, sedangkan batang kedua $82 - 74 = 8$ satuan. Perbandingan yang ditangkap mata adalah

$$\frac{82-74}{78-74} = \frac{8}{4} = 2,$$

tepat dua kali lipat. Padahal perbandingan nilai sebenarnya adalah $\frac{82}{78} \approx 1{,}05$. Batang kedua sebenarnya hanya sekitar 5% lebih tinggi, bukan 100% lebih tinggi. Selisih antara kesan gambar dan kenyataan angka itulah yang membuat sumbu terpotong berbahaya pada diagram batang: gambarnya tidak berbohong secara teknis — angkanya tercetak benar — tetapi kesannya menipu.

Di sini sekalian ada istilah yang layak dibedakan dengan hati-hati di kelas. Kenaikan dari 78% ke 82% adalah kenaikan **empat poin persentase**, karena kita mengurangkan dua persentase: $82\% - 78\% = 4$ poin persentase. Kalau dinyatakan sebagai kenaikan relatif terhadap nilai awal, hitungannya $\frac{4}{78} \times 100\% \approx 5{,}1\%$. Jadi kalimat yang jujur berbunyi: "naik empat poin persentase, atau sekitar 5,1% dari nilai awalnya." Kalimat "naik 4%" saja sudah kabur, apalagi "naik dua kali lipat".

## Seberapa jauh sumbu bisa menggeser cerita

Bagian yang paling membuka mata bagi siswa biasanya bukan contoh 74 itu, melainkan menyadari bahwa angka awal sumbu adalah tombol yang bisa diputar sesuka hati pembuat grafik. Dengan data 78 dan 82 yang sama, perbandingan tinggi batang yang terlihat adalah $\frac{82-a}{78-a}$ bila sumbu dimulai dari $a$. Coba beberapa nilai:

| Angka awal sumbu | Tinggi terlihat batang 1 | Tinggi terlihat batang 2 | Perbandingan terlihat |
|---|---|---|---|
| 0 | 78 | 82 | 1,05 kali |
| 50 | 28 | 32 | 1,14 kali |
| 70 | 8 | 12 | 1,50 kali |
| 74 | 4 | 8 | 2,00 kali |
| 76 | 2 | 6 | 3,00 kali |

![Grafik perbandingan tinggi batang yang terlihat terhadap angka awal sumbu](diagram-perbandingan-terlihat.png)

*Gambar: Perbandingan tinggi batang yang terlihat, $\frac{82-a}{78-a}$, untuk berbagai angka awal sumbu $a$. Makin dekat angka awal itu ke 78, makin meledak kesan kenaikannya, sementara data tidak berubah sama sekali.*

Perhatikan polanya. Selama angka awal sumbu masih jauh dari nilai data, gambarnya masih cukup jujur. Tetapi begitu angka awal mendekati nilai terkecil, batang pertama menyusut mendekati nol dan perbandingannya meledak. Pembuat grafik yang ingin terlihat hebat tidak perlu memalsukan data; cukup menggeser sumbu. Itulah sebabnya membaca diagram tidak boleh berhenti pada batang yang paling tinggi — mata harus turun dulu ke angka pertama di sumbu tegaknya.

## Jadi sumbu harus selalu mulai dari nol?

Untuk diagram batang, jawaban singkatnya: ya, mulailah dari nol, karena panjang batang adalah alat ukurnya. Memotong batang sama saja dengan memotong penggaris lalu membandingkan sisanya.

Tetapi aturan itu tidak berlaku sama untuk semua jenis grafik. Pada diagram garis, yang dibaca adalah posisi titik dan kemiringan garis, bukan panjang dari nol. Grafik suhu tubuh yang bergerak antara 36,5 dan 37,5 derajat, misalnya, akan tampak datar dan tidak informatif kalau sumbunya dipaksa mulai dari nol; di sana sumbu yang diperbesar justru membantu melihat perubahan kecil yang penting. Syaratnya, angka awal sumbu harus terlihat jelas dan pembaca diberi tahu bahwa fokusnya adalah perubahan, bukan perbandingan besar nilai.

Ada juga jalan tengah yang jujur untuk diagram batang: kalau rentang datanya memang sempit, tampilkan nilainya sebagai label di ujung batang, beri tanda patahan sumbu yang mencolok, atau ganti bentuknya menjadi diagram titik. Dan sebaliknya, sumbu mulai dari nol pun bisa menyembunyikan cerita bila skalanya terlalu lebar — perubahan yang berarti bisa tampak seperti garis datar. Kejujuran grafik bukan soal satu aturan kaku, melainkan soal apakah kesan yang ditangkap mata sebanding dengan angka yang sebenarnya.

## Tiga pertanyaan sebelum percaya

Di kelas, saya membiasakan tiga pertanyaan setiap kali kami bertemu diagram batang, entah di buku paket, poster, atau tangkapan layar dari internet. Pertama, sumbu tegaknya mulai dari angka berapa? Kedua, berapa selisih nilai sebenarnya, bukan selisih tinggi batangnya? Ketiga, apakah perbandingan panjang batang sesuai dengan perbandingan nilainya? Tiga pertanyaan itu hanya butuh beberapa detik, tetapi cukup untuk membongkar hampir semua grafik yang dibesar-besarkan.

Sebagai latihan, siswa bisa membuat versi mereka sendiri. Ambil data naik dari 45% menjadi 50%, lalu gambar dua kali: sekali dengan sumbu mulai dari 0, sekali mulai dari 40. Pada gambar kedua, tinggi yang terlihat adalah 5 lawan 10 — lagi-lagi tampak dua kali lipat — padahal kenaikannya lima poin persentase, sekitar 11,1% secara relatif. Setelah menggambar sendiri, siswa biasanya tidak lagi mudah tertipu gambar orang lain. Mereka sudah tahu persis di mana tombolnya disembunyikan.

Kenaikan dari 78% menjadi 82% tetap kabar baik, dan tidak perlu dibesarkan menjadi dua kali lipat agar layak dirayakan. Justru di situlah matematika menjaga kita: angka yang jujur, dibaca dengan mata yang kritis, membuat kabar baik tetap kabar baik — tanpa perlu sumbu yang dipotong.
