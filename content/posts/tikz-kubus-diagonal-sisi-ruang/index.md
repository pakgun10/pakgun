---
title: "Dua Diagonal yang Sering Tertukar: Menggambar Kubus dengan TikZ"
date: 2026-12-07T16:01:00+07:00
draft: false
authors: ["Gunanto"]
description: "Siswa sering menukar diagonal sisi dengan diagonal ruang kubus — keduanya miring, tapi yang satu tetap di permukaan dan yang satu menembus isi kubus. Dengan TikZ, keduanya bisa digambar jujur beserta segitiga siku-siku yang membuktikan rumusnya."
featuredImage: "featured-image.webp"
tags: ["TikZ", "kubus", "diagonal sisi", "diagonal ruang", "bangun ruang", "kelas VIII"]
categories: ["Matematika"]
math:
  enable: true
---

Di kelas VIII, saat sampai di kubus, saya selalu membuka dengan satu gambar di papan tulis: sebuah kubus $ABCD.EFGH$, lalu satu garis dari $A$ ke $G$. "Garis apa ini?" tanya saya. "Diagonal ruang, Pak," jawab seorang murid dari baris tengah, yakin sekali. Saya menggambar garis kedua, dari $A$ ke $C$. "Kalau yang ini?" Hening sejenak. "Diagonal ruang juga, Pak?" jawab yang lain, tidak kalah yakin.

Dua garis, dua jawaban yang sama — padahal yang satu diagonal ruang dan yang satu bukan. Keduanya sama-sama miring. Keduanya sama-sama bukan rusuk. Bedanya hanya satu: yang satu tetap berjalan di atas permukaan kubus, yang satu menembus isi kubus. Selama gambarnya tidak jujur — tidak ada beda warna, tidak ada keterangan mana garis yang di permukaan dan mana yang di dalam — siswa hanya bisa menebak. Dan tebakan yang salah di sini mahal: rumus yang dipakai ikut salah.

<!--more-->

## Kubus ABCD.EFGH: namanya dulu yang beres

Sebelum menggambar, saya selalu membereskan nama dulu. Kubus $ABCD.EFGH$ punya delapan titik sudut dan dua belas rusuk. Hurufnya dibaca berurutan: $ABCD$ adalah sisi depan — $A$ kiri bawah, $B$ kanan bawah, $C$ kanan atas, $D$ kiri atas. Lalu $EFGH$ adalah sisi belakang, masing-masing tepat di belakang pasangannya: $E$ di belakang $A$, $F$ di belakang $B$, $G$ di belakang $C$, $H$ di belakang $D$.

Aturan ini saya ulang setiap kali, karena sebagian besar kesalahan diagonal berawal dari nama yang tertukar. Siswa yang menulis $AG$ padahal maksudnya $AC$ tidak sedang salah menghitung — dia salah menunjuk. Begitu nama titiknya benar, separuh soal diagonal sudah selesai.

## Menggambar kubus yang jujur

Di TikZ, saya menggambar sisi depannya dulu sebagai persegi utuh, lalu sisi belakangnya digeser sedikit ke kanan atas. Tiga rusuk yang tersembunyi — $AE$, $EF$, dan $EH$, ketiganya bertemu di titik $E$ — saya gambar putus-putus. Sisanya garis penuh.

```latex
\coordinate (A) at (0,0);
\coordinate (B) at (4,0);
\coordinate (C) at (4,4);
\coordinate (D) at (0,4);
\coordinate (E) at (1.6,0.9);
\coordinate (F) at (5.6,0.9);
\coordinate (G) at (5.6,4.9);
\coordinate (H) at (1.6,4.9);
% sisi depan utuh
\draw[thick] (A) -- (B) -- (C) -- (D) -- cycle;
% sisi belakang dan rusuk penghubung yang terlihat
\draw[thick] (B) -- (F) -- (G) -- (C);
\draw[thick] (D) -- (H) -- (G);
% tiga rusuk tersembunyi, bertemu di E
\draw[dashed, thick] (A) -- (E);
\draw[dashed, thick] (E) -- (F);
\draw[dashed, thick] (E) -- (H);
```

Satu detail yang sering saya tekankan: pergeseran sisi belakang jangan sama besar ke kanan dan ke atas. Kalau geserannya $(1{,}3; 1{,}3)$, titik $A$, $C$, dan $G$ jatuh pada satu garis lurus di gambar — diagonal sisi dan diagonal ruang jadi bertumpuk dan tidak bisa dibedakan. Dengan geseran $(1{,}6; 0{,}9)$ keduanya tetap terpisah dan mata bisa mengikuti masing-masing garis sampai ujungnya.

## Diagonal sisi: garis miring yang tetap di satu sisi

Diagonal sisi adalah garis yang menghubungkan dua titik sudut pada satu sisi yang sama. Pada sisi depan $ABCD$, diagonalnya adalah $AC$ dan $BD$. Pada sisi atas $DCGH$, diagonalnya $DG$ dan $CH$. Setiap sisi punya dua diagonal, kubus punya enam sisi, jadi seluruhnya ada dua belas diagonal sisi — semuanya sama panjang.

```latex
% diagonal sisi AC pada sisi depan, warna biru
\draw[thick, blue!70!black] (A) -- (C);
```

Panjangnya mudah dicari karena $AC$ adalah sisi miring segitiga siku-siku $ABC$, dengan $AB$ dan $BC$ sama-sama rusuk kubus. Kalau rusuknya $s$, maka $AC^2 = s^2 + s^2 = 2s^2$, sehingga $AC = s\sqrt{2}$. Untuk kubus dengan rusuk $6$ cm, diagonal sisinya $6\sqrt{2}$ cm, kira-kira $8{,}49$ cm. Lebih panjang dari rusuk, tapi tidak jauh — dan justru di situlah jebakannya, seperti yang akan saya ceritakan di bawah.

## Diagonal ruang: satu garis menembus isi kubus

Diagonal ruang menghubungkan dua titik sudut yang berseberangan melalui bagian dalam kubus. Contohnya $AG$: dari $A$ di depan bawah, menembus isi kubus, sampai ke $G$ di belakang atas. Kubus hanya punya empat diagonal ruang — $AG$, $BH$, $CE$, dan $DF$ — dan keempatnya bertemu di satu titik: pusat kubus.

```latex
% diagonal ruang AG, menembus isi kubus, warna merah
\draw[thick, red!70!black] (A) -- (G);
```

Panjangnya tidak bisa dicari dengan satu kali Pythagoras, karena $AG$ bukan sisi miring segitiga yang sisi-sisinya rusuk. Dia sisi miring segitiga $ACG$: $AC$ adalah diagonal sisi yang baru saja kita hitung, $CG$ adalah rusuk, dan sudut di $C$ siku-siku karena rusuk $CG$ tegak lurus pada sisi depan. Maka $AG^2 = AC^2 + CG^2 = 2s^2 + s^2 = 3s^2$, sehingga $AG = s\sqrt{3}$. Untuk rusuk $6$ cm, diagonal ruangnya $6\sqrt{3}$ cm, kira-kira $10{,}39$ cm. Saya selalu menggambar segitiga $ACG$ ini secara terpisah, dalam keadaan rebah, supaya siswa melihat sendiri siku-siku di $C$ yang di gambar kubus tidak kelihatan.

## Dua jebakan yang paling sering muncul

Jebakan pertama: diagonal sisi dikira rusuk. Siswa melihat garis $AC$ yang miring, lalu menjawab panjangnya sama dengan rusuk, $6$ cm. Padahal $AC$ adalah sisi miring segitiga siku-siku — dia pasti lebih panjang dari kedua sisi tegaknya. Kalau jawabannya sama dengan rusuk, pasti ada yang keliru. Saya membiasakan siswa memeriksa dengan akal sehat dulu sebelum menghitung: diagonal sisi selalu lebih panjang dari rusuk.

Jebakan kedua: diagonal ruang dihitung dengan rumus diagonal sisi. Siswa yang sudah hafal $s\sqrt{2}$ memakainya untuk semua garis miring, termasuk $AG$. Hasilnya $6\sqrt{2}$ cm — salah, karena $AG$ menempuh jarak yang lebih jauh: dia melintasi diagonal sisi dulu, baru naik setinggi rusuk. Rumusnya $s\sqrt{3}$, bukan $s\sqrt{2}$. Cara mengingatnya sederhana: diagonal sisi menempuh dua arah, diagonal ruang menempuh tiga arah. Angka di dalam akar itu menghitung arahnya.

## Penutup

Kubus hanya punya dua macam diagonal, tetapi keduanya mengajarkan hal yang sama: nama yang tepat menentukan rumus yang tepat. Diagonal sisi tetap di permukaan dan panjangnya $s\sqrt{2}$; diagonal ruang menembus isi kubus dan panjangnya $s\sqrt{3}$. Kalau gambarnya jujur — rusuk tersembunyi putus-putus, diagonal sisi dan diagonal ruang beda warna, segitiga $ACG$ digambar rebah — siswa tidak perlu menghafal. Mereka tinggal melihat, lalu menghitung apa yang mereka lihat.

> 📎 **Berkas TikZ lengkap:** [kubus-diagonal-sisi-ruang.tex](tex/kubus-diagonal-sisi-ruang.tex) — dokumen siap kompilasi (butuh paket `tikz`). Silakan ganti angka-angkanya untuk dokumen Anda sendiri.
