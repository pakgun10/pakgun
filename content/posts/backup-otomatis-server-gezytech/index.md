---
title: "Cadangan yang Tidak Pernah Saya Pikirkan Sampai Hampir Terlambat"
date: 2026-11-28T17:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Kisah sederhana bagaimana saya akhirnya memasang backup otomatis di server GezyTech — dan kenapa guru yang punya aplikasi sendiri wajib punya rencana cadangan."
featuredImage: "featured-image.webp"
tags: ["backup", "VPS", "GezyTech", "server", "data"]
categories: ["Teknologi Pendidikan"]
math:
  enable: true
---

Ada satu pekerjaan yang di kalangan penghobi bikin aplikasi selalu tertunda: backup. Bukan karena sulit — sebenarnya sepele. Tapi karena tidak pernah mendesak, sampai suatu hari mendesak.

<!--more-->

Malam itu saya mau membuka GezyCBT untuk mengecek hasil ulangan harian kelas VIII. Server menjawab. Aplikasi terbuka. Tapi di satu kelas, daftar jawaban siswa untuk satu sesi terakhir kosong. Tidak error, tidak ada pesan mencolok — cuma hilang. Untung, sekitar sepuluh menit kemudian saya sadar itu cuma masalah tampilan sederhana yang beres setelah refresh dan pembersihan cache. Tapi dalam sepuluh menit itu, jantung saya sempat jatuh ke lantai ruang guru.

Dan malam itu pula saya bertanya pada diri sendiri, pertanyaan yang seharusnya sudah saya tanyakan sejak server pertama kali saya nyalakan: kalau besok server ini benar-benar hilang, apa yang hilang bersamanya?

## Menyusun Daftar yang Hilang

Cara paling jujur menjawab pertanyaan itu adalah menulis daftarnya satu per satu. Saya duduk dan mulai mencatat:

- Hasil CBT — jawaban siswa, nilai, riwayat sesi. Ini yang paling saya takutkan. Ini bukan sekadar data; ini pekerjaan anak-anak selama ulangan berlangsung.
- Database multivote dan kuis interaktif — hasil pemilihan OSIS, skor kelas.
- Jurnal mengajar harian saya di aplikasi Teach. Tanggal, materi, kehadiran, refleksi per kelas. Kalau ini hilang, satu semester catatan mengajar saya lenyap.
- Konten blog ini sendiri, beserta gambar-gambarnya.
- Konfigurasi server: Nginx, sertifikat SSL, berkas systemd tiap aplikasi.

Menulis daftar itu terasa seperti menemukan kartu-kartu yang selama ini saya mainkan tanpa sadar. Semua kartu itu satu tumpukan di satu tempat — satu mesin. Satu mesin yang juga bisa rusak, bisa terhapus, bisa dibatasi kuotanya, bisa salah konfigurasi oleh tangan saya sendiri jam dua pagi.

Ketika semua telur ada di satu keranjang, pekerjaan kita berhenti jadi "hobi menulis aplikasi" dan mulai jadi tanggung jawab menjaga arsip orang lain — arsip jawaban siswa, arsip rapor praktik, arsip jurnal. Guru mungkin tidak menyebutnya dengan istilah yang megah. Kita menyebutnya dengan satu kata: **aman**.

## Sifat Cadangan yang Baik

Sebelum memasang apa pun, saya menyepakati tiga sifat yang harus dimiliki backup saya. Pertama, **otomatis**. Backup yang butuh saya ingat sama saja dengan backup yang tidak ada — guru punya terlalu banyak hal untuk diingat. Kedua, **di tempat lain**. Cadangan yang disimpan di mesin yang sama tetap mati bersama mesinnya. Ketiga, **pernah diuji pulihnya**. Cadangan yang tidak pernah direstorasi hanyalah berkas yang memakan ruang disk, memberi rasa aman palsu.

Dari tiga sifat itu, gambarannya jadi sederhana:

![](diagram-backup.png)

*Ilustrasi sederhana: setiap malam database dan berkas penting dikemas, disimpan di server, lalu dikirim ke penyimpanan di luar server. Yang tidak digambarkan: lega hati.*

## Memasangnya dengan Pengalaman Guru

Saya tidak pakai sistem yang rumit. Server saya kecil, aplikasi-aplikasinya punya kebutuhan yang jelas: database dan berkas data di satu sisi, kode aplikasi di sisi lain. Kode aplikasi sebenarnya sudah aman karena hidup di repositori Git — kalau server hilang, kode bisa di-clone lagi. Yang tidak ada tempat lain adalah **data**. Jadi fokusnya satu: database dan folder data.

Skrip backup-nya pendek. Intinya tiga langkah: buang cadangan lama yang sudah lebih dari tujuh hari, buat cadangan baru dari database dengan `mariadb-dump` beserta folder data yang dikompres, lalu kirim ke penyimpanan awan dengan `rclone`. Bagian `rclone` butuh sedikit penyetelan awal — satu kali otorisasi untuk menyambungkan server ke penyimpanan awan — tapi setelah itu dia bekerja senyap.

Skrip itu kemudian dijadwalkan lewat cron, jam setengah empat pagi. Kenapa jam segitu? Karena jam itu sekolah masih sepi, trafik nol, dan kalau backup gagal besok pagi ada waktu untuk memperbaikinya sebelum ada yang memakai aplikasi.

```bash
# cuplikan inti skrip backup (disederhanakan)
mariadb-dump --all-databases > "$DIR/db-$(date +%F).sql"
tar czf "$DIR/data-$(date +%F).tar.gz" ~/data
rclone copy "$DIR" remote:gezytech-backup
find "$DIR" -mtime +7 -delete
```

Ada satu detail yang tidak ditulis di mana-mana tapi penting untuk didengar: aturan hapus tujuh hari itu saya pasang dengan **hati-hati**. Kasus klasiknya — salah menulis tanggal, satu `find` yang agresif, dan cadangan lama hilang sebelum yang baru terbentuk. Karena itu skripnya saya uji dulu tanpa baris hapus, dijalankan manual beberapa hari, baru baris pembersih diletakkan di urutan paling akhir, setelah pengiriman ke luar server benar-benar sukses.

## Uji yang Paling Jujur: Kembalikan

Pasangnya mungkin satu jam. Tapi bagian yang membuat saya benar-benar bisa tidur adalah yang berikutnya: **mencoba memulihkan**. Suatu sore, dengan sengaja, saya ambil satu berkas cadangan terbaru dan memulihkan satu database ke nama sementara, lalu memeriksa isinya. Tabel ada. Baris ada. Nilai-nilai kelas ada, lengkap dengan tanggalnya.

Ada perasaan aneh saat melihat data sendiri muncul kembali dari berkas yang tiga hari lalu dibuat mesin tanpa saya tahu. Seperti menemukan kunci cadangan rumah ternyata benar-benar membuka pintu, bukan cuma bentuknya mirip kunci. Dari situlah saya tahu sistemnya jalan — bukan cuma karena log-nya bilang `backup completed`.

## Pelajaran untuk Rekan Guru yang Punya Aplikasi

Kalau Bapak/Ibu juga sedang membangun aplikasi kecil untuk sekolah — kuis, absensi, jurnal, apa pun yang menyimpan data siswa — saya ingin menyampaikan satu hal dengan nada memohon: **jangan tunggu data hilang dulu untuk mulai backup**. Yang membuat backup terasa mendesak biasanya bukan sisi teknis, tapi sisi hati: menyadari bahwa data itu bukan punya kita. Itu catatan perjalanan belajar anak-anak. Ijazah mini berupa jejak usaha mereka.

Tiga langkahnya bisa dimulai malam ini juga:

1. Tulis daftar apa saja yang di server Anda tidak punya salinan di tempat lain.
2. Buat cadangan otomatis harian, kirim ke tempat lain, buang yang tua dengan aturan yang jelas.
3. Sekali saja, uji memulihkan. Buktikan kuncinya membuka pintu.

Tidak perlu sistem kelas perusahaan. Server sekolah kecil butuh kejujuran sederhana: cadangan harian yang benar-benar dipulihkan sekali jauh lebih berharga daripada rencana tangguh bencana yang hanya ada di kepala.

Malam-malam berikutnya, ketika saya membuka hasil CBT kelas VIII dan daftar jawaban muncul lengkap, ada rasa berbeda. Dulu rasa itu namanya lega sesaat. Sekarang rasanya namanya tenang — karena di suatu tempat di luar server, di penyimpanan yang tidak akan mati bersama mesin saya, ada salinan yang terus diperbarui tiap dini hari, diam-diam, tanpa diminta.

Dan bagi guru yang pekerjaannya menanam pengetahuan di kepala anak-anak — pekerjaan yang tidak bisa dibackup — setidaknya jejak digitalnya kini punya tempat berlindung.
