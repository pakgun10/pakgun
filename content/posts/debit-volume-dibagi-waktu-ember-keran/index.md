---
weight: 1
title: "Ember 12 Liter Penuh dalam 40 Detik: Debit Itu Volume Dibagi Waktu"
date: 2026-12-30T05:40:00+07:00
draft: false
authors: ["Gunanto"]
description: "Sebuah ember 12 liter yang penuh dalam 40 detik menyimpan satu bilangan penting: debit 0,3 liter per detik, atau 18 liter per menit. Artikel Rabu Pengukuran ini membaca debit sebagai laju — volume dibagi waktu — lalu memakainya untuk menaksir waktu mengisi tandon dan menggabungkan dua keran sekaligus."
featuredImage: "featured-image.webp"
tags: ["Pengukuran", "Debit", "Volume", "Laju Perubahan", "Kelas VII"]
categories: ["Matematika"]

math:
  enable: true
---

"Pak, keran yang ini lebih deras." Kalimat itu gampang diucapkan, tetapi sulit dipertahankan kalau ada yang bertanya balik: lebih deras seberapa? Deras adalah kata sifat, dan matematika selalu gelisah dengan kata sifat yang tidak punya angka. Untungnya, mengukurnya tidak butuh alat mahal. Cukup satu ember yang diketahui isinya dan satu stopwatch di HP. Dari dua benda sederhana itu lahir satu bilangan yang sangat berguna: debit.

<!--more-->

Artikel Rabu ini masuk elemen Pengukuran. Kita akan mengukur aliran air seperti mengukur kecepatan: bukan hanya "berapa banyak", melainkan "berapa banyak per satuan waktu". Di situlah debit tinggal, dan ia adalah contoh paling dekat dari yang disebut laju perubahan.

## Mengukur deras dengan ember dan stopwatch

Bayangkan kegiatan sederhana di halaman sekolah. Sebuah ember berkapasitas 12 liter diletakkan di bawah keran A, keran dibuka penuh, dan stopwatch dijalankan. Ember penuh tepat pada detik ke-40. Dua data kita: volume 12 liter, waktu 40 detik.

Debit didefinisikan sebagai volume yang mengalir dibagi waktu yang dibutuhkan:

$$\text{debit} = \frac{\text{volume}}{\text{waktu}} = \frac{12 \text{ liter}}{40 \text{ detik}} = 0{,}3 \text{ liter/detik}.$$

Baca bilangan itu pelan-pelan: setiap satu detik, ada 0,3 liter air yang lewat. Bukan 0,3 liter dalam sekali aliran, melainkan 0,3 liter *per detik*, terus-menerus selama keran terbuka dengan bukaan yang sama. Kata "per" itulah jantungnya. Debit yang sama bisa juga dibaca dari potongan waktu yang lebih panjang: dalam 10 detik terkumpul $0{,}3 \times 10 = 3$ liter, dalam 20 detik 6 liter, dalam 30 detik 9 liter, dan pada detik ke-40 genap 12 liter — persis isi embernya.

![Lima ember berdampingan menunjukkan isi air dari keran A: 0 liter pada 0 detik, 3 liter pada 10 detik, 6 liter pada 20 detik, 9 liter pada 30 detik, dan penuh 12 liter pada 40 detik](diagram-isi-ember-tiap-10-detik.png)

Perhatikan polanya: volumenya bertambah dengan langkah yang sama besar, 3 liter setiap 10 detik. Pertambahan yang tetap inilah tanda aliran yang stabil, dan nanti pola ini akan tampak sebagai garis lurus pada grafik.

## Satu debit, banyak satuan

Bilangan 0,3 liter/detik itu benar, tetapi belum tentu nyaman dipakai. Kalau kita ingin membayangkan aliran selama semenit, kalikan saja dengan 60:

$$0{,}3 \text{ liter/detik} \times 60 = 18 \text{ liter/menit}.$$

Selama sejam, keran yang sama mengalirkan $18 \times 60 = 1.080$ liter. Tiba-tiba keran kecil di halaman sekolah terdengar tidak kecil lagi. Sebaliknya, kalau satuan liter terasa terlalu besar, ingat bahwa 1 liter sama dengan 1.000 cm³, sehingga debit tadi juga sama dengan $0{,}3 \times 1.000 = 300$ cm³/detik.

Tiga penulisan — 0,3 liter/detik, 18 liter/menit, 300 cm³/detik — menyatakan aliran yang persis sama. Yang berubah hanya kacamatanya. Kesalahan yang paling sering terjadi di kelas bukan pada pembagiannya, melainkan pada satuannya: volume dalam liter dibagi waktu dalam menit menghasilkan liter/menit, dan mencampurnya dengan detik tanpa konversi akan menggeser jawaban 60 kali lipat. Jadi biasakan menulis satuan di setiap langkah, bukan hanya di jawaban akhir.

## Membalik rumus: berapa lama tandon penuh?

Rumus debit punya tiga besaran, dan masing-masing bisa dicari dari dua yang lain. Kalau debit dan waktu diketahui, volume adalah debit dikali waktu. Kalau debit dan volume diketahui, waktu adalah volume dibagi debit.

Contohnya begini. Sebuah tandon air berkapasitas 540 liter akan diisi dari keran A yang debitnya 18 liter/menit. Berapa lama sampai penuh?

$$\text{waktu} = \frac{540 \text{ liter}}{18 \text{ liter/menit}} = 30 \text{ menit}.$$

Satuan liter saling menghapus dan menyisakan menit — tanda yang baik bahwa rumusnya dipakai dengan benar. Sebaliknya, kalau keran dibiarkan mengalir 25 menit, air yang terkumpul adalah $18 \times 25 = 450$ liter. Dua pertanyaan berbeda, satu hubungan yang sama. Inilah gunanya memahami rumus sebagai hubungan, bukan menghafal tiga rumus terpisah.

## Dua keran sekaligus: yang dijumlah debitnya, bukan waktunya

Sekarang bagian yang paling sering menjebak. Di sebelah keran A ada keran B yang lebih kecil. Ember 12 liter yang sama, diisi dari keran B saja, penuh dalam 60 detik. Debit keran B adalah $12 : 60 = 0{,}2$ liter/detik.

Pertanyaannya: kalau kedua keran dibuka bersamaan ke ember yang sama, berapa detik sampai penuh? Godaan pertama adalah merata-ratakan waktunya: $(40 + 60) : 2 = 50$ detik. Itu keliru, dan kekeliruannya mudah terlihat — 50 detik bahkan lebih lama daripada keran A sendirian, padahal menambah keran kedua tidak mungkin membuat pengisian lebih lambat.

Yang benar: yang dijumlahkan adalah debitnya, karena dalam setiap detik kedua keran sama-sama menyumbang air. Debit gabungannya $0{,}3 + 0{,}2 = 0{,}5$ liter/detik, sehingga waktu mengisi ember adalah

$$\text{waktu} = \frac{12}{0{,}5} = 24 \text{ detik}.$$

Lebih cepat dari keran mana pun sendirian, sebagaimana mestinya. Prinsip yang sama berlaku untuk dua selang mengisi kolam, dua pipa menguras bak, bahkan dua orang mengecat dinding: laju-lajunya yang dijumlah, bukan waktunya.

## Debit sebagai kemiringan garis

Kalau volume air yang terkumpul digambar terhadap waktu, setiap keran menjadi satu garis lurus yang berangkat dari titik asal. Keran B yang debitnya 0,2 liter/detik garisnya paling landai, keran A di tengah, dan gabungan keduanya paling curam. Ketiganya memotong garis mendatar 12 liter — ember penuh — berturut-turut pada 60, 40, dan 24 detik.

![Grafik volume air terhadap waktu dengan tiga garis lurus: keran B berdebit 0,2 liter per detik mencapai 12 liter pada 60 detik, keran A berdebit 0,3 liter per detik pada 40 detik, dan dua keran bersama berdebit 0,5 liter per detik pada 24 detik](diagram-volume-waktu-debit.png)

Di sinilah debit bertemu aljabar. Kemiringan atau gradien garis itu adalah perubahan volume dibagi perubahan waktu — persis definisi debit. Jadi ketika nanti siswa bertemu gradien pada grafik garis lurus, mereka sebenarnya sudah pernah memegangnya di tangan, dalam bentuk ember dan stopwatch. Laju perubahan bukan konsep yang jatuh dari langit; ia adalah cara membaca seberapa cepat sesuatu bertambah.

Satu catatan kejujuran pengukuran: angka 40 detik itu hasil bacaan stopwatch manusia, yang refleks menekan tombolnya bisa meleset sekitar sedetik. Kalau waktu sebenarnya 39 detik, debitnya $12 : 39 \approx 0{,}31$ liter/detik; kalau 41 detik, sekitar 0,29 liter/detik. Jadi debit hasil ukur kita lebih jujur ditulis "sekitar 0,3 liter/detik". Mengulang pengukuran dua tiga kali lalu mengambil rata-ratanya adalah cara sederhana membuat angka itu lebih bisa dipercaya.

## Penutup

Debit mengajarkan satu kebiasaan berpikir yang jauh lebih besar daripada soal keran: setiap kali ada sesuatu yang mengalir, bertambah, atau berkurang, tanyakan "berapa per satuan waktu?" Kecepatan adalah jarak per waktu, debit adalah volume per waktu, dan keduanya dibaca dengan cara yang sama. Ember 12 liter dan 40 detik tadi mungkin terlihat sepele, tetapi dari sanalah siswa belajar bahwa kata "deras" bisa — dan sebaiknya — diganti dengan angka yang bisa diperiksa siapa pun.

Besok Kamis kita berpindah ke elemen Geometri. Sampai jumpa, dan selamat mencoba mengukur keran di rumah: ember, stopwatch, lalu bagi.
