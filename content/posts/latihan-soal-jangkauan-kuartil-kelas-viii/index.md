---
weight: 1
title: "Berapa Lebar Sebaran Datanya? Latihan Soal Jangkauan dan Kuartil untuk Kelas VIII"
date: 2026-12-11T00:01:00+07:00
draft: false
authors: ["Gunanto"]
description: "Lembar latihan statistika untuk kelas VIII: empat soal jangkauan dan kuartil dari data yang dekat dengan kelas, dengan pembahasan langkah demi langkah, plus dua latihan mandiri beserta kuncinya."
featuredImage: "featured-image.webp"
tags: ["Jangkauan", "Kuartil", "Statistika", "Kelas VIII"]
categories: ["Matematika"]

math:
  enable: true
---

Di kelas VIII saya, statistika sering berhenti di tiga ukuran: mean, median, dan modus. Anak-anak sudah bisa menghitung ketiganya, dan saya sudah pernah menulis lembar latihannya. Tetapi suatu hari seorang murid bertanya, "Pak, kalau rata-ratanya sama, apakah kelasnya sama?" Ia membandingkan dua kelas yang nilai rata-ratanya hampir sama, padahal di satu kelas nilainya menumpuk di tengah, di kelas lain nilainya menyebar dari yang sangat rendah sampai yang sangat tinggi.

Pertanyaan itu yang membuat saya menulis lembar latihan ini. Mean, median, dan modus bercerita tentang pusat data; jangkauan dan kuartil bercerita tentang sebarannya. Empat soal di bawah ini saya susun seperti lembar sebelumnya: soal dengan pembahasan langkah demi langkah, lalu dua latihan mandiri di akhir.

<!--more-->

## Jangkauan dan kuartil, dua ukuran yang berbeda

Sebelum mengerjakan soal, saya selalu menulis dua kalimat ini di papan tulis. Jangkauan adalah selisih nilai terbesar dan nilai terkecil, jadi ia mengukur lebar seluruh data. Kuartil membagi data yang sudah diurutkan menjadi empat bagian yang sama banyak: kuartil bawah $Q_1$, kuartil tengah $Q_2$ yang sama dengan median, dan kuartil atas $Q_3$.

Cara yang saya pakai di kelas begini. Pertama, urutkan data dari kecil ke besar. Kedua, cari median. Ketiga, belah data menjadi dua bagian di median: separuh bawah untuk $Q_1$, separuh atas untuk $Q_3$. Kalau banyak datanya ganjil, mediannya tidak ikut ke mana-mana, ia tetap di tengah. Selisih $Q_3 - Q_1$ saya sebut jangkauan antarkuartil, dan nanti kita lihat mengapa ukuran ini lebih tahan terhadap satu nilai yang meloncat jauh.

## Soal 1: satu data, empat ukuran sekaligus

Nilai ulangan sepuluh siswa adalah $65, 70, 72, 75, 78, 80, 82, 85, 88, 90$. Tentukan jangkauan, median, kuartil bawah, kuartil atas, dan jangkauan antarkuartilnya.

Data sudah terurut, jadi kita bisa langsung bekerja. Jangkauannya adalah $90 - 65 = 25$. Banyak datanya genap, sepuluh, jadi median adalah rata-rata data kelima dan keenam: $(78 + 80) \div 2 = 79$. Separuh bawahnya adalah $65, 70, 72, 75, 78$, mediannya $72$, jadi $Q_1 = 72$. Separuh atasnya $80, 82, 85, 88, 90$, mediannya $85$, jadi $Q_3 = 85$. Jangkauan antarkuartilnya $85 - 72 = 13$.

Jangkauan $25$ jauh lebih besar daripada jangkauan antarkuartil $13$, dan itu wajar: jangkauan memakai ujung-ujung data, jangkauan antarkuartil hanya memakai separuh data di tengah.

## Soal 2: data ganjil dan kuartil yang jatuh di tengah

Tinggi badan sembilan siswa, dalam sentimeter, adalah $150, 152, 155, 156, 158, 160, 162, 165, 168$. Tentukan jangkauan dan ketiga kuartilnya.

Jangkauannya $168 - 150 = 18$ cm. Banyak datanya sembilan, ganjil, jadi mediannya adalah data kelima: $158$ cm. Inilah $Q_2$.

Sekarang belah data di median. Separuh bawah, tanpa median, adalah $150, 152, 155, 156$. Mediannya adalah rata-rata dua data tengah: $(152 + 155) \div 2 = 153{,}5$, jadi $Q_1 = 153{,}5$ cm. Separuh atasnya $160, 162, 165, 168$, mediannya $(162 + 165) \div 2 = 163{,}5$, jadi $Q_3 = 163{,}5$ cm. Jangkauan antarkuartilnya $163{,}5 - 153{,}5 = 10$ cm.

Kuartil boleh berupa bilangan desimal, karena ia adalah rata-rata dua data. Yang penting letaknya: seperempat data berada di bawah $153{,}5$ cm dan seperempat data di atas $163{,}5$ cm.

## Soal 3: dua kelas, median hampir sama, sebaran jauh berbeda

Nilai kuis delapan siswa kelas A adalah $60, 70, 75, 80, 80, 85, 90, 95$. Nilai kuis delapan siswa kelas B adalah $70, 72, 74, 76, 78, 80, 82, 84$. Kelas mana yang nilainya lebih menyebar? Hitung jangkauan dan jangkauan antarkuartil masing-masing kelas.

Median kelas A adalah $(80 + 80) \div 2 = 80$, median kelas B adalah $(76 + 78) \div 2 = 77$. Mediannya hampir sama, hanya beda tiga. Tetapi jangkauan kelas A adalah $95 - 60 = 35$, sedangkan jangkauan kelas B hanya $84 - 70 = 14$.

Kuartilnya memperkuat cerita itu. Kelas A: $Q_1 = 72{,}5$ dan $Q_3 = 87{,}5$, jadi jangkauan antarkuartilnya $15$. Kelas B: $Q_1 = 73$ dan $Q_3 = 81$, jadi jangkauan antarkuartilnya $8$. Separuh data kelas A terbentang selebar 15 poin, separuh data kelas B hanya 8 poin.

Jadi jawaban untuk murid saya waktu itu: rata-rata yang hampir sama tidak berarti kelasnya sama. Kelas A lebih menyebar, dengan nilai yang sangat rendah dan sangat tinggi, sedangkan nilai kelas B menumpuk rapat di tengah.

## Soal 4: satu nilai ekstrem mengubah segalanya

Berat badan delapan siswa, dalam kilogram, adalah $45, 38, 52, 41, 47, 38, 50, 44$. Tentukan jangkauan dan jangkauan antarkuartilnya. Lalu seorang siswa baru dengan berat $68$ kg bergabung. Hitung lagi keduanya, dan bandingkan.

Urutkan dulu: $38, 38, 41, 44, 45, 47, 50, 52$. Jangkauannya $52 - 38 = 14$ kg. Mediannya $(44 + 45) \div 2 = 44{,}5$. $Q_1 = 39{,}5$ dan $Q_3 = 48{,}5$, jadi jangkauan antarkuartilnya $48{,}5 - 39{,}5 = 9$ kg.

Setelah siswa baru bergabung, datanya menjadi sembilan: $38, 38, 41, 44, 45, 47, 50, 52, 68$. Jangkauannya melonjak menjadi $68 - 38 = 30$ kg, lebih dari dua kali lipat. Tetapi jangkauan antarkuartilnya hanya berubah menjadi $51 - 39{,}5 = 11{,}5$ kg.

Inilah pelajaran terpenting dari lembar ini: jangkauan mudah digoyang satu nilai ekstrem, karena ia hanya melihat ujung-ujungnya. Jangkauan antarkuartil jauh lebih tenang, karena ia hanya melihat separuh data di tengah.

## Dua kesalahan yang paling sering saya temui

Kesalahan pertama adalah menghitung kuartil dari data yang belum diurutkan. Anak mengambil separuh bawah dari daftar mentah, padahal daftar itu masih acak, sehingga $Q_1$ yang didapat bukan seperempat terbawah sama sekali. Saya selalu meminta mereka mengurutkan dulu, baru membelah.

Kesalahan kedua adalah memasukkan median ke kedua belahan saat banyak datanya ganjil. Kalau median ikut dihitung dua kali, $Q_1$ dan $Q_3$ ikut bergeser. Aturannya sederhana: kalau banyak data ganjil, median tinggal di tengah, tidak ikut ke separuh bawah maupun separuh atas.

## Latihan mandiri

Coba kerjakan dua soal berikut tanpa melihat kunci di bawahnya.

1. Data banyaknya halaman buku yang dibaca delapan siswa dalam seminggu adalah $12, 15, 18, 20, 22, 25, 28, 30$. Tentukan jangkauan, $Q_1$, $Q_2$, $Q_3$, dan jangkauan antarkuartilnya.
2. Data nilai tujuh siswa adalah $9, 4, 7, 12, 5, 8, 10$. Tentukan jangkauan, $Q_1$, $Q_2$, $Q_3$, dan jangkauan antarkuartilnya.

**Kunci:** 1. Jangkauan $18$, $Q_1 = 16{,}5$, $Q_2 = 21$, $Q_3 = 26{,}5$, jangkauan antarkuartil $10$. 2. Setelah diurutkan $4, 5, 7, 8, 9, 10, 12$: jangkauan $8$, $Q_1 = 5$, $Q_2 = 8$, $Q_3 = 10$, jangkauan antarkuartil $5$.

---

Kalau lembar ini dipakai di kelas, saya menyarankan satu hal: jangan mulai dari rumusnya. Mulailah dari dua kelas yang mediannya hampir sama, seperti soal nomor tiga, dan biarkan anak-anak sendiri merasakan bahwa "hampir sama" itu belum cukup. Begitu mereka bertanya apa lagi yang bisa diukur selain pusatnya, jangkauan dan kuartil datang sebagai jawaban, bukan sebagai hafalan.
