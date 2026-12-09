---
title: "Satu Data, Sepuluh Surat: Mail Merge dengan LaTeX untuk Surat Orang Tua"
date: 2026-12-09T09:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Ketika menyurati orang tua empat puluh siswa, saya berhenti menyalin-nyalin nama dan belajar membuat template LaTeX yang mengambil data dari satu file."
featuredImage: "featured-image.png"
tags: ["LaTeX", "otomasi", "surat sekolah"]
categories: ["LaTeX"]
math:
  enable: true
---

<!--more-->

Semester lalu saya harus menyurati orang tua murid tentang program remedial. Empat puluh satu siswa, satu isi surat yang sama, hanya nama, kelas, dan jadwalnya yang berbeda. Kalau Anda pernah mengerjakan ini dengan cara lama — copy nama satu per satu ke dokumen, ganti, cek lagi, kalau ada yang salah ketik baru sadar setelah dicetak — Anda tahu rasanya.

Saya juga tahu. Dan saya hampir saja melakukan itu lagi, sampai teringat sesuatu yang sebenarnya sudah lama saya pakai di tempat lain: saat menyusun bank soal, saya pernah membuat satu master soal dengan parameter acak sehingga sepuluh versi soal lahir dari satu file. Kenapa surat orang tua tidak bisa diperlakukan sama? Satu template, satu daftar nama, dan biarkan mesin yang menyusun nama satu per satu.

## Masalahnya Bukan Menulis, Tapi Menyalin

Isi surat remedial sebenarnya cepat ditulis. Lima belas menit, beres. Yang makan waktu justru bagian mekanisnya: menyalin nama dari daftar kelas ke dalam surat, memastikan ejaannya persis seperti di buku induk (orang tua bisa tersinggung kalau nama anaknya salah satu huruf), mengganti jadwal untuk siswa yang remedialnya hari berbeda, lalu mencetak.

Kesalahan yang paling sering saya temukan di masa lalu bukanlah kesalahan konsep, tapi kesalahan salin-tempel: nama tertinggal, jadwal dari surat sebelumnya belum terganti, atau paragraf sapaan masih menyebut nama anak yang sudah pindah sekolah. Semua ini terjadi bukan karena saya lalai, tapi karena tangan manusia memang lelah menyalin hal yang sama empat puluh kali.

Mail merge menyelesaikan persis masalah ini. Idenya sederhana: tulis surat satu kali dengan "lubang-lubang" untuk data yang berubah, simpan data siswa di satu file yang rapi, lalu suruh program menggabungkan keduanya.

## Struktur yang Saya Pakai

Data siswa saya simpan di file CSV — format paling sederhana yang bisa dibuka apa saja, bahkan lembar kerja sekalipun. Contohnya seperti ini:

```csv
nama,jadwal,ruang
Aisyah Putri Ramadhani,Sabtu, 20 Desember 2026,R-12
Bagas Dwi Cahyo,Sabtu, 20 Desember 2026,R-12
Citra Ayu Lestari,Minggu, 21 Desember 2026,R-14
```

Lalu template suratnya satu file LaTeX. Bagian yang berubah saya tandai sebagai perintah yang mengambil argumen, misalnya `\NamaSiswa` dan `\JadwalRemedial`. Bagian badan surat — kalimat pembuka, penjelasan program, kolom tanda tangan — ditulis sekali dan tidak pernah tersentuh lagi.

Cara paling ringkas untuk menggabungkannya adalah dengan skrip kecil: baca CSV baris per baris, untuk setiap baris sisipkan nilai ke template, kompilasi, simpan PDF-nya dengan nama siswa. Skripnya tidak lebih dari lima belas baris Python, dan sekali ditulis, tidak perlu disentuh lagi di semester berikutnya.

Alur kerjanya bisa digambarkan sederhana:

![Diagram alur mail merge: satu file data CSV dan satu template LaTeX digabungkan oleh skrip menjadi banyak PDF, satu per siswa](alur-mail-merge.png)

Yang saya suka dari diagram ini adalah betapa sedikit bagian yang harus berubah antar semester. Data CSV di kiri: tiap semester tinggal mengganti isinya. Template di tengah: kalau kalimat suratnya perlu diperhalus, cukup edit satu file. Hasilnya di kanan: PDF dengan nama file yang rapi, satu per siswa, siap cetak atau siap dikirim.

## Kenapa Tidak Word?

Pertanyaan yang wajar. Word juga punya fitur mail merge, dan kalau Anda sudah nyaman dengan Word, lanjutkan saja. Saya pilih LaTeX karena dua alasan yang tumbuh dari kebiasaan saya sendiri.

Pertama, surat-surat sekolah saya sudah lama dibuat di LaTeX, berdampingan dengan lembar soal dan kisi-kisi. Head sekolah, logo, jarak baris — semuanya sudah ada di preamble yang saya simpan di satu folder. Kalau surat dibuat di aplikasi lain, saya harus membangun ulang tata letak yang sama dari nol. Dengan LaTeX, surat baru hampir selalu turunan dari surat lama.

Kedua, dan ini yang paling terasa: hasil LaTeX itu stabil. Empat puluh satu PDF yang keluar dari skrip punya tata letak yang persis sama, turun baris di tempat yang sama, dan tanda tangannya tidak pernah bergeser karena nama siswa yang kepanjangan. Pernah saya mengalami di masa Word: satu nama yang terlalu panjang menggeser paragraf di bawahnya dan membuat kolom tanda tangan melompat ke halaman berikutnya, hanya untuk satu siswa.

## Perangkap-Perangkap yang Saya Alami Sendiri

Tentu tidak langsung mulus. Beberapa hal yang saya pelajari dengan cara tersandung:

**Nama dengan koma.** Data saya pertama kali berantakan karena satu siswa bernama lengkap dengan gelar keluarga memakai koma, dan CSV saya tidak mengapit kolom dengan tanda kutip. Sejak itu semua kolom saya apit kutip, tanpa kecuali.

**Karakter khusus di nama.** Ada nama siswa memakai tanda petik satu. Di LaTeX, tanda itu bukan tanda petik biasa — dia membuka perintah. Solusi sederhananya: di skrip penggabung, ganti karakter yang berbahaya sebelum disisipkan ke template. Karena sekali ditulis, perbaikan ini berlaku selamanya.

**Nama file PDF.** Saya dulu menamai hasilnya `surat-1.pdf`, `surat-2.pdf`, dan menyesal: saat akan mencetak ulang untuk satu siswa, saya harus membuka satu per satu untuk mencari yang mana milik siapa. Sekarang nama file-nya nama siswanya sendiri, digabung dengan kelas. Mencari ulang jadi lima detik.

**Lembar kosong misterius.** Sekali, satu surat keluar dua halaman dan halaman kedua cuma berisi satu baris. Penyebabnya kolom data yang mengandung spasi ekstra di ujungnya. Ini menegaskan satu hal: data yang rapi setengah dari pekerjaan mail merge. Sepuluh menit membersihkan CSV menghemat satu jam mencetak ulang.

## Yang Berubah di Cara Saya Bekerja

Yang paling saya rasakan bukan kecepatan, tapi keberanian mengedit. Dulu, kalau kepala sekolah meminta kalimat pembuka surat diubah, saya menolak dalam hati — karena artinya menyentuh empat puluh satu dokumen. Sekarang saya langsung terima: edit satu template, jalankan skrip lagi, selesai. Perubahan jadi murah, dan karena perubahan murah, surat yang dihasilkan pun lebih sering saya perbaiki sampai benar-benar layak dibaca orang tua.

Pola ini ternyata menular. Sertifikat lomba antar kelas, kartu peserta ujian, surat tugas mengawas — semuanya kini lahir dari template dan data, bukan dari salin-tempel. Bank soal dengan parameter acak yang pernah saya tulis di sini dan mail merge ini ternyata satu gagasan yang sama: *tulis yang berulangnya sekali, biarkan yang berubahnya menyusun diri sendiri.*

Bagi rekan guru yang masih menyalin nama satu per satu, saya tidak akan menyuruh beralih hari ini juga. Tapi saya akan bertanya seperti saya bertanya pada diri sendiri di malam itu: dari dokumen yang sedang Anda kerjakan, bagian mana yang sebenarnya berulang? Kalau jawabannya "hampir semuanya," mungkin sudah waktunya diberi lubang dan diisi data.
