---
title: "Ketika Internet Sekolah Sedang Lemah: Pelajaran yang Saya Terima dari Jam Pelajaran yang Tidak Jalan"
date: 2026-12-09T09:30:00+07:00
draft: false
authors: ["Gunanto"]
description: "Cerita hari ketika kuis online saya gagal jalan karena internet sekolah lemah, dan bagaimana hari itu mengubah cara saya merancang aplikasi GezyTech."
featuredImage: "featured-image.png"
tags: ["gezytech", "offline", "infrastruktur", "teknologi pendidikan"]
categories: ["Teknologi Pendidikan"]
---

Hari itu saya cukup percaya diri. Jam ketiga, kelas VIII-A, kuis lima soal di GezyQuiz untuk menutup materi barisan aritmetika. Laptop saya sudah saya cek malam sebelumnya di rumah: halaman terbuka, tombol muncul, soal terbacak. Saya datang ke sekolah dengan satu tautan yang tinggal saya bagikan.

Realitanya lain. Siswa satu per satu mencoba membuka tautan itu, dan yang muncul di layar mereka adalah lingkaran yang berputar pelan di tengah halaman. Internet sekolah sedang lemah. Setengah kelas menunggu, setengah kelas mulai saling meminjam kuota. Lima menit pertama saya habis untuk menenangkan barisan yang mulai riuh, dan di jam kelima seharusnya ada tiga kelas lagi yang menunggu perlakuan yang sama.

Saya akhirnya mencoret rencana, menulis lima soal itu di papan tulis, dan kuis jalan dengan cara yang sudah berumur seratus tahun: kertas dan tinta. Kelas jalan, materi sampai. Tapi di jalan pulang saya terus memikirkan satu hal — aplikasi yang saya bangun dengan begitu semangat ternyata punya ketergantungan yang tidak pernah saya hitung: koneksi.

<!--more-->

## Bukan Sekali Ini Saja

Kalau mengajar di sekolah negeri di daerah, kejadian seperti ini bukan langka. Ada hari-hari internet sekolah berjalan bagus, ada hari-hari seadanya, dan ada hari-hari praktis tidak ada. Jadwalnya tidak bisa saya pilih. Saya tidak bisa memutuskan bahwa hari Selasa internet harus cepat karena saya menyusun kuis online.

Pola kegagalan yang saya alami juga tidak seragam. Kadang halaman terbuka tapi lambat sehingga satu soal butuh hampir setengah menit untuk muncul — dan siswa sudah membaca setengah soalnya sebelum gambar selesai. Kadang kuis jalan tapi jawaban siswa tidak sampai ke server, sehingga di aplikasi tercatat "belum mengerjakan" padahal dia sudah menekan selesai tiga kali. Yang paling memalukan versi saya sendiri: di hari-hari bagus semuanya mulus, jadi saya lupa bahwa hari-hari buruk itu bukan pengecualian yang mungkin terjadi sekali, tapi bagian dari musim yang datang dan pergi.

Di ruang guru, teman-teman saya sering menyebut fenomena ini dengan kalimat yang lebih lugas: "Aplikasi Pak Gunanto bagus, tapi selalu minta hari yang cerah." Saya tidak bisa berdebat. Itu kritik yang benar.

## Menghitung Ketergantungan, Bukan Menilai Kualitas

Dari situ saya belajar cara melihat aplikasi yang berbeda. Dulu saya menilai aplikasi dari fitur: bisa buat soal, bisa acak pilihan, bisa rekap nilai. Sekarang saya menilainya dari pertanyaan lain: saat koneksi putus di tengah jam pelajaran, apa yang masih bisa jalan?

Yang menarik, jawabannya bukan hitam-putih. Ada beberapa lapisan kegagalan yang masing-masing perlu disiasati beda. Halaman yang lambat terbuka itu masalah ukuran: kalau satu halaman kuis menarik puluhan gambar besar sebelum menampilkan soal pertama, internet lemah langsung mematikan jam pelajaran. Jawaban yang tidak sampai server itu masalah penyimpanan sementara: seharusnya jawaban siswa tersimpan dulu di perangkatnya, dan baru dikirim ketika koneksi pulih — bukan hilang begitu saja. Dan halaman yang sama sekali tidak terbuka itu masalah desain: kalau aplikasi memang butuh koneksi untuk apa saja, jangan saya jadikan satu-satunya jalur di tengah jam pelajaran.

Saya mulai merapikan GezyTech satu per satu dari sudut pandang ini. Lembar materi siswa saya paksa muat lebih ringan: gambar dikompres, yang tidak penting tidak dimuat sampai diminta. Untuk kuis, saya menambahkan penyimpanan jawaban di perangkat siswa — kalau kirim ke server gagal, jawaban tidak hilang, dia tinggal menunggu dan mencoba lagi diam-diam. Untuk halaman-halaman yang dipakai paling sering, saya minta browser menyimpan salinannya, sehingga siswa yang pernah membuka materi itu sekali bisa membukanya lagi bahkan ketika internet sedang tidur.

Perubahan yang paling sederhana justru yang paling sering saya lupakan dulu: jangan pernah merancang satu jam pelajaran hanya dengan satu jalur. Kini kuis online selalu saya persiapkan dengan rencana B yang bukan turunannya — soal versi kertas yang identik, siap dipakai dua menit setelah saya memutuskan internet kalah.

## Ternyata Ini Masalah Klasik

![Rencana A dan Rencana B: dua jalur yang siap sebelum jam pelajaran](rencana-a-b.png)
*Gambar: dua jalur yang saya siapkan sebelum setiap jam pelajaran — kuis online dengan penyimpanan jawaban di perangkat, dan versi kertas yang identik.*

Setelah menyibukkan diri memperbaiki, saya baru sadar bahwa masalah ini sudah lama ditelusuri orang-orang yang membangun aplikasi web. Ada istilahnya: desain *offline-first* — aplikasi yang dianggapnya kondisi tanpa koneksi sebagai kondisi normal, bukan kondisi darurat. Kegagalan jaringan bukan hal yang aneh yang tidak perlu disiapkan, tapi salah satu keadaan yang pasti terjadi, seperti mati lampu di rumah.

Ada juga konsep *progressive web app*: halaman web yang bisa menyimpan dirinya di perangkat, supaya buka ulang tidak perlu menunggu jaringan lagi. Konsepnya terdengar mahal, tapi implementasi paling sederhananya tidak jauh lebih rumit dari menulis beberapa baris pengaturan dan menyiapkan satu berkas kecil yang menyimpan salinan halaman.

Yang bikin saya kagum bukan teknologinya, tapi filosofinya. Pembangun aplikasi yang serius tidak berhenti di "aplikasinya jalan di laptop saya yang internetnya kencang". Dia bertanya, bagaimana kalau jaringannya seperti sekolah saya?

## Jaringan yang Lemah Justru Menentang Kecanggihan

Ada satu kesimpulan kecil yang saya suka dari seluruh perjalanan ini. Internet yang lemah ternyata menjadi pemeriksa yang jujur bagi aplikasi pendidikan. Dia menolak fitur yang berlebihan. Dia menghukum halaman yang berat. Dia membuka mata saya bahwa desain yang baik di dunia pendidikan bukan desain yang paling canggih, tapi desain yang paling sederhana yang tetap sampai ke siswa terakhir, di hari internet yang sedang tidak sedang.

Saya juga jadi lebih rendah hati soal kritik saya sendiri. Dulu saya menganggap masalah ini masalah sekolah saya sendiri — internet daerah, internet sekolah, bukan tanggung jawab aplikasi. Sekarang saya pikir justru itu yang membuat aplikasi pendidikan di Indonesia berbeda: kalau aplikasi bisa berjalan lancar di kelas VIII-A pada hari Selasa, itu bukan keberhasilan. Keberhasilannya ada di hari ketika internet paling lemah, di jam terakhir sebelum bel, ketika siswa yang paling jauh poin sosialnya masih bisa menyelesaikan soalnya tanpa merasa dirinya yang paling tertinggal.

Minggu lalu kelas VIII-A kembali mengikuti kuis di GezyQuiz — kali ini di hari yang internetnya sekali lagi tidak sedang. Sembilan dari tiga puluh siswa mengalami pengiriman jawaban gagal di tengah kuis. Tidak ada yang panik. Ketika koneksi pulih, jawaban mereka terkirim sendiri. Tidak ada nilai yang hilang, tidak ada kelas yang berubah menjadi riuh.

Aplikasi yang jalan di hari-hari yang tidak cerah — itu standar baru yang saya pilih.
