---
title: "Kurva Mawar di Bidang Kutub: Kelopak dari $r=\\cos(k\\theta)$"
date: 2026-12-11T02:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Menggambar kurva mawar (rose curve) di bidang kutub dengan TikZ — dan cerita kelas tentang k yang menentukan jumlah kelopak."
featuredImage: "featured-image.png"
tags: ["TikZ", "geometri", "koordinat kutub", "visualisasi"]
categories: ["Matematika"]
math:
  enable: true
---

Di kelas VIII semester ini saya memang tidak mengajarkan koordinat kutub. Kurikulumnya memang tidak sampai ke sana. Tapi cerita yang mau saya tulis hari ini bermula dari kebiasaan kecil di kelas: kalau ada siswa yang sudah selesai semua tugas dan mulai membuat gaduh, saya sering mengeluarkan "soal bonus" — soal yang jelas-jelas di luar buku paket, bukan untuk dinilai, hanya untuk menjaga rasa penasaran tetap menyala.

Suatu hari saya menulis di papan satu perintah sederhana: "Gambarlah semua titik yang jaraknya ke titik pusat mengikuti aturan $r = \\cos 2\\theta$." Sengaja saya tidak menjelaskan apa pun. Satu siswa, mari kita sebut dia Rafi, langsung protes: "Pak, cos dua theta itu maksimalnya satu, jadi gambar r-nya paling jauh satu satuan aja?" Saya hanya mengangguk. Pertanyaan itu sebenarnya sudah setengah jalan menuju pemahaman — dia menyadari bahwa $r$ punya batas atas. Yang belum dia sadari adalah bahwa $r$ juga bisa menjadi negatif.

<!--more-->

## Dari Lingkaran Berjari-jari Tetap ke Sesuatu yang Aneh

Sebelum bicara kurva mawar, murid-murid saya biasa dengan satu gambar kutub paling polos: $r = 1$. Setiap arah, jaraknya sama. Hasilnya lingkaran. Dari sini konsep bidang kutub sebenarnya sudah tersampaikan hampir semuanya: satu pasang bilangan $(r, \\theta)$, dengan $\\theta$ adalah arah dan $r$ adalah jarak dari titik pusat, sudah cukup untuk menunjuk satu titik di bidang. Sistem yang sepenuhnya berbeda dari pasangan $(x, y)$ yang mereka kenal.

Yang membuat kelas itu menarik adalah langkah berikutnya. Coba ganti angka tetap itu dengan sesuatu yang "berdenyut": $r = \\cos 2\\theta$. Ketika $\\theta = 0$, jaraknya 1. Ketika $\\theta$ bergerak ke $45^\\circ$, jaraknya menyusut ke nol. Ketika $\\theta$ terus berjalan, jaraknya memanjang lagi. Titik-titik itu, kalau digambar satu per satu seperti roda yang berputar sambil maju-mundur, menyusun bentuk yang membuat seisi kelas mendecak: bunga empat kelopak.

![Dua kurva mawar berdampingan: empat kelopak dan tiga kelopak](mawar-dua-kurva.png)

Gambar di atas adalah hasil render TikZ yang saya pakai di kelas. Kurva kiri, $r = \\cos 2\\theta$, punya empat kelopak. Kurva kanan, $r = \\cos 3\\theta$, hanya punya tiga. Inilah sumber kejutan kedua — dan justru di sinilah pelajaran matematikanya yang paling enak dibahas.

## Kenapa Dua Memberi Empat, Tiga Memberi Tiga?

Intuisi pertama hampir semua murid (dan, jujur saja, hampir semua guru yang baru pertama kali mencoba) adalah "angka di depan cos = jumlah kelopak". $2\\theta$ berarti dua kelopak, $3\\theta$ berarti tiga. Ternyata tidak.

Mari kita hitung pelan-pelan, seperti yang saya lakukan di papan bersama kelas. Kelopak terbentuk selama $r$ positif. Untuk $r = \\cos 2\\theta$, nilai $\\cos$ positif ketika $-90^\\circ < 2\\theta < 90^\\circ$, artinya $-45^\\circ < \\theta < 45^\\circ$ — itu kelopak pertama, menghadap ke kanan. Lalu $\\cos 2\\theta$ positif lagi ketika $270^\\circ < 2\\theta < 450^\\circ$, yaitu $135^\\circ < \\theta < 225^\\circ$ — kelopak kedua, menghadap ke kiri. Dua kelopak dari jalur $r$ positif.

Tapi ada $r$ negatif. Ketika $\\cos 2\\theta$ bernilai negatif, titiknya tidak hilang; ia muncul di arah yang dibalik $180^\\circ$. Titik dengan $r = -0{,}5$ pada arah $30^\\circ$ adalah titik yang sama dengan $r = 0{,}5$ pada arah $210^\\circ$. Nah, jalur $r$ negatif untuk $\\cos 2\\theta$ menghasilkan dua kelopak lagi, di atas dan di bawah. Total: empat.

Untuk $r = \\cos 3\\theta$, kejadiannya berbeda. Jalur $r$ positif memberi tiga kelopak (setiap $120^\\circ$ satu kelopak), dan jalur $r$ negatif ternyata jatuh **tepat di tempat yang sama** — kelopak negatif menumpuk di kelopak positif. Hasil akhirnya hanya tiga kelopak. Genap melipatgandakan, ganjil tidak. Aturan kecil yang sangat memuaskan ketika ditemukan sendiri oleh murid, bukan dibacakan dari buku.

Di kelas saya, momen ini terjadi ketika Rafi akhirnya berkata, "Jadi si minus tadi nggak hilang, Pak. Dia cuma pindah rumah." Saya catat kalimat itu (dalam jurnal digital saya, seperti biasa) karena kalimat murid sering kali lebih tajam daripada penjelasan buku.

## Menggambarnya dengan TikZ

Untuk gambar di artikel ini, TikZ hampir tidak butuh trik apa pun — justru kejujuran grafiknya yang penting. Plot kutub di TikZ cukup diuraikan ke koordinat Cartesian:

```latex
\\begin{tikzpicture}[scale=1.9]
  \\draw[gray!40, very thin] (-1.2,-1.2) grid[step=0.4] (1.2,1.2);
  \\draw[->] (-1.3,0) -- (1.3,0) node[right] {$\\theta$};
  \\draw[->] (0,-1.3) -- (0,1.3) node[above] {$r$};
  \\draw[thick, domain=0:360, samples=400, smooth]
    plot ({cos(\\x)*cos(2*\\x)}, {sin(\\x)*cos(2*\\x)});
\\end{tikzpicture}
```

Perhatikan dua hal yang pernah membuat gambar saya salah. Pertama, `samples=400` bukan pemanis: dengan sampel terlalu sedikit, kelopak yang melalui titik asal bisa tampak lancip palsu atau bergelombang. Kedua, domain harus $0^\\circ$ sampai $360^\\circ$ penuh — kalau hanya sampai $180^\\circ$, kurva $\\cos 3\\theta$ belum selesai dan hasilnya bentuk setengah jadi yang pasti menyesatkan siswa. Kalau kita mengajarkan bahwa gambar soal harus jujur, maka gambar eksplorasi pun sama: kurva yang tidak ditutup penuh adalah gambar yang berbohong.

Satu hal lagi yang saya suka: karena plot-nya parametrik, mengganti $2$ menjadi $3$ di kode benar-benar cuma satu karakter. Saya menunjukkan ini langsung di kelas — edit, kompilasi ulang, dan mawar berubah jumlah kelopaknya dalam beberapa detik. Efek "wow" itu gratis, dan dari sana murid mulai bertebak-tebak sendiri: kalau $k = 4$ berapa kelopak? Kalau $k = 5$? Tebakan mereka berkali-kali meleset justru karena aturan genap-ganjil tadi, dan setiap meleset mereka makin haus membuktikannya sendiri.

## Kenapa Ini Layak Masuk Kelas SMP

Saya tidak akan menyarankan koordinat kutub masuk silabus SMP — memang bukan tempatnya. Tapi aktivitas seperti ini punya nilai yang menurut saya sering diremehkan. Murid SMP sudah mengenal $\\cos$ sebagai rasio segitiga siku-siku, dan di situlah biasanya perkenalan itu berhenti. Melihat $\\cos$ sebagai sesuatu yang "berdenyut" mengikuti sudut yang terus berjalan adalah jembatan alami menuju gagasan fungsi periodik — dan jembatan itu bisa dilalui tanpa satu rumus pun yang baru.

Ada juga nilai berpikir kritisnya: kasus genap-versus-ganjil adalah contoh bagus bahwa pola yang terlihat dari dua contoh bisa menipu. Dua contoh ($k=2$ memberi empat, $k=3$ memberi tiga) mengundang kesimpulan "angkanya = jumlah kelopaknya". Contoh ketiga ($k=4$ memberi delapan) langsung merobohkannya. Saya tidak tahu cara lain yang lebih murah untuk mengajarkan "jangan menyimpulkan terlalu cepat" daripada membiarkan murid mengalami penyesalan kecil yang menyenangkan seperti ini.

Dan bagi saya pribadi, kurva mawar ini menambah satu entri lagi di koleksi gambar TikZ saya yang satu prinsipnya: gambar yang digambar dengan aturan yang benar tidak perlu dimaafkan. Kalau kelopaknya empat, itu bukan karena saya menggambar empat elips lalu menyusunnya asal-asalan — itu karena $\\cos 2\\theta$ memang begitu bersikap. Matematikanya yang menggambar; saya cuma mengetik perintahnya.

> 📎 **Berkas TikZ lengkap:** [kurva-mawar-polar-tikz.tex](tex/kurva-mawar-polar-tikz.tex) — siap kompilasi (butuh paket `tikz`).
