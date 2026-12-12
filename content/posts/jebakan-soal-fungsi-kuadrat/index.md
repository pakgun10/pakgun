---
title: "Empat Jebakan yang Saya Sematkan Sendiri di Soal Fungsi Kuadrat"
date: 2026-12-03T16:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Soal fungsi kuadrat yang terlalu 'baik' tidak menguji apa-apa. Pengalaman saya merancang pengecoh yang jujur untuk mengungkap miskonsepsi titik puncak, sumbu simetri, dan akar persamaan."
featuredImage: "featured-image.png"
tags: ["fungsi kuadrat", "asesmen", "pengecoh", "miskonsepsi"]
categories: ["Pembelajaran Matematika"]
math:
  enable: true
---

Ada satu momen yang tidak pernah saya lupakan dari ulangan fungsi kuadrat tahun lalu. Saya memberikan soal yang menurut saya sudah bagus: grafik parabola digambar rapi, puncaknya jelas, pertanyaannya lugas. Hasilnya? Hampir seluruh kelas menjawab benar. Saya sempat merasa gembira — sampai saya sadar bahwa soal itu sebenarnya tidak menguji apa-apa. Semua informasi sudah saya taruh di permukaan. Siswa tinggal membaca gambar, menyalin angka, dan beres.

Soal yang terlalu "baik" itu sama seperti pintu yang tidak dikunci: semua orang bisa lewat, tapi tidak ada yang benar-benar diuji apakah dia bisa membuka kunci. Sejak saat itu, saya mulai belajar merancang soal fungsi kuadrat yang berbeda — soal dengan jebakan yang sengaja saya sematkan. Bukan jebakan untuk menjatuhkan siswa, melainkan pengecoh yang jujur: pilihan salah yang hanya dipilih oleh siswa yang membawa miskonsepsi tertentu. Kalau pengecoh itu berbunyi "pak", saya tahu persis di mana pemahaman anak itu retak.

<!--more-->

## Jebakan pertama: puncak bukan di antara akar

Miskonsepsi yang paling sering saya temui soal fungsi kuadrat $f(x) = ax^2 + bx + c$ adalah anggapan bahwa absis titik puncak "kira-kira di tengah-tengah saja", tanpa peduli rumusnya. Siswa menghitung $\frac{b}{2a}$ dengan tergesa-gesa, dan kalau pembaginya tidak bulat, mereka membulatkan seenaknya.

Jadi di salah satu versi soal, saya sengaja memilih koefisien yang membuat absis puncaknya pecahan: $f(x) = 2x^2 - 6x + 5$. Puncaknya ada di $x = \frac{6}{4} = 1{,}5$ — bukan bilangan bulat. Pengecoh yang saya pasang: "1" dan "2". Dua-duanya bilangan bulat yang "dekat", dan siswa yang tidak percaya diri dengan pecahan akan lompat ke salah satunya. Yang menjawab 1,5 adalah siswa yang benar-benar menyelesaikan $-\frac{b}{2a}$ sampai tuntas.

Yang menarik, tahun lalu ada siswa saya yang menjawab 2, lalu saat kita bahas bersama dia berkata, "Pak, saya pikir puncaknya pasti di bilangan bulat, karena semua grafik di buku puncaknya begitu." Saya diam sebentar. Dia benar — di buku paket, hampir semua contoh sengaja memilih angka yang cantik. Jebakan kecil di soal saya justru membuka percakapan tentang itu.

![Pencarian titik puncak pada parabola f(x) = 2x² - 6x + 5, dengan puncak di x = 1,5](puncak-parabola.png)

*Gambar di atas saya buat untuk membahas soal itu di kelas: parabola dengan puncak di $(1{,}5;\,-0{,}5)$, persis di tengah dua akar yang tidak pernah menyentuh sumbu x.*

## Jebakan kedua: membedakan nilai puncak dari absis puncak

Jebakan kedua ini lebih halus dan hasilnya selalu mengejutkan saya. Soalnya begini: diketahui fungsi, ditanya **nilai minimum** fungsi tersebut. Pengecoh yang saya pasang adalah absis puncaknya sendiri.

Contoh konkret: $f(x) = x^2 - 4x + 3$. Absis puncaknya $x = 2$, nilai puncaknya $f(2) = -1$. Pilihan jawaban saya: A. $-1$ (benar), B. $2$ (absis puncak), C. $3$ (konstanta), D. $-4$ (koefisien $b$).

Tahun ini, dari 32 siswa, enam orang memilih B. Enam anak itu bukan anak yang tidak belajar — mereka ingat rumus puncak, menghitung $-\frac{b}{2a}$ dengan benar, lalu berhenti di situ. Mereka tidak menyambungkan langkah terakhir: memasukkan nilai itu kembali ke fungsi. Ini miskonsepsi prosedural yang klasik: menghafal "rumus titik puncak" sebagai satu jawaban tunggal, padahal titik puncak itu sepasang koordinat dan soal bisa menanyakan salah satu komponennya.

Karena pengecohnya dirancang begini, pembahasan di kelas jadi sangat spesifik. Saya tidak perlu mengulang seluruh materi; saya cukup bertanya, "Yang memilih 2, boleh saya tanya: dua itu letaknya di mana, atau nilainya berapa?" Diskusinya langsung menyasar retaknya.

## Jebakan ketiga: sumbu simetri yang dibaca dari gambar secara asal

Jebakan ketiga saya pasang lewat gambar. Saya gambar parabola tanpa garis bantu sumbu simetri, dan siswa harus menentukan persamaan sumbu simetrinya. Pengecohnya: persamaan garis yang melewati titik potong sumbu y — misalnya $x = 3$ padahal parabola memotong sumbu y di $(0; 3)$.

Siswa yang membaca grafik dengan buru-buru akan mengira "garis yang menonjol di gambar" adalah sumbu simetri. Siswa yang paham akan mencari titik tengah antara dua titik potong sumbu x, atau mengingat bahwa sumbu simetri selalu melewati puncak. Perbedaan kedua cara berpikir itu tidak akan terlihat kalau soalnya hanya "tentukan sumbu simetri dari $f(x) = x^2 - 6x$" — tanpa gambar, semua orang pakai rumus dan tidak ada yang salah baca.

## Jebakan keempat: akar yang tidak ada

Ini jebakan favorit saya. Soalnya: "Grafik fungsi $f(x) = 2x^2 - 6x + 5$ tidak memotong sumbu x. Pertidaksamaan manakah yang benar?" atau versi pilihan gandanya: nilai diskriminannya.

Banyak siswa menghafal "diskriminan positif artinya dua akar" tanpa pernah benar-benar menghubungkannya dengan bentuk grafik. Ketika saya menanyakan fungsi dengan $D < 0$, pengecoh yang saya pasang adalah "dua titik potong sumbu x" — dipilih oleh siswa yang hafal rumus diskriminan tapi tidak pernah membayangkan parabola yang melayang di atas sumbu x. Sekali lagi, retaknya bisa dipetakan: anak yang memilih pengecoh ini tahu rumusnya, tapi peta gambarnya belum terbentuk.

![Hubungan nilai diskriminan dengan posisi parabola terhadap sumbu x](diskriminan-parabola.png)

*Gambar kedua ini yang paling sering saya pakai: tiga parabola dengan $D > 0$, $D = 0$, dan $D < 0$. Sumbu x digambar sebagai garis yang "dilewati", "disentuh", atau "tidak pernah dicapai" — tiga keadaan yang di kelas sering menjadi titik paling banyak tanya.*

## Apa yang saya pelajari dari jebakan-jebakan ini

Ada satu prinsip yang sekarang saya pegang: pengecoh yang baik bukan jawaban yang diacak-acak, melainkan jawaban yang *akan dipilih seseorang dengan alasan yang bisa dijelaskan*. Setiap pengecoh di soal fungsi kuadrat saya sekarang punya "alamat miskonsepsi" — saya bahkan menuliskannya di lembar kunci, di samping huruf jawabannya. Kalau suatu hari saya lupa kenapa opsi C ada di situ, catatan itu yang mengingatkan.

Prinsip kedua: jebakan harus jujur. Saya tidak pernah menulis soal yang sengaja mengelabui — tidak ada kalimat yang bermakna ganda demi menjebak, tidak ada data yang sengaja dikaburkan. Jebakan saya semata-mata datang dari koefisien yang tidak cantik, dari pertanyaan yang menanyakan komponen yang tepat, dan dari gambar yang tidak memberikan garis bantu gratis. Anak yang paham tidak akan tertipu; anak yang hafal setengah jalan akan tertipu — dan justru itu informasi yang saya butuhkan.

Prinsip ketiga, yang paling penting: jebakan itu bukan akhir, melainkan pintu masuk pembahasan. Setelah ulangan, saya selalu menampilkan distribusi jawaban per pilihan. Bukan untuk menyebut nama, tapi untuk bertanya, "Ada yang mau membela jawaban C?" Anak yang memilih C biasanya malah paling semangat menjelaskan kenapa dia memilihnya — dan justru dari penjelasan itu, miskonsepsinya terlihat jelas di depan seluruh kelas, bukan hanya di lembar koreksi saya.

Rencana berikutnya, saya ingin meminta siswa membuat pengecoh mereka sendiri: "Buat satu pilihan salah yang akan dipilih temanmu yang belum paham, dan tulis kenapa dia akan memilihnya." Menurut saya, tidak ada latihan memahami miskonsepsi yang lebih dalam daripada memaksa diri sendiri merancangnya. Dan kalau itu berhasil, mungkin ulangan berikutnya pengecohnya karya anak-anak — dan saya tinggal memeriksa apakah jebakan mereka jujur.
