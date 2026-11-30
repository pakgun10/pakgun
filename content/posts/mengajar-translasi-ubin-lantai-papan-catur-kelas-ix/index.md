---
weight: 1
title: "Bergeser Tanpa Berubah: Mengajar Translasi dari Ubin Lantai dan Papan Catur untuk Kelas IX"
date: 2026-12-01T00:01:00+07:00
draft: false
authors: ["Gunanto"]
description: "Translasi sering dihafal sebagai 'pergeseran' tetapi gagal dipraktikkan: di tulisan ini saya membagikan cara mengajarkannya dari ubin lantai dan papan catur, lengkap dengan vektor geser, contoh hitung, dan dua kesalahan yang paling sering muncul."
featuredImage: "featured-image.webp"

tags: ["Translasi", "Transformasi", "Kelas IX", "Ide Mengajar"]
categories: ["Matematika"]

math:
  enable: true
---

Di kelas IX, setiap kali saya sampai di bab transformasi, ada satu momen yang hampir selalu terulang. Saya menulis di papan tulis: "Translasi adalah pergeseran." Anak-anak mengangguk. Lalu saya menggambar sebuah segitiga, saya minta mereka menggesernya tiga satuan ke kanan, dan hasilnya berantakan: ada yang segitiganya terbalik, ada yang membesar, ada yang hanya satu titik sudutnya yang pindah. Mereka hafal katanya — pergeseran — tetapi belum merasakan apa artinya bergeser. Tahun ini saya mengubah urutannya: rumusnya saya simpan dulu, dan pelajarannya saya mulai dari lantai kelas.

<!--more-->

## Mulai dari lantai, bukan dari rumus

Lantai kelas saya berubin kotak-kotak dengan pola yang sama berulang. Saya meminta anak-anak memperhatikan satu ubin, lalu ubin di sebelahnya. Bentuknya sama persis, ukurannya sama, warnanya sama — yang berbeda hanya tempatnya. Lalu saya meminta satu murid berdiri di satu ubin, kemudian melangkah dua ubin ke kanan dan satu ubin ke depan. Saya bertanya, "Apakah badanmu membesar? Apakah kamu terbalik?" Mereka tertawa. Tidak. Badannya tetap, hanya posisinya yang berpindah. Itulah translasi: benda yang sama, di tempat yang baru.

Setelah itu saya mengambil papan catur kecil dari laci meja. Benteng saya geser dari a1 ke a4: bergerak lurus, tidak berputar, tidak berubah. "Kalau bendanya berubah bentuk atau terbalik, itu bukan translasi lagi," kata saya. Anak-anak langsung mengerti bedanya dengan pencerminan yang sudah kami pelajari minggu sebelumnya: bayangan di cermin itu terbalik kiri-kanannya, sedangkan ubin yang bergeser tidak terbalik sama sekali. Dua benda yang berbeda cara bergeraknya itu kini punya nama yang berbeda di kepala mereka.

## Vektor itu perintah geser, bukan nama tempat

Baru setelah itu saya menuliskan perintah gesernya. Saya bilang, vektor itu seperti perintah untuk kurir: "tiga langkah ke kanan, dua langkah ke bawah." Perintah itu saya tulis sebagai pasangan bilangan $(3, -2)$. Bilangan pertama mengatur arah kiri-kanan, bilangan kedua mengatur arah atas-bawah. Tanda minus di sini bukan utang dan bukan pengurangan biasa — minus berarti "ke arah yang berlawanan": ke kiri untuk bilangan pertama, ke bawah untuk bilangan kedua.

Contoh pertama saya kerjakan bersama mereka. Titik $A(2, 3)$ digeser oleh vektor $(3, -2)$. Artinya $x$-nya bertambah 3 dan $y$-nya berkurang 2, sehingga bayangannya adalah $A'(5, 1)$. Saya menuliskan perhitungannya pelan-pelan di papan: $2 + 3 = 5$ dan $3 - 2 = 1$. Lalu contoh kedua saya serahkan kepada mereka: titik $B(-1, 4)$ digeser oleh vektor $(-2, 3)$. Sebagian besar menjawab benar: $B'(-3, 7)$, karena $-1 - 2 = -3$ dan $4 + 3 = 7$. Dari dua contoh itu kami merumuskan bersama aturan umumnya: titik $(x, y)$ yang digeser oleh vektor $(a, b)$ menjadi $(x + a, y + b)$. Rumus itu tidak saya berikan di awal — mereka yang menemukannya, jadi mereka yang mengingatnya.

## Satu bangun, geser semua titiknya

Titik tunggal itu mudah; bangun yang membuat mereka kerepotan. Saya menggambar segitiga $P(1, 1)$, $Q(4, 1)$, dan $R(2, 4)$, lalu meminta mereka menggesernya dengan vektor $(2, -1)$. Kuncinya saya tekankan tiga kali: geser ketiga titiknya, satu per satu, baru hubungkan lagi. Hasilnya $P'(3, 0)$, $Q'(6, 0)$, dan $R'(4, 3)$. Ada yang protes, "Pak, segitiganya kok bentuknya sama persis?" Justru itu yang saya tunggu. Saya minta mereka mengukur: sisi $PQ$ panjangnya 3 satuan, sisi $P'Q'$ juga 3 satuan. Translasi mempertahankan bentuk dan ukuran — bangun dan bayangannya kongruen. Kalau hasil geseranmu berubah bentuk, berarti ada titik yang salah dihitung, dan itu bisa diperiksa sendiri.

Kegiatan penutupnya sederhana. Di kertas berpetak, setiap anak menggambar satu bangun bebas — ada yang menggambar segitiga, ada yang menggambar huruf L — lalu menukar kertasnya dengan teman sebangku. Temannya harus menggeser bangun itu sesuai vektor yang ditulis di bawah kertas, misalnya $(-3, 2)$, dan pemiliknya memeriksa hasilnya. Kelas menjadi ramai karena setiap pasang punya bangun dan vektor yang berbeda, tetapi aturannya sama untuk semua. Sepuluh menit kemudian, hampir semua sudah bisa menjelaskan dengan kata-katanya sendiri mengapa bayangan hasil translasi tidak pernah berubah bentuk.

## Dua kesalahan yang paling sering muncul

Kesalahan pertama adalah tertukar tanda. "Geser dua ke kiri" ditulis $(2, \dots)$ — padahal ke kiri berarti $x$ berkurang, jadi harus $(-2, \dots)$. Saya mengatasinya dengan satu kebiasaan kecil: sebelum menulis angka, ucapkan dulu arahnya. "Kiri, berarti kurang." "Bawah, berarti kurang." Baru setelah itu tulis bilangannya. Kebiasaan mengucapkan arah ini terlihat sepele, tetapi jumlah kesalahan tanda di ulangan berikutnya turun drastis.

Kesalahan kedua adalah hanya menggeser satu titik lalu menggambar ulang bangunnya dengan perkiraan. Hasilnya segitiga yang miring ke mana-mana. Obatnya juga sederhana: geser semua titik sudutnya, lalu hubungkan titik-titik bayangan itu dengan penggaris. Kalau ragu, ukur satu sisi bayangan dan bandingkan dengan sisi aslinya — kalau panjangnya sama, hampir pasti benar. Dua kebiasaan ini saya tulis di papan dan saya biarkan di sana sampai bab transformasi selesai.

Besok, kalau Anda mengajar translasi, cobalah mulai dari lantai kelas Anda sendiri. Minta satu murid melangkah dua ubin ke kanan, lalu tanyakan apa yang berubah dari dirinya. Jawabannya — tidak ada, kecuali tempatnya — adalah seluruh isi bab ini. Rumus $(x + a, y + b)$ itu penting, tetapi ia hanya menjadi berarti setelah anak-anak merasakan sendiri bahwa bergeser itu bukan berubah, melainkan berpindah.
