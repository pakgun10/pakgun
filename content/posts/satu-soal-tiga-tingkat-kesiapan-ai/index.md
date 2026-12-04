---
weight: 1
title: "Satu Soal, Tiga Tingkat Kesiapan: Diferensiasi Soal dengan Bantuan AI"
date: 2026-12-03T16:30:00+07:00
draft: false
authors: ["Gunanto"]
description: "Ketika satu lembar soal tidak lagi cukup untuk satu kelas, saya mulai meminta AI menurunkan dan menaikkan tingkat soal yang sama — lalu menyuntingnya dengan kriteria yang hanya saya yang tahu."
featuredImage: "featured-image.png"
tags: ["Diferensiasi", "AI", "Asesmen"]
categories: ["AI dalam Pendidikan"]

math:
  enable: true
---

Di kelas VII saya ada Bima (bukan nama sebenarnya) dan ada Salsa. Bisa dibilang mereka duduk di dua ujung kelas, bukan secara tempat duduk, tapi secara kesiapan. Ketika saya memberikan soal tentang bilangan berpangkat, Bima selesai dalam sepuluh menit lalu mulai menggambar di pinggir lembar — bukan karena nakal, tapi karena sudah tidak ada lagi yang harus dia kerjakan. Salsa masih terdiam di soal kedua, menatap $2^5$ seperti menatap tulisan di dinding rumah tetangga yang tidak pernah dia perhatikan sebelumnya.

<!--more-->

Dulu, jawaban saya sederhana: soalnya sama untuk semua, yang kurang cepat harus lebih giat. Kalimat itu nyaman, tapi sebenarnya saya menyerah begitu saja pada kenyataan bahwa satu lembar soal memang tidak bisa melayani dua puluh delapan anak dengan dua puluh delapan titik awal yang berbeda. Nasihat diferensiasi di buku pedoman terdengar indah, sampai saya yang harus benar-benar menulis tiga versi lembar kerja untuk empat kelas berbeda, malam sebelum hari Minggu, dengan mata yang sudah berat.

Jadi ketika mulai lebih serius memakai AI untuk pekerjaan mengajar, diferensiasi soal adalah hal pertama yang saya coba — dan juga hal pertama yang membuat saya menyadari batas-batasnya.

## Yang saya minta AI lakukan

Prosesnya tidak mulai dari AI. Mulai dari soal saya sendiri. Ambil contoh soal yang pernah saya tulis untuk ulangan bilangan berpangkat:

> Sebuah bakteri membelah diri menjadi dua setiap 20 menit. Jika mula-mula ada 4 bakteri, berapa banyak bakteri setelah 2 jam?

Soal yang lumayan, kalimatnya jelas, konteksnya wajar. Dari satu soal ini, saya minta AI membuat tiga turunannya dengan tingkat kesiapan yang berbeda:

- **Versi dasar**, untuk anak yang masih menguatkan konsep: bilangan yang diperbesar dan waktu yang diperpanjang, sehingga perkalian berulangnya terasa tapi masih bisa dihitung pelan-pelan.
- **Versi lanjut**, untuk anak seperti Bima: waktunya tidak kelipatan rapi — misalnya bakteri berbelah setiap 25 menit dan pertanyaannya berapa banyak setelah 1 jam 50 menit — sehingga anak harus berpikir dulu sebelum menghitung.
- **Versi bantuan**, untuk anak yang masih tersandung di konsep dasar: soal yang sama tapi dipecah menjadi pertanyaan-pertanyaan kecil yang menyusun tangga.

Versi bantuan itu contohnya begini:

> a. Berapa kali bakteri membelah diri dalam 2 jam?
> b. Setiap kali membelah, jumlahnya menjadi berapa kali sebelumnya?
> c. Tuliskan perkalian berulang yang menyatakan banyak bakteri setelah 2 jam.
> d. Hitung hasilnya.

Langkah c-lah yang penting: anak tidak langsung menghadapi $4 \times 2^6$, tapi menemukannya sendiri lewat tangga. AI menulis kerangka tangganya dalam hitungan detik. Di sinilah nilai AI terasa paling jujur: ia tidak membuat saya lebih pintar, ia membuat pekerjaan yang melelahkan tapi mekanis menjadi cepat, supaya tenaga saya tersisa untuk hal yang hanya bisa saya lakukan.

## Bagian yang tidak bisa diserahkan

Karena jika langsung dipakai, ketiga versi itu punya masalah. Masalahnya bukan di matematikanya — AI jarang salah menghitung $2^6$. Masalahnya di hal-hal yang tidak bisa AI ketahui.

Pertama, **bahasanya**. Versi bantuan buatan AI awalnya berbunyi: "Tentukan eksponen yang merepresentasikan pembelahan bakteri..." Kalimat itu, di depan anak yang sudah kesulitan membaca soal, bukan bantuan — itu tembok tambahan. Saya menulis ulang dengan kosakata yang saya tahu dipahami kelas saya: "berapa kali" alih-alih "berapa kali iterasi", "jadi dua" alih-alih "menggandakan diri". Ternyata bagian tersulit dari soal versi mudah justru bahasanya, bukan angkanya.

Kedua, **jawaban yang menipu**. Untuk versi lanjut, AI pernah menghasilkan soal bakteri yang berbelah setiap 25 menit dalam 1 jam 50 menit — tapi kunci jawabannya dihitung seolah-olah belahan terjadi tepat setiap kali waktu penuh tercapai, tanpa memikirkan apakah belahan terakhir "kebagian" atau belum. Saya harus memutuskan dulu, sebagai guru, aturan mainnya: belahan terjadi hanya pada kelipatan 25 menit yang genap, jadi dalam 110 menit ada 4 belahan, dan jawabannya $4 \times 2^4$. Ketidakjelasan kecil di soal cerita adalah lubang tempat murid gagal — dan hanya guru yang mengenal kelasnya yang bisa menutup lubang itu.

Ketiga, **keseimbangan antar versi**. Ketiga versi harus dikerjakan dengan waktu yang wajar dan dinilai dengan bobot yang adil. Kalau versi dasar hanya butuh 2 menit dan versi lanjut butuh 15, anak yang menerima versi dasar akan merasa "diberi soal bayi" — dan perasaan itu lebih merusak daripada soal yang sulit. Saya akhirnya menyepakati dengan kelas: versi boleh berbeda, tapi nilai maksimalnya sama, dan siapa pun boleh meminta versi yang lebih menantang kapan saja.

![](diagram-tiga-versi.png)
*Tiga versi dari satu soal yang sama — semua dinilai dengan bobot yang sama.*

## Apa yang berubah di kelas

Perubahan terbesar bukan pada nilai. Nilai memang naik sedikit, tapi yang membuat saya betul-betul berhenti dan memperhatikan adalah hal yang lebih kecil: Bima berhenti menggambar di pinggir lembar. Ada soal yang benar-benar membuatnya berpikir, dan berpikir itu ternyata lebih menarik daripada coretan. Di ujung lain, Salsa untuk pertama kalinya menyelesaikan lembar kerja sampai bawah — bukan karena soalnya jadi lebih mudah, tapi karena tangganya membuat langkah-langkahnya kelihatan, dan kelihatan artinya bisa dinaiki.

Ada juga efek yang tidak saya rencanakan. Karena versinya berbeda, anak-anak mulai berbicara tentang cara mengerjakan, bukan tentang jawabannya. Mereka tidak bisa lagi menyontek angka dari tetangga, jadi yang berpindah antar bangku adalah pertanyaan: "Eh, bakteri ini belah tiap berapa menit, kok? Punyaku tiap 20." Pertanyaan itu — membandingkan struktur soal, bukan mencuri hasil — adalah perilaku yang selama ini saya kejar dengan susah payah lewat diskusi kelompok, dan muncul sendiri karena desain lembar kerjanya.

## Yang saya pelajari

Diferensiasi dengan AI bukan tentang menekan tombol dan mendapat tiga lembar siap cetak. Ia lebih mirip punya asisten yang menyalin naskah dengan sangat cepat, tapi butuh penyunting yang tahu siapa pembacanya. AI memberi saya tulang punggung — struktur, variasi angka, kerangka tangga. Saya menyumbang yang tidak bisa dihitung: kosakata kelas saya, kebiasaan salah anak-anak saya, dan selera untuk menilai kapan satu soal terasa jujur.

Dan satu hal lagi, yang mungkin paling penting: tiga versi soal bukan tiga label anak. Bima tidak selalu butuh versi lanjut, dan Salsa tidak selalu butuh tangga. Minggu depan mereka boleh tertukar, dan lembar kerjanya harus siap untuk itu. Kalau diferensiasi berubah menjadi pemusatan anak ke jalur tetap, saya tidak sedang membantu mereka — saya sedang membatasi mereka dengan lebih rapi.

> 📎 **Catatan praktis:** mintalah AI membuat tiga versi *dengan kunci jawaban dan penjelasan langkah* untuk setiap versi — bukan hanya soalnya. Kunci per versi memaksa Anda memeriksa setiap soal saat menulis ulang, dan di situlah kesalahan kecil seperti soal bakteri tadi tertangkap.
