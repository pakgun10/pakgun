---
weight: 1
title: "Berputar Tanpa Berubah Bentuk: Mengajar Rotasi dari Jarum Jam dan Pintu Kelas untuk Kelas IX"
date: 2026-12-01T16:01:00+07:00
draft: false
authors: ["Gunanto"]
description: "Rotasi sering dihafal sebagai 'perputaran' tetapi gagal dipraktikkan karena pusat dan arahnya tertinggal: di tulisan ini saya membagikan cara mengajarkannya dari jarum jam dinding dan pintu kelas, lengkap dengan aturan bayangan, contoh hitung, dan dua kesalahan yang paling sering muncul."
featuredImage: "featured-image.webp"

tags: ["Rotasi", "Transformasi", "Kelas IX", "Ide Mengajar"]
categories: ["Matematika"]

math:
  enable: true
---

Di kelas IX, bab transformasi saya ajarkan berurutan: translasi dulu, pencerminan sesudahnya, rotasi paling akhir. Alasannya sederhana — rotasi paling sering membuat anak-anak ragu. Ketika saya menulis "rotasi adalah perputaran" di papan tulis, mereka mengangguk seperti biasa. Tetapi begitu saya meminta mereka memutar sebuah titik sebesar $90^\circ$, muncul tiga pertanyaan yang sama setiap tahun: "Diputar berapa derajat, Pak? Ke arah mana? Pusatnya di mana?" Tiga pertanyaan itu justru menunjukkan bahwa mereka sudah merasakan inti persoalannya. Tahun ini saya mengubah urutannya: rumusnya saya simpan dulu, dan pelajarannya saya mulai dari jam dinding kelas.

<!--more-->

## Mulai dari jam dinding, bukan dari rumus

Jam dinding di kelas saya itu hadiah dari alumni, dan jarumnya besar sehingga terlihat dari bangku paling belakang. Saya meminta anak-anak memperhatikan jarum menitnya. Dari angka 12 ke angka 3, jarum itu menempuh seperempat putaran — dan seperempat putaran penuh adalah $90^\circ$. Dari angka 12 ke angka 6, jarum menempuh setengah putaran, $180^\circ$. Dari angka 12 ke angka 9, jarum menempuh tiga perempat putaran, $270^\circ$ — atau, kalau diputar ke arah sebaliknya, hanya $90^\circ$. Di titik inilah mereka mengerti: rotasi tidak bisa disebut tanpa arah — searah dan berlawanan arah jarum jam adalah dua perintah berbeda, meski sudutnya sama.

Satu hitungan membuat mereka terkejut. Panjang jarum menit jam itu 10 cm. Dalam 15 menit, ujung jarum menempuh seperempat keliling lingkaran berjari-jari 10 cm, yaitu $\frac{1}{4} \times 2\pi \times 10 = 5\pi \approx 15{,}7$ cm. "Jadi ujung jarum itu berjalan hampir 16 cm dalam seperempat jam, padahal jamnya diam di dinding," kata seorang murid. Tepat: titiknya berpindah, tetapi jaraknya ke pusat tidak pernah berubah.

## Pintu kelas adalah rotasi yang bisa disentuh

Setelah jam, giliran pintu kelas. Saya meminta seorang murid membuka pintu perlahan dari posisi tertutup sampai tegak lurus dengan dinding. "Apa yang tidak berubah selama pintu bergerak?" tanya saya. Setelah beberapa jawaban yang meleset, seorang murid menjawab, "Engselnya, Pak. Engselnya diam." Itulah pusat rotasi — titik yang tetap di tempatnya sementara semua titik lain berputar mengelilinginya.

Lebar pintu kelas saya 90 cm, dan ketika dibuka $90^\circ$, ujung pintu menempuh busur seperempat lingkaran berjari-jari 90 cm, yaitu $\frac{1}{4} \times 2\pi \times 90 = 45\pi \approx 141{,}4$ cm. Titik di tengah pintu, 45 cm dari engsel, hanya menempuh setengahnya, sekitar 70,7 cm. Makin jauh dari engsel, makin panjang busurnya — tetapi jarak setiap titik ke engsel selalu tetap. Dari pintu itu kami merumuskan sifat rotasi: jarak titik ke pusat tidak berubah, jadi bentuk dan ukuran bangun pun tetap. Bangun dan bayangannya kongruen, sama seperti pada translasi — hanya gerakannya memutar, bukan menggeser.

## Tiga hal yang harus disebut sebelum menghitung

Baru setelah jam dan pintu itu saya menulis aturan di papan. Saya bilang, sebelum menghitung, tiga hal wajib disebut dulu: pusatnya di mana, sudutnya berapa, dan arahnya ke mana. Tanpa ketiganya, perintah "putar $90^\circ$" belum lengkap — seperti perintah "berjalan 5 langkah" tanpa menyebut arah.

Untuk pusat rotasi di titik asal $O(0, 0)$, kami menurunkan tiga aturan bersama-sama dengan kertas berpetak. Titik $(x, y)$ yang diputar $90^\circ$ searah jarum jam menjadi $(y, -x)$; diputar $90^\circ$ berlawanan arah jarum jam menjadi $(-y, x)$; dan diputar $180^\circ$ menjadi $(-x, -y)$ — yang terakhir ini sama ke arah mana pun, karena setengah putaran bertemu di tempat yang sama dari kedua sisi.

Contoh pertama saya kerjakan bersama mereka. Titik $A(2, 3)$ diputar $90^\circ$ searah jarum jam terhadap titik asal. Menurut aturan, bayangannya adalah $A'(3, -2)$, karena $x$ dan $y$-nya bertukar tempat lalu tanda $y$ yang baru dibalik. Contoh kedua saya serahkan kepada mereka: titik $B(-1, 2)$ diputar $90^\circ$ berlawanan arah jarum jam. Sebagian besar menjawab benar: $B'(-2, -1)$, karena $-y$ menjadi $-2$ dan $x$ menjadi $-1$. Lalu satu contoh $180^\circ$: titik $C(3, 1)$ diputar setengah putaran menjadi $C'(-3, -1)$ — kedua tandanya berbalik, dan tidak ada yang perlu ditukar.

Kemudian satu bangun utuh. Saya menggambar segitiga $P(1, 1)$, $Q(4, 1)$, dan $R(1, 3)$, lalu meminta mereka memutarnya $90^\circ$ searah jarum jam terhadap titik asal. Kuncinya sama seperti pada translasi: putar ketiga titiknya, satu per satu, baru hubungkan lagi. Hasilnya $P'(1, -1)$, $Q'(1, -4)$, dan $R'(3, -1)$. Ada yang protes, "Pak, segitiganya kok bentuknya sama persis, cuma miring?" Justru itu yang saya tunggu: sisi $PQ$ panjangnya 3 satuan, sisi $P'Q'$ juga 3 satuan. Kalau hasil putaranmu berubah bentuk, ada titik yang salah dihitung — dan itu bisa diperiksa sendiri.

Kegiatan penutupnya memakai jarum pentul: di kertas berpetak, setiap anak menggambar satu bangun bebas, menancapkan jarum di titik asal sebagai pusat rotasi, lalu memutar kertasnya mengelilingi jarum itu dan menjiplak bayangannya. Pusat rotasi menjadi sesuatu yang bisa dipegang — bukan lagi sekadar huruf $O$ di papan tulis.

## Dua kesalahan yang paling sering muncul

Kesalahan pertama adalah lupa pusat rotasi. Anak-anak menghafal aturan $(x, y)$ menjadi $(y, -x)$ lalu memakainya untuk semua soal, padahal aturan itu hanya berlaku bila pusatnya titik asal. Saya menunjukkan bedanya dengan satu titik yang sama: titik $D(4, 2)$ diputar $90^\circ$ searah jarum jam terhadap titik asal menjadi $(2, -4)$; tetapi bila pusatnya titik $(1, 1)$, hasilnya $(2, -2)$. Sudut sama, arah sama, titik sama — hanya pusatnya berbeda, hasilnya pun berbeda. Sejak itu mereka saya biasakan menulis dulu di pinggir kertas: "Pusat: ..." — satu baris kecil yang menyelamatkan banyak jawaban.

Kesalahan kedua adalah tertukar arah. $90^\circ$ searah jarum jam dan $90^\circ$ berlawanan arah jarum jam menghasilkan bayangan yang berbeda, dan keduanya sama-sama "benar" kalau soalnya tidak dibaca sampai habis. Titik $A(2, 3)$ yang tadi: diputar searah jarum jam menjadi $(3, -2)$, diputar berlawanan arah menjadi $(-3, 2)$. Saya meminta mereka mengingat jam dinding: jarum jam tidak pernah berjalan mundur, jadi "searah jarum jam" adalah arah yang mereka lihat setiap hari. Begitu arahnya dibayangkan sebagai jarum jam yang nyata, kesalahan ini jauh berkurang.

Rotasi menutup bab transformasi di kelas saya dengan rapi: translasi menggeser, pencerminan membalik, rotasi memutar — tiga gerakan yang berbeda, tetapi ketiganya menjaga bentuk dan ukuran. Besok, ketika mereka melihat pintu kelas terbuka atau jarum jam bergerak, saya berharap ada satu di antara mereka yang tersenyum sendiri dan berpikir, "Itu rotasi — pusatnya di engsel, sudutnya sembilan puluh derajat." Kalau itu terjadi, pelajarannya sudah sampai lebih jauh daripada sekadar rumus di papan tulis.
