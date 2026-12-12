---
title: "Memangkas Kata yang Menghalangi: Saya Suruh AI Menyederhanakan Teks Soal untuk Anak yang Berat Membacanya"
date: 2026-12-09T19:30:00+07:00
draft: false
authors: ["Gunanto"]
description: "Soal matematika yang bagus bisa gagal dinilai karena siswa tidak menangkap arti kalimatnya. Pengalaman saya meminta AI menyederhanakan bahasa soal tanpa mengubah matematikanya."
featuredImage: "featured-image.png"
tags:
  - AI
  - literasi
  - soal cerita
  - asesmen
categories:
  - AI dalam Pendidikan
math:
  enable: true
---

Ada satu momen yang entah sudah berapa kali saya alami, tapi tetap saja perih setiap kali terjadi. Ulangan dikoreksi, dan saya menemukan lembar jawaban Dina (bukan nama sebenarnya) kosong di nomor soal cerita. Padahal, ketika saya duduk di sampingnya dan membacakan soal itu pelan-pelan, dia bisa mengerjakannya. Jawabannya benar, langkahnya rapi. Soalnya bukan matematika. Soalnya adalah kalimatnya.

Soal di lembar itu kira-kira berbunyi begini: "Sebuah pedagang keliling memperoleh keuntungan sebesar Rp15.000 dari penjualan tiga dus mie instan yang masing-masing berisi lima bungkus. Jika harga jual gabungan seluruh bungkus mie tersebut adalah Rp90.000, berapakah harga beli satu bungkus mie?"

Kalimat itu, menurut saya waktu menulisnya, sudah bagus. Kontekstual, ada data yang tidak semuanya langsung dipakai, ada langkah berjenjang. Tapi untuk Dina, kalimat itu seperti jurang. "Keuntungan gabungan", "masing-masing berisi", "harga beli" — semua istilah itu harus diurai dulu sebelum sampai ke hitungan. Dina berhenti diurai di kata kedua.

<!--more-->

## Kondisi yang Sudah Lama Saya Melihat, Tapi Baru Saya Seriusi

Di kelas saya, ada beberapa siswa yang kemampuan membacanya tertinggal jauh dari kemampuan berhitungnya. Mereka bisa menghitung cepat, malah ada yang pandai bilangan bulat sampai mengerjakan mental. Tapi begitu soal ditulis dalam dua kalimat panjang, mereka berhenti. Bukan malas. Mereka benar-benar tidak menangkap makna kalimatnya.

Akibatnya apa? Nilai mereka tidak menggambarkan kemampuan matematika mereka. Ulangan yang seharusnya mengukur "dapatkah menyelesaikan masalah dengan operasi campuran" malah ikut mengukur "seberapa lancar membaca kalimat panjang". Dua hal yang berbeda. Dan sebagai guru, kalau saya biarkan begitu saja, data penilaian saya jujur? Tidak sepenuhnya jujur.

Selama ini strategi saya manual: duduk bersama siswa tersebut, membacakan soal, mengganti kata sulit di tempat. Efektif, tapi tidak scalable. Dengan tiga kelas paralel dan masing-masing ada dua sampai tiga anak dengan kebutuhan serupa, saya tidak bisa membacakan setiap soal untuk setiap anak di setiap ulangan.

## Mencoba Meminta Bantuan AI — dengan Aturan yang Ketat

Di titik itu saya mulai bereksperimen. Saya punya asisten AI yang sudah saya pakai untuk hal-hal lain: menyusun variasi soal, menulis umpan balik, merapikan catatan jurnal. Kali ini tugasknya berbeda: **sederhanakan bahasa soal, tanpa mengubah matematikanya sama sekali.**

Yang penting justru di kata "tanpa mengubah". Karena kalau AI ikut mempermudah angkanya, atau menghilangkan langkah berpikirnya, maka soal itu jadi soal yang berbeda — dan penilaian saya kembali tidak jujur, hanya sekarang dalam arah sebaliknya: terlalu mudah.

Jadi saya menetapkan aturan yang saya tempel di setiap prompt:

1. **Angka, besaran, dan struktur penyelesaian harus persis sama.** Jika soal asli butuh tiga langkah, versi sederhananya juga butuh tiga langkah.
2. **Yang boleh berubah hanya bahasa:** kalimat panjang dipecah jadi kalimat pendek, istilah asing diganti padanan sehari-hari, informasi disusun ulang agar tidak tersembunyi di tengah kalimat.
3. **Distraktor tidak boleh hilang.** Kalau soal sengaja menyediakan data yang tidak perlu (untuk menguji apakah siswa bisa memilih), data itu tetap ada.

Contoh hasil untuk soal pedagang mie tadi, versi sederhananya menjadi:

"Seorang pedagang menjual mie instan. Ia menjual 3 dus. Setiap dus berisi 5 bungkus mie. Semua mie itu terjual seharga Rp90.000. Setelah dihitung, keuntungan pedagang itu Rp15.000. Pertanyaan: berapa harga beli 1 bungkus mie?"

Matematikanya identik: $90.000 - 15.000 = 75.000$ total harga beli, dibagi $3 \times 5 = 15$ bungkus, jadi $75.000 \div 15 = 5.000$ per bungkus. Tapi kalimatnya sekarang bertingkat pendek, satu informasi per kalimat, dan pertanyaan berdiri sendiri.

![](ilustrasi-perbandingan.png)
*Soal yang sama, dua wajah: struktur penyelesaian tetap, hanya bahasanya yang ditata ulang.*

## Hasil di Kelas: Kecil tapi Nyata

Ulangan berikutnya saya siapkan dua versi lembar: versi biasa dan versi bahasa sederhana. Saya tidak mengecek nilai yang satu lebih tinggi biar adil — yang saya bandingkan adalah *siapa yang akhirnya berhasil menyelesaikan langkah matematikanya*.

Dina, dengan lembar versi sederhana, menyelesaikan empat dari lima soal cerita. Dengan versi biasa pada ulangan sebelumnya, dia tidak menyelesaikan satu pun sampai akhir. Empat dari lima itu bukan bukti AI ajaib. Itu bukti bahwa selama ini penghalang utamanya bukan matematika, melainkan bahasa. Begitu penghalang itu dipangkas, kemampuan matematikanya yang sebenarnya muncul.

Ada juga temuan yang tidak saya duga. Satu siswa lain, yang biasanya lancar membaca, justru bilang versi sederhana "lebih enak dibaca". Dia tidak butuh lembar itu, tapi dia paham kenapa temannya butuh. Momen kecil ini berubah jadi diskusi kelas lima menit tentang bahwa orang bisa pandai di satu hal dan berat di hal lain — dan itu normal.

## Yang Tetap Jadi Tugas Guru

Saya tidak mau berhenti di "AI sudah menyederhanakan, beres". Ada tiga hal yang tetap saya kerjakan sendiri, dan menurut saya di situlah letak guru:

**Memeriksa setiap versi sebelum dicetak.** AI kadang menyederhanakan berlebihan — entah bagaimana, di salah satu soal ia mengganti "keuntungan" dengan "uang sisa", padahal keduanya tidak selalu sama. Itu perubahan matematika yang menyelundup lewat pintu bahasa. Saya kembalikan. Kalimat demi kalimat saya bandingkan dengan soal asli, memastikan yang berubah hanya kulitnya, bukan isinya.

**Menjaga soal tetap menantang bagi yang tidak butuh versi sederhana.** Versi sederhana bukan untuk semua orang. Siswa yang lancar membaca tetap menerima soal dengan bahasa yang menuntut — bagian dari belajar matematika memang membaca soal yang tidak selalu ramah.

**Terus mendorong kemampuan membaca mereka.** Lembar sederhana itu perancah, bukan tujuan akhir. Perlahan saya campur: dua soal sederhana, satu soal versi biasa, lalu nanti tinggal satu lembar biasa dengan bantuan pembacaan bersama. Tujuannya bukan Dina selamanya butuh lembar khusus, tapi Dina akhirnya bisa membaca lembar biasa.

## Penutup: Soal yang Jujur Mengukur Matematika

Dulu saya menganggap soal cerita yang berbahasa bagus sudah otomatis soal yang baik. Sekarang saya pikir lagi: soal yang baik adalah soal yang mengukur apa yang memang ingin saya ukur. Kalau tujuannya mengukur matematika, maka bahasa yang terlalu berat adalah noise — derau yang merusak hasil pengukuran.

AI, dalam pengalaman saya, tidak menggantikan pekerjaan menyusun soal. Ia mengambil satu pekerjaan yang melelahkan dan berulang: menulis ulang kalimat yang sama dengan kata-kata yang lebih ringan, tanpa menyentuh jeroannya. Pekerjaan yang paling penting — memutuskan apa yang diukur, memeriksa bahwa maknanya tidak bergeser, dan memutuskan kapan perancah boleh dilepas — tetap milik guru.

Dan Dina? Minggu lalu dia berhenti di tengah soal, mengangkat tangan, dan bertanya, "Pak, kalimat ini maksudnya yang mana dulu — dia beli dulu atau jual dulu?" Itu pertanyaan matematika. Dari dia, soal cerita pertama kali terasa seperti miliknya sendiri.
