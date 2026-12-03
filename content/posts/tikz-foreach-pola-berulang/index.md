---
title: "Perintah Satu Baris yang Menggambar Lima Belas Titik: Mengenalkan Konsep Perulangan lewat TikZ"
date: 2026-12-02T15:30:00+07:00
draft: false
authors: ["Gunanto"]
description: "Satu perintah \\foreach di TikZ bisa menggambar lima belas titik sekaligus — dan justru di situ ada pintu masuk paling jujur untuk mengajarkan konsep perulangan kepada siswa SMP."
featuredImage: "featured-image.png"
tags: ["TikZ", "Perulangan", "Berpikir Komputasional", "Pola Bilangan"]
categories: ["Matematika"]

math:
  enable: true
---

Minggu lalu, waktu menyiapkan soal latihan pola bilangan untuk kelas VIII, saya tersibuk oleh satu hal sepele. Saya butuh gambar segitiga titik — satu titik, lalu dua di bawahnya, lalu tiga, empat, lima. Kalau saya gambar satu per satu dengan perintah `\fill`, saya harus menulis lima belas baris perintah, dengan koordinat yang saya hitung sendiri satu per satu. Tangan saya yang mengetik, tapi jantung saya yang lelah. Lalu saya ingat ada perintah yang sejak awal sebenarnya dibuat untuk pekerjaan begini: `\foreach`. Satu baris, lima belas titik.

![Gambar pendukung: segitiga titik yang digambar satu perintah \foreach](gambar-foreach.png)
*Gambar 1 — Segitiga titik yang dihasilkan dari satu perintah `\foreach` bersarang: lima belas lingkaran, satu baris perintah.*

<!--more-->

## Perulangan yang Sudah Lama Hidup di Kelas

Sebelum bicara kode, saya sadar bahwa murid-murid saya sebenarnya sudah akrab dengan konsep perulangan ini, hanya saja mereka tidak menyebutnya begitu. Ketika mereka menyusun kursi empat baris lima kolom di kelas, mereka tidak memasang dua puluh kursi satu per satu secara acak — mereka berpikir "lima per baris, ulangi empat kali". Ketika mereka menghitung jumlah kaki di gambar katak yang berlipat ganda, mereka berkata "kalau satu punya empat, lalu dua punya delapan, terus begitu". Itu pola berulang. Itu, dalam istilah dunia pemrograman, adalah *loop*.

Masalahnya, konsep ini jarang tampak wujudnya. Ia hanya hidup di angka yang mereka tulis di buku: $1, 3, 5, 7, \dots$ atau $2, 4, 8, 16, \dots$. Angka-angka itu benar secara logika, tapi mereka tidak melihat "ulangan" itu terjadi. Yang mereka lihat adalah barisan hasil, bukan proses berulangnya. Di sinilah TikZ menurut saya menemukan perannya yang paling jujur: perintah `\foreach` memaksa saya menuliskan proses perulangan itu secara harfiah di layar, dan hasilnya langsung tampak sebagai gambar.

## Perintah yang Bicara dengan Siswa

Struktur dasar `\foreach` di TikZ sederhana sekali, dan justru itu gunanya:

```latex
\foreach \x in {1,2,3,4,5} {
  \fill (\x, 0) circle (2pt);
}
```

Baris itu menggambar lima titik di $x = 1, 2, 3, 4, 5$. Yang menarik bukan hasil akhirnya — lima titik itu bisa juga digambar dengan lima baris perintah biasa. Yang menarik adalah *cara berpikir yang dipaksa oleh baris itu*: saya (atau siswa yang memodifikasinya) harus menyebutkan secara eksplisit apa yang berulang, apa yang berubah di setiap pengulangan, dan apa yang tetap. Tiga pertanyaan itu — apa yang berulang, apa yang berubah, apa yang tetap — adalah pertanyaan yang persis sama yang saya lempar ke kelas ketika kita membahas pola bilangan. Perbedaannya, kalau di kelas pertanyaan itu dijawab dengan angka, di TikZ dijawab dengan koordinat.

Ketika saya menunjukkan versi yang lebih "berani" kepada siswa:

```latex
\foreach \k in {0,...,4} {
  \foreach \j in {0,...,\k} {
    \fill ({-4+0.8*\k}, {0.8*\j}) circle (0.16);
  }
}
```

...mereka langsung menangkap sesuatu yang tidak bisa ditangkap dari deret angka $1, 2, 3, 4, 5$ di papan tulis. Mereka melihat bahwa perulangan di dalam (`\j`) "hidup di dalam" perulangan di luar (`\k`). Ketika `\k = 0`, perulangan dalam hanya bekerja sekali. Ketika `\k = 1`, ia bekerja dua kali. Begitu seterusnya. Satu siswa menyebutnya "kayak kotak tangga, tiap anak tangga isinya nambah". Saya tidak bisa mendeskripsikan fenomena itu lebih baik dari kalimat anak itu sendiri.

## Dari TikZ ke Berpikir Komputasional

Ada diskursus yang sering berputar di kalangan guru tentang istilah "berpikir komputasional" — sesuatu yang terdengar berat, seolah-olah itu hanya soal coding, hanya soal bisa membuat aplikasi. Saya mulai melihatnya lebih sederhana: berpikir komputasional adalah kemampuan memecah masalah menjadi bagian yang berulang, yang bisa dijalankan oleh mesin (atau oleh manusia, dengan disiplin yang sama). Dan konsep perulangan adalah salah satu jantungnya.

Dalam kurikulum, konsep ini sebetulnya sudah muncul secara halus di pola bilangan, di barisan dan deret, bahkan di perkalian berulang menjadi perpangkatan. Tapi biasanya ia berhenti di angka. Ketika siswa hanya melihat angka hasil, mereka menghafal rumus $1 + 3 + 5 + \dots + (2n-1) = n^2$ tanpa pernah benar-benar "melihat" bahwa setiap angka ganjil berikutnya adalah satu lapisan tambahan yang disusun di atas lapisan sebelumnya. TikZ memungkinkan saya menyajikan bukan hanya hasil, tapi struktur penyusunnya — dan struktur itu sendiri ditulis dengan perintah yang mencerminkan prosesnya.

Untuk saya pribadi, ini bukan soal mengajarkan coding kepada siswa SMP. Saya tidak khawatir kalau mereka tidak bisa menulis program. Yang saya harapkan lebih sederhana: ketika mereka melihat lima belas titik muncul dari satu baris perintah, mereka mulai menyadari bahwa ada cara berpikir yang menyusun pekerjaan besar dari bagian kecil yang berulang — dan cara berpikir itu berguna tidak hanya di matematika, tapi juga di pekerjaan apa pun yang mereka lakukan nanti.

## Percobaan kecil di kelas

Percobaan yang saya lakukan sederhana: saya tunjukkan gambar segitiga titik di layar, lalu saya tanya, "Kalau saya ganti angka 4 di baris pertama dengan 6, berapa banyak titik yang akan muncul?" Jawaban mereka terbelah. Yang menghitung cepat bilang "dua puluh satu". Yang mengira bahwa angka 4 itu hanya soal jumlah baris bilang "enam". Percakapan kecil itu ternyata membuka diskusi panjang tentang perbedaan antara nilai batas perulangan dan jumlah hasil perulangan — sesuatu yang dalam matematika biasa muncul sebagai soal "berapa banyak suku pada barisan $1, 2, 3, \dots, n$?" yang jawabannya bukan $n$, melainkan sesuatu yang lain.

Saya rasa ini cara yang lebih jujur untuk mengajarkan konsep yang biasanya hanya berhenti di rumus: siswa melihat konsekuensi perubahan satu angka pada gambar nyata, bukan cuma diberi tahu bahwa "kalau $n$ berubah, hasilnya berubah". Ketika gambar langsung bereaksi terhadap perubahan yang mereka usulkan, mereka memegang sesuatu yang bisa mereka uji sendiri.

## Yang Saya Belajar dari Proses Ini

Saya jujur saja: perintah `\foreach` ini bukan sesuatu yang langsung saya pahami sejak pertama kali membaca dokumentasinya. Ada satu waktu saya mencoba menulis perulangan bersarang tanpa kurung kurawal dan hasilnya kacau — gambar yang keluar bukan segitiga, tapi tumpukan titik yang tidak bisa dijelaskan. Saya harus membaca ulang, mengubah sedikit demi sedikit, dan akhirnya menemukan bahwa masalahnya bukan konsepnya, tapi kebiasaan menulis saya yang belum disiplin.

Hal itu justru terasa relevan untuk pekerjaan saya sehari-hari. Guru sering menganggap kesalahan kecil sebagai hal yang memalukan. Padahal dalam belajar konsep perulangan — baik oleh guru maupun siswa — kesalahan kecil adalah cara paling cepat untuk memahami di mana batasnya, di mana ia bekerja, dan di mana ia tidak bekerja. Perulangan yang salah menggambar satu titik lebih banyak daripada yang seharusnya? Itu pertanyaan yang bagus, dan murid yang bertanya itu sedang berpikir.

Kalau ada satu hal yang ingin saya tulis di sini untuk rekan guru lain, mungkin ini: cobalah satu perintah sederhana seperti `\foreach` ini sebelum mencoba hal yang lebih rumit. Tidak perlu langsung membuat diagram lengkap dengan sumbu dan label. Gambar lima titik, ubah jadi tujuh, ubah lagi jadi lima belas, dan perhatikan apa yang terjadi pada baris perintah dan pada gambar. Konsep perulangan itu akan terasa lebih nyata daripada apa pun yang bisa saya jelaskan dengan definisi di papan tulis.

Dan di titik itu, saya mulai percaya bahwa TikZ tidak hanya alat untuk menggambar soal yang rapi. Ia bisa menjadi kaca di mana proses berpikir itu sendiri terlihat — satu perintah, lima belas titik, dan satu cara berpikir yang, mudah-mudahan, ikut terbawa pulang oleh siswa.

> 📎 **Berkas TikZ lengkap:** [tikz-foreach-pola-berulang.tex](tex/tikz-foreach-pola-berulang.tex) — siap kompilasi (butuh paket `tikz` dan `xcolor`).
