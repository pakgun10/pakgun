---
weight: 1
title: "Berjalan Mengelilingi Segi Lima, Badanmu Berputar Tepat 360 Derajat"
date: 2026-12-31T05:40:00+07:00
draft: false
authors: ["Gunanto"]
description: "Jumlah sudut dalam segi banyak membesar mengikuti banyak sisinya, tetapi jumlah sudut luarnya tidak pernah berubah: selalu 360 derajat. Artikel Kamis Geometri ini membacanya sebagai belokan badan saat berjalan mengelilingi bangun, dari segi lima beraturan sampai segi lima berbentuk rumah."
featuredImage: "featured-image.webp"
tags: ["Geometri", "Segi Banyak", "Sudut Luar", "Garis dan Sudut", "Kelas VII", "Kelas VIII"]
categories: ["Matematika"]

math:
  enable: true
---

"Pak, kalau Bapak jalan mengelilingi lapangan ini sampai balik ke tempat semula, badan Bapak total berputar berapa derajat?" Pertanyaan seperti itu enaknya tidak langsung dijawab, melainkan diperagakan. Bayangkan sebuah segi lima besar digambar dengan kapur di lapangan sekolah. Pak Guru berjalan menyusuri sisinya satu per satu, selalu menjaga bangunnya di sebelah kiri. Di setiap sudut ia berhenti sebentar, lalu berbelok mengikuti sisi berikutnya. Sampai di titik awal, arah hadapnya persis sama dengan arah hadap semula — seolah-olah ia baru saja berputar satu lingkaran penuh di tempat. Dan memang itulah yang terjadi: jumlah semua belokannya tepat $360^\circ$.

<!--more-->

Artikel Kamis ini masuk elemen Geometri. Kita sudah akrab dengan jumlah sudut *dalam* segi banyak yang membesar mengikuti banyak sisinya: segitiga $180^\circ$, segi empat $360^\circ$, segi lima $540^\circ$, dan seterusnya mengikuti $(n-2) \times 180^\circ$. Sudut *luar* berperilaku sebaliknya. Sebanyak apa pun sisinya, jumlahnya menolak berubah.

## Sudut luar adalah sudut belokan

Pertama, sepakati dulu apa yang dimaksud. Di satu titik sudut segi banyak, perpanjang sisi yang baru saja kita lewati dengan garis putus-putus, seolah-olah kita meneruskan langkah lurus dan tidak berbelok. Sudut antara perpanjangan itu dan sisi berikutnya disebut **sudut luar** di titik tersebut — satu sudut luar untuk setiap titik sudut.

Definisi ini punya tafsir fisik yang menyenangkan: sudut luar adalah besar belokan badan kita di sudut itu. Kalau sisinya lurus terus, belokannya nol. Kalau kita berbelok tajam, sudut luarnya besar. Perhatikan juga pasangannya: sudut luar dan sudut dalam di titik yang sama berpelurus, jumlahnya $180^\circ$, karena keduanya berdampingan membentuk garis lurus perpanjangan tadi. Jadi

$$\text{sudut luar} = 180^\circ - \text{sudut dalam}.$$

Satu kalimat ini akan menjadi kunci seluruh artikel.

## Segi lima beraturan: lima belokan yang sama

Mulai dari kasus paling rapi. Segi lima beraturan punya lima sudut dalam yang sama besar. Jumlahnya $(5-2) \times 180^\circ = 540^\circ$, jadi satu sudut dalamnya $540^\circ : 5 = 108^\circ$. Sudut luarnya, menurut kunci di atas, adalah $180^\circ - 108^\circ = 72^\circ$.

![Segi lima beraturan dengan perpanjangan putus-putus di setiap titik sudut dan sudut luar 72 derajat di kelimanya](diagram-sudut-luar-segi-lima-beraturan.png)

Lima titik sudut, lima belokan $72^\circ$, totalnya $5 \times 72^\circ = 360^\circ$. Badan Pak Guru yang mengelilingi segi lima kapur tadi berputar tepat satu lingkaran penuh, terbagi rata ke lima sudutnya.

Coba bangun beraturan lain dan polanya langsung terlihat. Segitiga sama sisi: sudut dalamnya $60^\circ$, sudut luarnya $120^\circ$, tiga belokan berjumlah $360^\circ$. Persegi: sudut luar $90^\circ$, empat belokan, $360^\circ$. Segi enam beraturan: sudut dalam $120^\circ$, sudut luar $60^\circ$, enam belokan, tetap $360^\circ$. Segi delapan beraturan: sudut luarnya hanya $45^\circ$, tetapi ada delapan belokan, dan $8 \times 45^\circ = 360^\circ$ juga. Semakin banyak sisinya, semakin kecil belokan di tiap sudut, tetapi semakin sering kita berbelok — dan hasil kalinya tidak pernah bergeser. Untuk segi-$n$ beraturan, satu sudut luarnya adalah $360^\circ : n$.

## Bentuknya tidak beraturan pun tetap 360

Di sinilah letak kejutannya. Ambil segi lima yang tidak beraturan sama sekali, misalnya berbentuk rumah: alas dan dindingnya tegak lurus, atapnya miring $45^\circ$. Sudut-sudut dalamnya adalah $90^\circ$, $90^\circ$, $135^\circ$, $90^\circ$, dan $135^\circ$ — jumlahnya $540^\circ$, sebagaimana mestinya segi lima. Sudut luarnya tinggal dikurangkan dari $180^\circ$: berturut-turut $90^\circ$, $90^\circ$, $45^\circ$, $90^\circ$, dan $45^\circ$.

![Segi lima tak beraturan berbentuk rumah dengan sudut luar 90, 90, 45, 90, dan 45 derajat](diagram-sudut-luar-segi-lima-tak-beraturan.png)

Jumlahkan: $90^\circ + 90^\circ + 45^\circ + 90^\circ + 45^\circ = 360^\circ$. Belokannya sekarang tidak sama besar — ada belokan siku-siku yang tegas, ada belokan landai $45^\circ$ di bahu atap — tetapi totalnya persis sama dengan segi lima beraturan. Bentuk boleh berubah sesuka hati; jumlah belokannya tidak.

## Kenapa harus selalu 360?

Ada dua cara meyakinkan diri, dan keduanya layak dikenal murid.

Cara pertama adalah cara berjalan tadi. Saat kita mengelilingi bangun cembung dan kembali ke titik awal dengan arah hadap semula, arah hadap kita telah berputar tepat satu putaran penuh. Tidak kurang, karena kita tidak pernah berbelok balik; tidak lebih, karena kita tidak berputar dua kali. Jumlah belokan *harus* $360^\circ$, apa pun bentuk bangunnya. Ini bukan rumus, ini kenyataan tentang arah.

Cara kedua adalah hitungan aljabar, untuk murid yang ingin bukti tertulis. Segi-$n$ punya $n$ titik sudut. Di tiap titik, sudut luar sama dengan $180^\circ$ dikurangi sudut dalamnya, sehingga

$$\text{jumlah sudut luar} = n \times 180^\circ - \text{jumlah sudut dalam}.$$

Padahal jumlah sudut dalam segi-$n$ adalah $(n-2) \times 180^\circ$. Masukkan:

$$n \times 180^\circ - (n-2) \times 180^\circ = 2 \times 180^\circ = 360^\circ.$$

Perhatikan apa yang terjadi: $n$-nya saling menghapus. Banyak sisi tidak muncul lagi di jawaban akhir. Itulah sebab matematisnya mengapa segitiga, segi lima berbentuk rumah, dan segi seratus semuanya memberi total yang sama.

## Memakai teorema ini untuk soal

Teorema ini bukan hanya cantik; ia memotong jalan pintas pada soal yang biasanya dikerjakan berputar-putar.

**Soal pertama.** Sebuah segi banyak beraturan mempunyai sudut luar $36^\circ$. Berapa banyak sisinya? Karena jumlah sudut luar selalu $360^\circ$ dan semua sudut luarnya sama, banyak sisi adalah $360^\circ : 36^\circ = 10$. Segi sepuluh beraturan, selesai dalam satu baris — bandingkan dengan mengerjakan lewat sudut dalam $144^\circ$ dan rumus $(n-2) \times 180^\circ$ yang jauh lebih panjang.

**Soal kedua.** Empat sudut luar sebuah segi lima adalah $80^\circ$, $95^\circ$, $70^\circ$, dan $60^\circ$. Berapa sudut luar kelimanya? Jumlah keempatnya $305^\circ$, jadi yang kelima $360^\circ - 305^\circ = 55^\circ$. Tanpa teorema ini, murid harus mengubah semuanya menjadi sudut dalam dulu, menjumlahkan sampai $540^\circ$, lalu mengubahnya kembali.

**Soal ketiga, untuk memeriksa kewajaran.** Seorang murid mengukur sudut-sudut luar sebuah segi enam dan memperoleh $50^\circ$, $65^\circ$, $55^\circ$, $70^\circ$, $60^\circ$, dan $75^\circ$. Jumlahnya $375^\circ$, melebihi $360^\circ$ — jadi pasti ada pengukuran yang keliru, sebelum kita tahu yang mana. Teorema yang baik memang begitu: ia juga berfungsi sebagai alat cek.

## Jebakan yang sering muncul

**Pertama, mengambil dua sudut luar di satu titik.** Di setiap titik sudut sebenarnya ada dua sudut di luar bangun, tetapi keduanya bertolak belakang dan sama besar. Yang dijumlahkan cukup satu per titik; mengambil keduanya akan menggandakan total menjadi $720^\circ$.

**Kedua, mencampur sudut luar dengan sisa sudut di luar bangun.** Sudut luar bukan "semua daerah di luar segi banyak", melainkan sudut kecil antara perpanjangan satu sisi dan sisi berikutnya. Gambar perpanjangan putus-putusnya selalu; tanpa garis itu, murid mudah menunjuk daerah yang salah.

**Ketiga, mengira jumlahnya ikut membesar seperti sudut dalam.** Ini jebakan yang paling wajar, karena pola sudut dalam memang membesar. Justru di situlah nilai artikel ini: dua jumlah yang tampak sekeluarga ternyata berperilaku berlawanan.

Satu catatan kejujuran untuk murid yang penasaran: pembahasan di atas berlaku untuk segi banyak cembung, yang semua sudut dalamnya kurang dari $180^\circ$. Pada bangun cekung ada satu sudut yang "masuk ke dalam", dan di titik itu belokan badan kita berbalik arah — kalau belokan berlawanan itu dihitung negatif, totalnya tetap $360^\circ$. Detailnya bisa menunggu; gagasan besarnya sudah utuh.

## Penutup

Ada kepuasan tersendiri melihat $n$ hilang dari perhitungan. Jumlah sudut dalam segi banyak bercerita tentang ukuran bangunnya, tetapi jumlah sudut luar bercerita tentang perjalanan mengelilinginya — dan perjalanan yang kembali ke arah semula selalu berputar tepat satu lingkaran penuh. Lain kali murid bertanya mengapa harus $360^\circ$, jangan mulai dari rumus. Ajak ia berjalan mengelilingi bangun kapur di lapangan, berhenti di tiap sudut, dan merasakan belokannya sendiri. Rumusnya akan datang menyusul, dan kali ini ia akan percaya.
