---
weight: 1
title: "Empat Lingkaran untuk Satu Bola: Mengapa Luas Permukaannya 4 Pi r Kuadrat"
date: 2026-12-12T16:01:00+07:00
draft: false
authors: ["Gunanto"]
description: "Pendalaman luas permukaan bola: mengapa rumusnya empat pi r kuadrat, sama dengan luas empat lingkaran besar, dan hubungannya dengan volume bola."
featuredImage: "featured-image.webp"
tags: ["Bola", "Luas Permukaan", "Pendalaman", "Kelas IX"]
categories: ["Matematika"]

math:
  enable: true
---

Pagi tadi kita membedah volume bola dan menemukan bahwa pecahan $\frac{4}{3}$ di dalamnya ternyata tidak misterius sama sekali. Sore ini giliran pasangannya: luas permukaan bola, $L = 4\pi r^2$. Rumus ini juga sering membuat murid berhenti dan bertanya, "Empat itu dari mana, Pak? Mengapa bukan tiga, mengapa bukan lima?"

Jawaban singkatnya indah: luas kulit bola tepat sama dengan luas empat lingkaran besarnya — lingkaran yang terbentuk bila bola dibelah tepat melalui pusatnya, seperti belahan semangka yang paling lebar. Angka empat itu bukan tempelan, melainkan hitungan lingkaran. Mari kita lihat mengapa.

<!--more-->

## Kulit jeruk dan empat lingkaran

Ada percobaan lama yang selalu berhasil membuat kelas diam sejenak. Ambil sebuah jeruk, belah, lalu gambar empat lingkaran di kertas yang diameternya sama persis dengan diameter jeruk. Kupas kulit jeruknya, potong kecil-kecil, lalu tempelkan potongan kulit itu ke dalam keempat lingkaran. Hasilnya: kulit jeruk mengisi keempat lingkaran itu hampir tepat — tidak kurang banyak, tidak lebih banyak.

Percobaan ini tidak membuktikan apa-apa secara ketat, tentu saja. Kulit jeruk bisa meregang, potongannya tidak rata. Tetapi ia memberi rasa: kulit bola memang "sebanyak" empat lingkaran besar. Archimedes, lebih dari dua ribu tahun lalu, membuktikan hal ini dengan cara yang jauh lebih rapi, dan ia begitu bangga pada hasilnya sampai meminta gambar bola di dalam tabung diukir di batu nisannya.

## Bola di dalam tabung pembungkusnya

Bayangkan bola berjari-jari $r$ dimasukkan ke dalam tabung yang pas membungkusnya: jari-jari tabung $r$, tinggi tabung $2r$ (sama dengan diameter bola). Sekarang perhatikan selimut tabung itu — bagian dinding tegaknya saja, tanpa alas dan tutup. Luasnya mudah dihitung:

$$L_{\text{selimut tabung}} = 2\pi r \times 2r = 4\pi r^2$$

Persis sama dengan luas permukaan bola. Jadi klaim "kulit bola sama dengan empat lingkaran besar" dan klaim "kulit bola sama dengan selimut tabung pembungkusnya" adalah klaim yang sama, karena $4\pi r^2$ memang luas empat lingkaran berjari-jari $r$.

Mengapa keduanya sama? Potong bola dan tabung dengan dua bidang mendatar yang berdekatan, seperti mengiris bawang. Pada tabung, irisan dindingnya adalah pita tegak yang tingginya sama dengan jarak kedua bidang. Pada bola, irisannya adalah pita miring: di dekat khatulistiwa pita itu hampir tegak, tetapi di dekat kutub pita itu sangat miring — lebar miringnya lebih besar, walaupun lingkaran irisannya lebih kecil. Keajaibannya, kedua pengaruh ini saling meniadakan dengan tepat: pita bola yang miring selalu mempunyai luas yang sama dengan pita tabung pada ketinggian yang sama. Iris demi iris, dari kutub ke kutub, jumlahnya pun sama. Inilah gagasan yang sama dengan prinsip irisan yang kita pakai untuk volume pagi tadi, hanya kini diterapkan pada kulitnya.

## Contoh hitungan, dan jebakannya

Sebuah bola berjari-jari $7$ cm mempunyai luas permukaan

$$L = 4 \times \frac{22}{7} \times 7^2 = 4 \times 22 \times 7 = 616 \text{ cm}^2$$

Perhatikan, $7^2 = 49$, dan $49 : 7 = 7$, sehingga hitungannya bersih. Sekarang jebakan yang paling sering saya temui: soal memberi diameter, murid memasukkannya sebagai jari-jari. Jika diameternya $14$ cm, jari-jarinya $7$ cm, dan luasnya tetap $616$ cm². Tetapi bila $14$ dimasukkan langsung, hasilnya $4 \times \frac{22}{7} \times 14^2 = 2.464$ cm² — tepat empat kali lipatnya, karena jari-jari yang dua kali lipat membuat luas empat kali lipat. Jadi setiap jawaban yang terasa "terlalu besar", periksa dulu: yang diketahui diameter atau jari-jari?

Jebakan kedua: setengah bola. Mangkuk setengah bola yang dicat luarnya saja luasnya $2\pi r^2$. Tetapi bila mangkuk itu dicat luar dan dalam, luasnya menjadi $4\pi r^2$ lagi — dua kali $2\pi r^2$. Murid yang menghafal tanpa membayangkan bendanya sering tertukar di sini. Tanyakan selalu: permukaan mana saja yang dihitung?

## Hubungan tersembunyi dengan volume

Ada hubungan manis antara kedua rumus bola yang jarang dibahas di kelas. Bayangkan bola ditambah lapisan kulit yang sangat tipis, setebal $t$. Tambahan volumenya kira-kira luas permukaan kali tebal lapisan, $4\pi r^2 \times t$. Artinya, laju pertambahan volume terhadap jari-jari persis sama dengan luas permukaannya. Di tingkat SMP kita belum memakai kalkulus, tetapi gagasan "kulit tipis" ini sudah cukup untuk merasakan mengapa kedua rumus itu berpasangan: $\frac{4}{3}\pi r^3$ untuk isinya, $4\pi r^2$ untuk kulitnya. Pangkatnya turun satu, dan pecahan $\frac{4}{3}$ menjadi $4$.

Coba periksa dengan angka. Bola berjari-jari $3$ cm: volumenya $\frac{4}{3} \times 3{,}14 \times 27 = 113{,}04$ cm³, luas permukaannya $4 \times 3{,}14 \times 9 = 113{,}04$ cm². Angkanya sama persis! Itu kebetulan khusus untuk $r = 3$, karena $\frac{4}{3}r^3 = 4r^2$ tepat ketika $r = 3$. Kebetulan yang menyenangkan untuk dijadikan pertanyaan pembuka: "Mengapa untuk bola ini volume dan luas permukaannya berangka sama?"

## Penutup

Jadi angka empat pada $4\pi r^2$ bukanlah hafalan kosong. Ia adalah empat lingkaran besar, atau selimut tabung yang membungkus bola dengan pas — hasil yang membuat Archimedes bangga dua ribu tahun lalu. Bila murid kita bisa menceritakan kembali kulit jeruk dan tabung pembungkus itu dengan kata-katanya sendiri, rumus itu tidak akan mudah lepas dari ingatannya. Dan bila suatu hari ia lupa, ia tahu jalan pulangnya: gambar bolanya, gambar tabungnya, lalu hitung selimutnya.
