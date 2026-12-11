---
weight: 1
title: "Tegak Lurus di Titik Sentuh: Mengapa Jari-jari Selalu Tegak Lurus Garis Singgung"
date: 2026-12-12T00:01:00+07:00
draft: false
authors: ["Gunanto"]
description: "Pendalaman garis singgung lingkaran: mengapa jari-jari ke titik singgung selalu tegak lurus garis singgungnya, dibuktikan dengan jarak terpendek dan Pythagoras."
featuredImage: "featured-image.webp"
tags: ["Garis Singgung", "Lingkaran", "Pendalaman", "Kelas VIII"]
categories: ["Matematika"]

math:
  enable: true
---

Kemarin kita berlatih soal garis singgung lingkaran. Di hampir semua soal itu ada satu langkah yang selalu saya ucapkan sambil menggambar tanda siku-siku kecil: "Jari-jari ke titik singgung itu tegak lurus garis singgungnya." Murid mengangguk, menggambar tanda yang sama, lalu memakai Pythagoras. Selesai.

Tetapi suatu kali seorang murid bertanya pelan, "Pak, kenapa harus tegak lurus? Kalau garisnya miring sedikit saja, memangnya kenapa?" Pertanyaan itu bagus sekali. Karena tanda siku-siku kecil itu bukan hiasan gambar. Ia adalah kunci seluruh bab ini. Hari ini kita bedah alasannya, pelan-pelan, tanpa menghafal.

<!--more-->

## Garis yang Hanya Menyapa Sekali

Ingat dulu definisinya. Garis singgung adalah garis yang menyentuh lingkaran di tepat satu titik. Sebut titik sentuh itu $A$, pusat lingkaran $O$, dan jari-jarinya $r$, sehingga $OA = r$.

Sekarang ambil titik lain mana pun pada garis singgung itu, sebut $B$. Titik $B$ tidak berada pada lingkaran — kalau ia juga pada lingkaran, garis itu menyentuh di dua titik, bukan garis singgung lagi. Titik $B$ juga tidak mungkin berada di dalam lingkaran, sebab garis lurus yang melewati bagian dalam lingkaran pasti keluar menembus lingkaran di dua tempat. Jadi $B$ pasti berada di luar lingkaran.

Artinya, jarak $OB$ lebih besar daripada jari-jari:

$$OB > r = OA$$

Perhatikan baik-baik. Ini berlaku untuk *semua* titik $B$ selain $A$. Jadi di antara semua titik pada garis singgung, titik $A$ adalah yang paling dekat dengan pusat $O$. Segmen $OA$ adalah jarak terpendek dari titik $O$ ke garis singgung itu.

Dan di sinilah geometri memberi kita hadiah: jarak terpendek dari sebuah titik ke sebuah garis selalu ditempuh secara tegak lurus. Maka $OA$ tegak lurus garis singgung. Terbukti, tanpa perlu dihafal.

## Mengapa Jarak Terpendek Harus Tegak Lurus?

Murid yang tadi bertanya mungkin belum puas. "Kenapa yang terpendek harus tegak lurus, Pak?" Kita bisa menjawabnya dengan Pythagoras, alat yang sudah mereka kenal.

Andaikan $OA$ tidak tegak lurus. Dari $O$ kita tarik garis tegak lurus ke garis singgung, bertemu di titik $H$ yang berbeda dari $A$. Segitiga $OHA$ siku-siku di $H$, sehingga $OA$ adalah sisi miringnya. Sisi miring selalu yang terpanjang, jadi:

$$OH < OA = r$$

Artinya titik $H$ — yang terletak pada garis singgung — berjarak kurang dari jari-jari dari pusat. Ia berada *di dalam* lingkaran. Padahal tadi kita sepakat garis singgung tidak boleh melewati bagian dalam lingkaran; garis yang melewati dalam pasti memotong lingkaran di dua titik. Terjadi pertentangan. Andaian kita salah, jadi $OA$ memang harus tegak lurus.

Saya suka bukti ini karena ia hanya memakai dua hal yang sudah dimiliki murid kelas VIII: sisi miring adalah sisi terpanjang, dan garis yang masuk ke dalam lingkaran pasti keluar lagi. Tidak ada rumus baru. Hanya keberanian untuk bertanya "kalau tidak, lalu apa?"

## Kebalikannya Juga Benar

Sifat ini berjalan dua arah. Jika sebuah garis melewati titik $A$ pada lingkaran dan tegak lurus jari-jari $OA$, maka garis itu pasti garis singgung. Alasannya lagi-lagi Pythagoras. Ambil titik lain $B$ pada garis itu. Segitiga $OAB$ siku-siku di $A$, sehingga:

$$OB^2 = OA^2 + AB^2 = r^2 + AB^2 > r^2$$

Jadi $OB > r$ untuk semua $B$ selain $A$. Semua titik lain berada di luar lingkaran, dan garis itu hanya menyentuh di $A$. Persis definisi garis singgung.

Dua arah ini penting dibedakan saat mengerjakan soal. Arah pertama — garis singgung, maka tegak lurus — dipakai untuk *memakai* tanda siku-siku dalam perhitungan. Arah kedua — tegak lurus di titik pada lingkaran, maka garis singgung — dipakai untuk *membuktikan* bahwa sebuah garis adalah garis singgung, misalnya saat menggambar garis singgung dengan jangka dan penggaris.

## Tanda Siku-siku Itu Membayar Semua Soal

Begitu tanda siku-siku itu sah, soal-soal kemarin menjadi masuk akal, bukan sekadar resep. Contohnya soal klasik: dari titik $P$ di luar lingkaran berjari-jari $5$ cm, jarak $OP = 13$ cm. Panjang garis singgung $PA$ dicari dengan segitiga siku-siku $OAP$:

$$PA = \sqrt{OP^2 - OA^2} = \sqrt{13^2 - 5^2} = \sqrt{169 - 25} = \sqrt{144} = 12 \text{ cm}$$

Tripel $5$–$12$–$13$ muncul bukan karena sulap, melainkan karena sudut di $A$ memang siku-siku. Coba bayangkan jika sudut itu tidak siku-siku: kita tidak punya segitiga siku-siku, Pythagoras tidak bisa dipakai, dan soal semudah ini berubah menjadi soal yang jauh lebih sulit. Satu tanda siku-siku kecil menghemat banyak pekerjaan.

Sifat lain ikut terbayar. Dari satu titik luar $P$ ada dua garis singgung, menyentuh lingkaran di $A$ dan $B$. Kedua segitiga $OAP$ dan $OBP$ sama-sama siku-siku, berbagi sisi miring $OP$, dan punya kaki yang sama panjang $OA = OB = r$. Keduanya kongruen, sehingga $PA = PB$: dua garis singgung dari titik yang sama selalu sama panjang. Lagi-lagi, semuanya berawal dari tegak lurus di titik sentuh.

## Mencobanya dengan Koin dan Penggaris

Di kelas, sebelum bukti di atas, saya biasanya meminta murid meletakkan koin di meja lalu menempelkan penggaris ke tepinya. Penggaris hanya menyentuh koin di satu titik. Lalu saya minta mereka menggeser penggaris sedikit saja ke arah koin: penggaris langsung "memotong" koin, menyentuh di dua titik. Digeser menjauh, tidak menyentuh sama sekali. Hanya ada satu posisi pas, dan pada posisi itulah penggaris tegak lurus garis dari pusat koin ke titik sentuh. Mereka bisa memeriksa dengan pojok buku sebagai penggaris siku-siku.

Pengalaman tangan itu membuat bukti tertulisnya terasa wajar. Matematika memang sering begitu: yang kita rasakan benar dengan tangan, kita buktikan dengan alasan, lalu kita pakai dengan percaya diri.

Jadi lain kali menggambar tanda siku-siku kecil di titik singgung, ingatlah bahwa tanda itu bukan perintah dari buku. Ia adalah jarak terpendek dari pusat ke garisnya — dan karena itulah ia tegak lurus. Murid yang bertanya "kenapa harus tegak lurus?" hari itu, tanpa sadar, sudah mengerjakan matematika yang sesungguhnya.
