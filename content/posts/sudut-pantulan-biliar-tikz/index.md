---
title: "Sudut Pantulan dan Meja Biliar: Ketika Papan Tulis Berubah Jadi Meja Main"
date: 2026-12-07T16:30:00+07:00
draft: false
authors: ["Gunanto"]
description: "Mengajarkan sudut datang sama dengan sudut pantul lewat soal meja biliar, lalu menggambarnya dengan TikZ supaya klaim itu bisa dilihat, bukan sekadar dihafal."
featuredImage: "featured-image.png"
tags: ["TikZ", "geometri", "refleksi", "sudut", "media pembelajaran"]
categories: ["Matematika"]
math:
  enable: true
---

Di kelas IX, materi transformasi — khususnya refleksi — sering berhenti di level yang terlalu aman. Cermin kelas, lipatan kertas, sumbu koordinat. Semuanya bagus, dan sebagian sudah pernah saya tulis di sini. Tapi tahun ini saya ingin soal refleksi terasa punya *kepentingan*, bukan cuma latihan menggambar. Lalu saya ingat sebuah soal klasik yang dulu pernah saya baca di buku olimpiade: bola biliar yang memantul di tepi meja. Di situlah sudut datang dan sudut pantul bukan sekadar definisi yang dihafal — dia jadi satu-satunya cara menyelesaikan soal.

Saya coba di dua kelas, dan reaksinya berbeda dari yang saya bayangkan. Ada murid yang langsung teringat meja biliar di rumah pamannya; ada juga yang sama sekali tidak kenal permainan itu. Kelas saya di Punggur tidak persis dekat dengan meja biliar, jadi saya jujur sejak awal: "Bapak tidak mengira kalian main biliar tiap hari. Anggap saja ini permainan di layar HP kalian — bola bergerak lurus, kalau kena tepi dia mantul." Sekali saya sebut "layar HP", semua kepala mengangguk. Game *breakout* atau *pool* digital ternyata pengalaman yang lebih dekat daripada meja biliar sungguhan.

<!--more-->

## Soalnya, dan kenapa soal ini jujur

Soal yang saya tulis di papan sederhana. Sebuah meja persegi panjang. Bola ada di titik $A$, dan saya minta bola itu, setelah memantul sekali di dinding kanan, masuk ke lubang di titik $B$ di pojok. Garis lurus dari $A$ ke $B$ ternyata tidak mungkin, karena di antara mereka ada dinding. Pertanyaannya: di titik $P$ mana di dinding bola harus dipantulkan?

Yang saya suka dari soal ini: dia tidak membohongi siswa. Soal banyak yang memaksakan konteks yang tidak masuk akal — "Si Budi membeli 37 semangka" — tapi bola yang mantul itu nyata, bisa dibayangkan, bahkan bisa dicoba dengan jari di meja kelas. Ketika saya menggelindingkan bola kertas kecil di arah tertentu dan dia memantul di tepi papan tulis, sepuluh pas mata mengikuti jalurnya dengan serius. Bola memantul dengan cara yang punya *aturan*.

Dan aturan itulah yang kita datangkan sebagai matematika. Sudut datang sama besar dengan sudut pantul. Tapi di kelas ini saya menolak langsung menuliskan kalimat itu. Saya tanya dulu: "Kira-kira, kalau sudut datangnya besar, pantulannya besar atau kecil?" Semua menjawab "besar juga" — karena itu memang terasa dari pengalaman bermain. Bagus. Sekarang tugas matematika hanya satu: menjadikan intuisi itu *presisi*, dan menghitung $P$-nya.

## Tipu daya klasik: cermin di luar meja

Momen favorit saya di pelajaran itu adalah ketika seorang siswa, Deva, menemukan ide cermin sebelum saya jelaskan. Untuk menentukan $P$, kita tidak perlu menebak-nebak. Triknya: cerminakan titik $B$ terhadap dinding kanan, sebut saja bayangannya $B'$. Garis lurus dari $A$ menuju $B'$ akan memotong dinding tepat di titik $P$ yang dicari. Kenapa? Karena jarak $P$ ke $B$ sama dengan jarak $P$ ke $B'$ — pantulan menjaga jarak — sehingga $A$, $P$, dan $B$ membentuk lintasan terpendek yang mematuhi aturan sudut.

Kalau ditulis dengan formalisme, itu adalah sifat refleksi: jarak ke sumbu cermin tidak berubah,

$$PB' = PB.$$

Sehingga garis $APB'$ lurus berarti sudut datang di $P$ sama besar dengan sudut pantulnya, kedua-duanya kita sebut $\alpha$. Deva bahkan menemukannya lebih sederhana lagi: "Pak, kayanya harus melalui titik yang 'jalan paling pendek'." Ya — masalah bola biliar ini memang masalah jalur terpendek yang menyentuh dinding, satu keluarga dengan soal-soal jalur yang pernah saya bahas di artikel lain.

Saat Deva menjelaskan di depan kelas, ada jeda panjang. Lalu seorang siswi di baris belakang berkata pelan, "Oh, jadi dindingnya itu kayak cermin." Saya tidak menambah apa-apa. Kalimat itu lebih baik datang dari mereka daripada dari papan tulis saya.

## Menggambar lintasannya dengan TikZ

Di sini peran TikZ masuk, seperti biasa di tulisan saya: bukan sekadar membuat gambar cantik, tapi membuat gambar yang *berani dipertanggungjawabkan*. Gambar lintasan bola yang digambar asal di whiteboard sering keliru — sudut datang dan sudut pantulnya jelas beda besar, dan murid yang teliti akan kehilangan kepercayaan pada gambar. Dengan TikZ, saya bisa memastikan bahwa dinding di $(10,0)$–$(10,6)$, titik pantul di $(9.75,\,2.5)$, dan sudut $\alpha$ di kedua sisi dinding memang digambar dari koordinat yang sama.

Potongan inti kodenya seperti ini:

```latex
% lintasan: A -> P (dinding kanan) -> Q (dinding atas) -> B
\draw[white,thick] (1.2,1.0) -- (9.75,2.5);
\draw[white,thick] (9.75,2.5) -- (4.0,5.75);
\draw[white,thick,->] (4.0,5.75) -- (0.9,2.6);
% penanda sudut datang = sudut pantul di P
\draw[aksel,thick] (8.75,2.15) arc[start angle=180,end angle=149,radius=1.0];
\draw[aksel,thick] (9.75,3.5) arc[start angle=90,end angle=59,radius=1.0];
% cerminan B' di luar dinding kanan
\draw[abu,dashed,thin] (9.75,2.5) -- (13.0,3.9);
```

Hasilnya seperti di bawah ini — dan ini bagian yang paling saya sukai: pada gambar, busur $\alpha$ di sisi dalam meja dan busur $\alpha$ di sisi luar dinding (arah $B'$) benar-benar sama besar, karena keduanya lahir dari perhitungan, bukan dari tangan saya yang sedang buru-buru.

![Lintasan bola dari $A$ memantul di $P$ (dinding kanan), lalu ke $Q$ (dinding atas), menuju $B$. Garis putus-putus menunjukkan cerminan $B'$ dan jarak $PB'$ yang sama dengan $PB$.](sudut-pantulan-biliar-tikz.png)

Ada satu hal kecil yang saya perhatikan ketika memilih titik-titiknya. Koordinat $A=(1.2,\,1.0)$ dan $P=(9.75,\,2.5)$ sengaja dipilih supaya gradien $AP$ tidak terlalu landai — kalau landai, busur sudutnya jadi sempit dan sulit dilihat. Ini pelajaran yang sama seperti saat saya menggambar segitiga: gambar yang bagus untuk mengajar bukan gambar yang *indah*, tapi gambar yang fitur matematikanya jelas kelihatan.

## Dari gambar ke perhitungan, dan kembali ke gambar

Pada pertemuan kedua, saya menaikkan tingkatannya: titik $A$, titik lubang $B$, dan ukuran meja diberi angka konkret, misalnya meja $9\times 4$ (dalam "satuan ubin"), $A$ di $(1,1)$, $B$ di $(8,3)$, dan dinding kanan di $x=9$. Murid diminta menghitung koordinat $P$ dengan ide cermin: $B'$ adalah $(10,3)$ — dipantulkan terhadap $x=9$ — lalu garis dari $A$ ke $B'$ dicari persamaannya. Mereka menemukan sendiri bahwa $P$ jatuh di $x=9$, $y=2$. Lalu tugas terakhir: buktikan di gambar TikZ, dengan koordinat yang baru saja mereka hitung, bahwa sudutnya memang sama.

Rantai ini — gambar → hitung → gambar lagi — yang paling saya jaga. Kalau perhitungan berhenti di angka $y=2$ tanpa kembali ke gambar, mereka cuma menyelesaikan soal. Kalau gambar TikZ-nya mereka buat sendiri dan busur sudutnya tampak sejajar, mereka *melihat* bahwa jawaban mereka masuk akal. Seorang siswa berkomentar sambil melihat hasil TikZ-nya, "Kalau saya salah hitung, gambar ini pasti miring, Pak." Tepat sekali. Gambar yang jujur adalah pemeriksa jawaban yang paling rendah hati.

## Yang saya refleksikan setelah dua pertemuan

Pertama, konteks tidak harus akrab secara fisik; cukup akrab secara pengalaman. Meja biliar tidak ada di rumah mereka, tapi bola yang mantul di tepi layar HP ada di kepala semua orang. Pilih konteks yang masuk ke ingatan itu.

Kedua, soal refleksi ternyata lebih kuat kalau dia punya *konsekuensi*. Siswa tidak mencari titik $P$ karena disuruh; dia mencari $P$ karena kalau salah, bola tidak masuk lubang. Ada benang merah dengan soal-soal terbuka yang pernah saya coba: siswa bekerja serius ketika ada hal yang "menunggu" jawabannya.

Ketiga, TikZ di soal ini bukan dekorasi. Gambar dengan sudut yang sebenarnya sama besar membuat properti pantulan bisa diklaim dan dicek, dan siswa bisa menyalin logikanya untuk membuat soal biliar versi mereka sendiri. Beberapa bahkan menambahkan dinding kedua dan membuat bola mantul dua kali — persis ke arah soal meja biliar klasik yang lebih menantang.

Kalau Bapak/Ibu ingin mencoba di kelas, berkas lengkapnya sudah saya siapkan di bawah. Mulailah dari gambar, tanyakan dulu "kira-kira di mana P-nya?" sebelum menghitung — letak menebak dulu itu ternyata membuat mereka jauh lebih teliti saat menghitung.

> 📎 **Berkas TikZ lengkap:** [sudut-pantulan-biliar-tikz.tex](tex/sudut-pantulan-biliar-tikz.tex) — siap kompilasi (butuh paket `tikz`).
