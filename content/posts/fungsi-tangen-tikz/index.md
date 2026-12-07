---
title: "Grafik Fungsi Tangen dengan TikZ: Asimtot yang Tidak Boleh Dilanggar"
date: 2026-12-06T08:30:00+07:00
draft: false
authors: ["Gunanto"]
description: "Menggambar grafik y = tan x dengan TikZ: tiga cabang yang naik terus, asimtot tegak yang tidak boleh tersentuh, dan domain plot yang harus berhenti sebelum meledak."
featuredImage: "featured-image.webp"
tags: ["TikZ", "LaTeX", "Fungsi Trigonometri", "Media Ajar"]
categories: ["Matematika"]
math:
  enable: true
---

Musim ujian akhir semester kemarin saya menemukan satu lembar jawaban yang sebenarnya bisa jadi bahan diskusi satu jam pelajaran. Soalnya sederhana: gambarlah grafik $y = \tan x$ untuk $-\pi \le x \le \pi$. Siswa yang satu itu menggambar kurvanya rapi, cantik, warna pakai pulpen biru. Tapi dia menggambar **dua cabang yang saling tersambung**, melengkung mulus seperti huruf S raksasa, dari $x = -\pi$ sampai $x = \pi$ tanpa putus sedikit pun. Kurvanya lancar sekali. Sayangnya, kurva tangen tidak pernah sesopan itu.

<!--more-->

Bukan siswa saya saja. Kalau Bapak/Ibu pernah mencari gambar "grafik tangen" di internet, tidak sedikit hasilnya yang menggambar tangen seperti sinus: gelombang naik-turun yang kontinu dari kiri ke kanan. Padahal ciri paling khas tangen justru **putusannya** — garis-garis vertikal tempat kurva "meledak" ke tak hingga dan muncul kembali dari tak hingga negatif di cabang berikutnya. Itulah asimtot tegak. Dan itulah alasan saya merasa perlu satu artikel khusus untuk menggambar fungsi ini dengan TikZ, karena kalau kita asal memakai perintah plot seperti menggambar sinus, hasilnya bisa jujur atau bisa juga menipu.

## Kenapa Tangen Lebih "Nakal" daripada Sinus

Bapak/Ibu masih ingat grafik $y = \sin x$ yang saya bahas dulu di blog ini? Menggambarnya aman-aman saja: sinus dibatasi nilainya, paling tinggi 1 dan paling rendah $-1$, dan tidak ada satu titik pun yang membuatnya "tidak terdefinisi". Tangen lain ceritanya. Definisinya,

$$\tan x = \frac{\sin x}{\cos x},$$

langsung membocorkan masalahnya: setiap kali $\cos x = 0$, pecahan itu tidak terdefinisi. $\cos x$ nol di $x = \frac{\pi}{2} + k\pi$, dengan $k$ bilangan bulat. Di titik-titik itulah grafik tangen harus **tidak digambar**, dan di sekitarnya kurva merambat naik tanpa batas — menghampiri garis vertikal $x = \frac{\pi}{2} + k\pi$ tapi tidak pernah menyentuhnya.

Garis-garis itu yang saya sebut "asimtot yang tidak boleh dilanggar". Istilah ini saya pakai di kelas VII dan VIII walaupun materi asimtot formal itu jauh di atas sana. Tidak apa-apa. Anak-anak cukup paham kalimat sederhananya: "kurva ini berlari makin dekat ke tembok, tapi tidak pernah boleh menempel." Temboknya digambar putus-putus, dan begitu mereka lihat gambar yang benar, mereka bisa menemukan sendiri polanya.

## Mencoba Cara Biasa, dan Mengapa Gagal

Kesalahan pertama yang (jujur saja) saya buat sendiri saat pertama kali mencoba: memakai perintah plot biasa seperti ini.

```latex
\draw[thick, smooth] plot[domain=-3:3] (\x, {tan(\x r)});
```

Kelihatannya masuk akal — sama seperti menggambar sinus. Tapi hasilnya sebuah **garis vertikal penuh** di setiap asimtot. Kenapa? Karena TikZ menggambar plot dengan menyambungkan titik-titik sampel menjadi segmen garis. Ketika domain memotong $x = \frac{\pi}{2}$, nilai tangen "melompat" dari tak hingga positif ke tak hingga negatif. Dua titik sampel di kiri dan kanan asimtot disambungkan TikZ menjadi satu segmen garis lurus — dan garis itulah yang menutupi keseluruhan layar secara vertikal. Grafik yang seharusnya putus malah tersambung dengan cara yang paling menipu.

Jadi ada dua aturan yang harus dipegang:

1. **Pecah domain per cabang.** Cabang tangen antara dua asimtot diplot terpisah, masing-masing dalam perintah `\draw` sendiri.
2. **Berhenti sebelum asimtot.** Domain cabang tengah, misalnya, tidak sampai $1{,}5708$ (itu $\frac{\pi}{2}$ persisnya), melainkan berhenti sedikit di depannya — saya pakai $1{,}52$.

## Kode TikZ yang Bisa Dipertanggungjawabkan

Setelah perbaikan itu, kode lengkap untuk satu bidang tampilan $-4{,}9 \le x \le 4{,}9$ jadi seperti berikut. Bagian penting saya tandai dengan komentar.

```latex
% tiga cabang tangen, domain dihentikan SEBELUM asimtot
\draw[aksen, very thick, domain=-4.35:-1.62, smooth, samples=80]
  plot (\x, {tan(\x r)});
\draw[aksen, very thick, domain=-1.52:1.52, smooth, samples=80]
  plot (\x, {tan(\x r)});
\draw[aksen, very thick, domain=1.62:4.35, smooth, samples=80]
  plot (\x, {tan(\x r)});
```

Perhatikan: $\frac{\pi}{2} \approx 1{,}5708$. Cabang tengah berhenti di $1{,}52$ dan cabang kanan mulai di $1{,}62$. Selisih $0{,}1$ radian itu terasa cukup; kurvanya naik sangat tinggi di ujung domain, persis seperti seharusnya, tapi tidak ada segmen liar yang menembus asimtot. Nilai $r$ pada `tan(\x r)` penting: tanpa huruf itu, TikZ menganggap sudutnya derajat, dan grafik kita akan berubah bentuk total.

Asimtotnya sendiri saya gambar dulu, sebelum kurva, supaya tersembunyi sedikit di balik grid dan kurva tampil di atasnya:

```latex
\foreach \a in {-3.14159,-1.5708,0,1.5708,3.14159}
  \draw[aksen, thick, dashed] (\a,-2.6) -- (\a,2.6);
```

Hmm, tunggu — sebenarnya di gambar final saya garis di $x=0$ itu bukan asimtot, melainkan sumbu-$y$ yang saya gambar terpisah. Tangen nol di $x = 0$, bukan meledak di situ. Daftar asimtot yang benar adalah $\pm\frac{\pi}{2}$ dan $\pm\frac{3\pi}{2}$ saja. Kesalahan ketik kecil seperti ini persis seperti kesalahan siswa yang saya kritik di paragraf pembuka, dan saya biarkan ceritanya di sini sebagai pengingat: memeriksa ulang kode itu bukan pilihan, melainkan bagian dari pekerjaan. Versi yang benar:

```latex
\foreach \a in {-3.14159,-1.5708,1.5708,3.14159}
  \draw[aksen, thick, dashed] (\a,-2.6) -- (\a,2.6);
```

Satu hal lagi yang membuat gambar ini jujur: fungsi tangen di TikZ butuh jumlah sampel yang cukup. Saya memakai `samples=80`. Kalau sampelnya terlalu sedikit, lengkungan dekat asimtot jadi kasar dan kelihatan seperti tersendat. Kalau terlalu banyak, kompilasi melambat tanpa perbedaan yang terlihat mata. Delapan puluh cocok untuk rentang satu cabang.

## Hasilnya

![](tan-grafik.png)
*Tiga cabang $y = \tan x$ dengan asimtot tegak di $x = \pm\frac{\pi}{2}$ dan $x = \pm\frac{3\pi}{2}$ (putus-putus). Perhatikan cabang tengah memotong sumbu-$x$ di titik asal, dan semua cabang selalu naik.*

Kalau Bapak/Ibu melihat gambar di atas, coba bandingkan dengan lembar jawaban siswa saya tadi. Perbedaan paling mencolok memang putusannya. Tapi ada dua hal kecil lagi yang mudah terlewat: pertama, cabang tengah **memotong** sumbu-$x$ di titik asal dan melanjutkan naik — tidak ada bagian turun sama sekali. Tangen itu fungsi naik pada setiap cabangnya, dan anak-anak sering kaget mendengarnya. Kedua, jarak antar asimtot selalu $\pi$, bukan $2\pi$ seperti perioda sinus. Perioda tangen memang $\pi$ — setengah dari sinus — dan ini terlihat langsung dari gambar tanpa perlu penjelasan panjang.

## Memakainya di Kelas

Cara paling sederhana saya memakai gambar ini di kelas: tampilkan dulu gambar **tanpa** asimtot, sembunyikan garis putus-putusnya dengan mudah karena tinggal mengomentari baris `\foreach`. Lalu tanyakan ke kelas: "kalau kurvanya selalu naik dan tidak pernah turun, kira-kira di mana dia 'tercebur' dan muncul lagi?" Biasanya ada yang menjawab dengan heboh, dan jawaban itu persis di asimtot. Setelah itu barulah saya tampilkan garis-garis putus-putusnya. Efek "aah, gitu" yang muncul lebih kuat daripada kalau semua elemen tampil sekaligus sejak awal.

Untuk yang lebih maju — misalnya persiapan olimpiade sekolah atau anak-anak yang penasaran — gambar ini bisa dibandingkan dengan $y = \sin x$ dan $y = \cos x$ pada bidang yang sama. Tiga fungsi, tiga watak berbeda: sinus berombok tertutup, kosinus sama tapi bergeser seperempat putaran, tangen liar dengan tembok-temboknya. Satu gambar TikZ dengan tiga plot dalam domain yang sama sudah cukup untuk memicu perbandingan itu.

Saya juga jujur kepada siswa tentang proses pembuatannya, termasuk garis vertikal palsu yang muncul pertama kali sebelum saya pecah domainnya. Mereka senang mendengar bahwa alat gambar pun bisa "salah" kalau penggunanya tidak paham matematikanya. Itu pesan yang saya ingin mereka bawa: gambar yang bagus bukan karena alatnya canggih, tapi karena orangnya paham apa yang digambar.

## Penutup

Menggambar tangen mengajarkan saya satu hal yang mirip dengan mengajar itu sendiri: yang penting bukan cuma bentuk akhirnya, tapi **tahu kapan harus berhenti**. TikZ harus berhenti sebelum asimtot supaya tidak menggambar kebohongan. Guru juga kadang harus berhenti sebelum menjelaskan semua sekaligus, supaya siswa punya ruang menemukan sendiri. Kalau Bapak/Ibu mau langsung pakai, berkas `.tex` lengkapnya ada di bawah — tinggal kompilasi, dan silakan ubah rentang domain sesuai kebutuhan kelas masing-masing.

> 📎 **Berkas TikZ lengkap:** [tan-graph.tex](tex/tan-graph.tex) — siap kompilasi (butuh paket `tikz`).
