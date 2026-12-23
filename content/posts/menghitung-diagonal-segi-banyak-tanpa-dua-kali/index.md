---
weight: 1
title: "Segi Delapan Punya Berapa Diagonal? Menghitung Tanpa Menghitung Dua Kali"
date: 2026-12-24T05:40:00+07:00
draft: false
authors: ["Gunanto"]
description: "Segi lima punya 5 diagonal, segi enam punya 9, segi delapan punya 20. Rumus n(n-3)/2 bukan untuk dihafal, melainkan lahir dari dua keputusan sederhana: dari satu titik sudut ada n-3 diagonal, dan setiap diagonal terhitung tepat dua kali."
featuredImage: "featured-image.webp"
tags: ["Geometri", "Segi Banyak", "Diagonal", "Generalisasi Pola", "Kelas VII", "Kelas VIII"]
categories: ["Matematika"]

math:
  enable: true
---

"Pak, segi enam diagonalnya delapan belas." Siswa yang berkata begitu biasanya tidak asal menebak. Ia menggambar segi enam, menarik garis dari setiap titik sudut ke titik-titik sudut lain yang tidak bersebelahan, lalu menghitung garis yang keluar dari tiap titik sudut: tiga dari sini, tiga dari sana, enam titik sudut, totalnya delapan belas. Hitungannya rapi, caranya masuk akal — dan jawabannya keliru. Segi enam hanya punya sembilan diagonal. Selisihnya bukan karena ada garis yang hilang, melainkan karena ada garis yang terhitung dua kali.

<!--more-->

## Apa yang disebut diagonal

Diagonal adalah ruas garis yang menghubungkan dua titik sudut yang **tidak bersebelahan**. Garis yang menghubungkan dua titik sudut yang bersebelahan namanya sisi, bukan diagonal, dan garis dari satu titik sudut ke dirinya sendiri tentu bukan apa-apa.

Dengan definisi itu, kasus-kasus kecilnya mudah diperiksa dengan tangan. Segitiga tidak punya diagonal sama sekali, karena setiap titik sudutnya bersebelahan dengan dua titik sudut lainnya. Segi empat punya dua diagonal, yang berpotongan di tengah. Segi lima punya lima diagonal, dan kelimanya membentuk bintang lima yang sudah akrab di mata siswa. Segi enam punya sembilan, segi delapan punya dua puluh.

![Segi lima dengan 5 diagonal membentuk bintang, segi enam dengan 9 diagonal, dan segi delapan dengan 20 diagonal](diagram-diagonal-segi-banyak.png)

Gambar segi delapan itu sudah mulai ramai. Menghitung diagonalnya satu per satu dari gambar adalah resep untuk salah hitung: ada garis yang terlewat, ada yang terhitung ulang. Kita butuh cara menghitung yang tidak bergantung pada ketelitian mata menelusuri garis, melainkan pada alasan yang bisa diperiksa.

## Mulai dari satu titik sudut

Kuncinya adalah berhenti menghitung semua diagonal sekaligus, dan mulai dari satu titik sudut saja.

Ambil segi delapan dan tandai satu titik sudutnya. Dari titik itu, diagonal boleh ditarik ke titik sudut mana saja, kecuali tiga titik: titik itu sendiri, dan dua tetangganya yang bersebelahan dengannya (garis ke tetangga adalah sisi). Jadi dari delapan titik sudut, yang tersisa untuk dituju adalah $8 - 3 = 5$ titik. Artinya, dari satu titik sudut segi delapan keluar tepat lima diagonal — persis seperti garis oranye pada gambar berikut.

![Dari satu titik sudut segi delapan keluar 5 diagonal, sedangkan pada segi lima tiap titik sudut mempunyai 2 diagonal](diagram-diagonal-dari-satu-titik.png)

Alasan yang sama berlaku umum. Pada segi-$n$, dari satu titik sudut selalu ada tiga titik yang terlarang: dirinya sendiri dan dua tetangganya. Jadi banyaknya diagonal yang keluar dari satu titik sudut adalah

$$n - 3.$$

Perhatikan bahwa angka ini tidak sama dengan $n-2$, yang mungkin sudah dikenal siswa dari materi jumlah sudut segi banyak. Dari satu titik sudut, diagonal yang bisa ditarik memang $n-3$, dan diagonal-diagonal itulah yang membagi segi-$n$ menjadi $n-2$ segitiga. Dua angka yang berdekatan, dua pertanyaan yang berbeda: yang satu menanyakan garisnya, yang lain menanyakan daerah segitiga yang terbentuk. Mencampur keduanya adalah kesalahan yang paling sering saya temui pada topik ini.

## Kenapa harus dibagi dua

Sekarang setiap titik sudut segi-$n$ mengeluarkan $n-3$ diagonal, dan ada $n$ titik sudut. Kalau keduanya dikalikan, diperoleh $n(n-3)$. Untuk segi enam, itu $6 \times 3 = 18$. Untuk segi delapan, $8 \times 5 = 40$. Padahal jawaban yang benar adalah 9 dan 20 — tepat setengahnya.

Sebabnya sederhana dan, menurut saya, indah: setiap diagonal mempunyai **dua ujung**. Ketika kita menghitung diagonal yang keluar dari titik sudut $A$, diagonal $AB$ ikut terhitung. Ketika nanti kita menghitung dari titik sudut $B$, diagonal yang sama, $BA$, terhitung lagi. Tidak ada diagonal yang terhitung tiga kali, karena diagonal hanya punya dua ujung. Jadi hasil kali $n(n-3)$ menghitung setiap diagonal tepat dua kali, dan banyaknya diagonal yang sebenarnya adalah

$$\frac{n(n-3)}{2}.$$

Inilah asal-usul pembagian dua pada rumus itu. Ia bukan hiasan, dan bukan pula perintah guru. Ia adalah koreksi atas penghitungan ganda yang kita lakukan dengan sadar, karena menghitung dari tiap titik sudut jauh lebih mudah daripada menghitung garisnya satu per satu.

Mari periksa rumus ini pada kasus yang sudah kita kenal:

| Bangun | $n$ | Diagonal dari satu titik sudut ($n-3$) | Total diagonal $\frac{n(n-3)}{2}$ |
|---|---:|---:|---:|
| Segitiga | 3 | 0 | 0 |
| Segi empat | 4 | 1 | 2 |
| Segi lima | 5 | 2 | 5 |
| Segi enam | 6 | 3 | 9 |
| Segi tujuh | 7 | 4 | 14 |
| Segi delapan | 8 | 5 | 20 |
| Segi sepuluh | 10 | 7 | 35 |

Semua cocok dengan gambar yang bisa digambar siswa sendiri. Dan sekarang pertanyaan yang mustahil digambar pun bisa dijawab: segi seratus mempunyai $\frac{100 \times 97}{2} = 4.850$ diagonal. Tidak ada yang perlu menggambar 4.850 garis untuk meyakininya; alasannya sudah cukup.

## Kerabat dekatnya: soal salaman

Siswa yang sudah memahami pembagian dua ini biasanya langsung mengenali soal lain yang mirip: jika ada 6 orang dan setiap orang berjabat tangan dengan setiap orang lain tepat satu kali, berapa kali jabat tangan terjadi? Setiap orang menyalami 5 orang lain, total hitungan $6 \times 5 = 30$, tetapi setiap jabat tangan terhitung dua kali — sekali dari sisi orang pertama, sekali dari sisi orang kedua — jadi jawabannya $30 : 2 = 15$.

Perbedaannya dengan soal diagonal hanya pada siapa yang terlarang. Pada soal salaman, yang terlarang hanya diri sendiri, sehingga dari satu orang keluar $n-1$ salaman. Pada soal diagonal, tetangga juga terlarang, sehingga yang keluar $n-3$. Dua soal, satu gagasan: hitung dari tiap titik, lalu bagi dua karena setiap hubungan terhitung dari kedua ujungnya. Gagasan menghitung ganda lalu mengoreksinya ini akan muncul lagi berkali-kali dalam matematika, jauh melampaui bab segi banyak.

## Membalik pertanyaannya

Rumus yang dipahami, bukan dihafal, juga bisa dipakai terbalik. Misalnya: suatu segi banyak mempunyai 20 diagonal, berapa sisinya?

Kita mencari $n$ yang memenuhi $\frac{n(n-3)}{2} = 20$, atau $n(n-3) = 40$. Karena $n$ adalah banyaknya sisi, ia bilangan bulat positif, jadi kita bisa mencobanya secara cerdas: dua bilangan yang berselisih 3 dan hasil kalinya 40 adalah 8 dan 5. Jadi $n = 8$; bangunnya segi delapan, sesuai tabel di atas. Siswa kelas IX yang sudah belajar persamaan kuadrat bisa menyelesaikannya secara aljabar: $n^2 - 3n - 40 = 0$ terfaktor menjadi $(n-8)(n+5) = 0$, dan akar negatifnya dibuang karena banyak sisi tidak mungkin negatif.

Sebaliknya, tidak semua bilangan bisa menjadi banyaknya diagonal. Tidak ada segi banyak yang mempunyai tepat 10 diagonal: segi enam memberi 9 dan segi tujuh memberi 14, jadi 10 terlewati begitu saja. Menanyakan "bilangan mana saja yang mungkin" adalah pertanyaan lanjutan yang bagus untuk siswa yang selesai lebih dulu.

Satu catatan kejujuran: pembahasan di atas mengandaikan segi banyaknya cembung, seperti semua gambar di artikel ini, sehingga setiap diagonal terletak di dalam bangun. Pada segi banyak cekung, ada pasangan titik sudut yang ruas garis penghubungnya jatuh di luar bangun, dan di situlah definisi diagonal mulai perlu dibicarakan lebih hati-hati. Untuk materi Fase D, bangun cembung adalah panggung utamanya, tetapi menyebut batas berlakunya rumus adalah bagian dari mengajarkannya dengan benar.

## Penutup

Materi ini duduk di elemen Geometri Fase D, tetapi cara berpikirnya meminjam dari Aljabar: amati kasus kecil, temukan pola, lalu tuliskan pola itu sebagai rumus umum yang alasannya bisa dijelaskan. Rumus $\frac{n(n-3)}{2}$ menyimpan dua keputusan di dalamnya — kurangi tiga karena diri sendiri dan dua tetangga terlarang, bagi dua karena setiap diagonal terhitung dari kedua ujungnya.

Jadi lain kali ada siswa yang menjawab segi enam punya delapan belas diagonal, saya tidak langsung menyalahkan. Cara menghitungnya sebenarnya sudah setengah jalan menuju rumus yang benar; ia hanya belum menyadari bahwa setiap garis yang ia hitung mempunyai dua ujung. Tugas Pak Guru tinggal menunjukkan ujung yang satunya.
