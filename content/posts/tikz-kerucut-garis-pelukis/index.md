---
title: "Garis Pelukis, Tinggi, dan Jari-jari: Menggambar Kerucut dengan TikZ"
date: 2026-12-07T00:01:00+07:00
draft: false
authors: ["Gunanto"]
description: "Siswa hafal rumus luas selimut kerucut, tapi sering tidak tahu garis pelukis itu yang mana. Dengan TikZ, tiga garis kerucut — r, t, dan s — bisa digambar jujur beserta segitiga siku-siku yang tersembunyi di dalamnya."
featuredImage: "featured-image.webp"
tags: ["TikZ", "kerucut", "bangun ruang sisi lengkung", "garis pelukis", "kelas IX"]
categories: ["Matematika"]
math:
  enable: true
---

Di kelas IX, ketika sampai di bangun ruang sisi lengkung, saya selalu menemui momen yang sama. Saya menulis rumus luas selimut kerucut, $L = \pi r s$, di papan tulis. Tangan-tangan mencatat dengan rapi. Lalu saya bertanya, "s ini apa?" Hening. Ada yang menjawab "sisi", ada yang menebak "selimut". Padahal $s$ itu garis pelukis — garis dari puncak kerucut ke tepi alasnya, menyusuri selimut. Rumusnya dihafal, bendanya tidak pernah benar-benar dilihat.

Masalahnya sering bermula dari gambar. Di buku, kerucut digambar sebagai segitiga dengan alas melengkung. Garis pelukisnya memang sisi segitiga itu, tetapi tidak ada yang menandainya sebagai $s$. Tingginya tidak digambar sama sekali, atau digambar tanpa tanda siku, sehingga siswa mengira tinggi sama dengan garis pelukis. Begitu soal memberi jari-jari dan tinggi lalu meminta luas selimut, siswa memasukkan tinggi ke tempat $s$. Jawabannya rapi, salah, dan mereka tidak tahu di mana salahnya.

Saya akhirnya memutuskan: sebelum menghitung apa pun, gambar dulu kerucutnya dengan benar — dengan tiga garis yang masing-masing punya nama dan peran. Dan karena gambar di papan tulis mudah miring, saya membuatnya dengan TikZ.

<!--more-->

## Tiga garis, tiga peran

Sebuah kerucut ditentukan oleh tiga ukuran. Jari-jari alas $r$: jarak dari pusat alas ke tepinya. Tinggi $t$: jarak tegak lurus dari puncak ke pusat alas. Garis pelukis $s$: jarak dari puncak ke tepi alas, menyusuri selimut kerucut.

Ketiganya tidak berdiri sendiri. Ambil tiga titik — pusat alas, puncak, dan satu titik di tepi alas — ketiganya membentuk segitiga siku-siku yang tersembunyi di dalam kerucut. Siku-sikunya ada di pusat alas, karena tinggi berdiri tegak lurus pada alas. Kaki-kakinya adalah $r$ dan $t$, sedangkan sisi miringnya adalah $s$. Maka berlaku

$$s^2 = r^2 + t^2 \qquad \text{atau} \qquad s = \sqrt{r^2 + t^2}.$$

Kalimat ini mengubah cara siswa mengerjakan soal. Garis pelukis bukan ukuran yang harus ditunggu dari soal — dia bisa dihitung. Kalau soal memberi $r = 3$ cm dan $t = 4$ cm, maka $s = \sqrt{3^2 + 4^2} = \sqrt{25} = 5$ cm. Tripel 3-4-5 yang sudah mereka kenal dari Pythagoras muncul lagi, kali ini di dalam kerucut. Luas selimutnya pun langsung ketemu: $L = \pi r s = \pi \cdot 3 \cdot 5 = 15\pi$ cm$^2$, sekitar $47{,}1$ cm$^2$.

## Menggambar kerucut dengan TikZ

Alas kerucut saya gambar sebagai elips. Separuh belakang elips saya buat putus-putus, karena bagian itu tersembunyi di balik badan kerucut; separuh depan digambar penuh. Puncak saya letakkan tepat di atas pusat alas, lalu dua garis pelukis ditarik dari puncak ke ujung kiri dan kanan elips:

```tex
\begin{tikzpicture}[scale=1.1]
  % pusat alas O, jari-jari 3, tinggi 4
  \coordinate (O) at (0,0);
  \coordinate (P) at (0,4);
  \coordinate (K) at (-3,0);
  \coordinate (R) at (3,0);
  % alas: busur belakang (atas) putus-putus, busur depan (bawah) penuh
  \draw[dashed] (R) arc (0:180:3 and 1);
  \draw[thick] (K) arc (180:360:3 and 1);
  % dua garis pelukis dari puncak ke tepi alas
  \draw[thick] (P) -- (K);
  \draw[thick] (P) -- (R);
  % tinggi: garis putus-putus dari puncak ke pusat alas
  \draw[dashed, thick, orange!80!black] (P) -- (O);
  % jari-jari: dari pusat alas ke tepi kanan
  \draw[thick, blue!70!black] (O) -- (R);
  % tanda siku di pusat alas: tinggi tegak lurus alas
  \draw ($(O)+(0.3,0)$) -- ($(O)+(0.3,0.3)$) -- ($(O)+(0,0.3)$);
  % label
  \node[above] at (P) {$P$};
  \node[below] at (O) {$O$};
  \node[left] at ($(P)!0.5!(O)$) {$t$};
  \node[below] at ($(O)!0.5!(R)$) {$r$};
  \node[right] at ($(P)!0.55!(R)$) {$s$};
\end{tikzpicture}
```

Ada tiga keputusan kecil di gambar ini yang sengaja saya buat. Pertama, tinggi digambar putus-putus karena dia berada di dalam kerucut — garis yang tidak terlihat dari luar. Kedua, garis pelukis digambar penuh karena dia memang sisi luar kerucut, yang bisa diraba. Ketiga, tanda siku kecil di pusat alas. Tanda itu tidak mengubah garisnya sedikit pun, tetapi dia menyatakan janji: tinggi ini berdiri tegak, bukan sekadar garis yang "kira-kira tegak".

Satu catatan teknis: perintah `arc` pada elips memakai sudut mulai dan sudut akhir, dan titik awalnya harus cocok dengan sudut itu. Busur belakang (separuh atas elips) dimulai dari titik kanan, `arc (0:180:3 and 1)`; busur depan (separuh bawah) dimulai dari titik kiri, `arc (180:360:3 and 1)`. Kalau keduanya dimulai dari titik yang sama atau sudutnya tertukar, separuh elipsnya bertumpuk dan kerucutnya terlihat seperti mangkuk terbalik. Saya pernah salah sekali, dan siswa yang pertama kali menyadarinya.

## Segitiga yang tersembunyi di dalam kerucut

Gambar kerucut di atas bagus untuk mengenal bentuknya, tetapi untuk menghitung saya butuh gambar kedua: segitiga siku-siku yang tadi saya sebut, digambar lepas dari kerucutnya. Segitiga dengan kaki $r = 3$ dan $t = 4$, sisi miring $s = 5$:

```tex
\begin{tikzpicture}[scale=0.9]
  \coordinate (O) at (0,0);
  \coordinate (P) at (0,4);
  \coordinate (R) at (3,0);
  \draw[thick] (O) -- (P) -- (R) -- cycle;
  % tanda siku di O
  \draw ($(O)+(0.35,0)$) -- ($(O)+(0.35,0.35)$) -- ($(O)+(0,0.35)$);
  \node[below] at (O) {$O$};
  \node[above] at (P) {$P$};
  \node[below] at (R) {$R$};
  \node[left] at ($(O)!0.5!(P)$) {$t = 4$};
  \node[below] at ($(O)!0.5!(R)$) {$r = 3$};
  \node[above right] at ($(P)!0.5!(R)$) {$s = 5$};
\end{tikzpicture}
```

Dua gambar ini saya letakkan berdampingan di lembar kerja: kerucut di kiri, segitiganya di kanan. Siswa yang melihat keduanya tidak lagi bertanya "kenapa $s$ dihitung dengan Pythagoras?" — mereka sudah melihat segitiganya sendiri. Dan ketika soal berikutnya memberi $r = 6$ cm dan $t = 8$ cm, mereka menghitung $s = \sqrt{6^2 + 8^2} = 10$ cm tanpa saya suruh, lalu luas selimutnya $L = \pi \cdot 6 \cdot 10 = 60\pi$ cm$^2$.

## Dua kesalahan yang paling sering saya lihat

Kesalahan pertama: memakai tinggi sebagai garis pelukis. Soal memberi $r = 3$ dan $t = 4$, siswa langsung menghitung $L = \pi \cdot 3 \cdot 4 = 12\pi$. Angkanya masuk akal, rumusnya benar, tetapi $s$-nya keliru. Begitu saya minta mereka menunjuk garis $s$ pada gambar kerucut, mereka berhenti — karena garis yang mereka pakai ternyata garis $t$ yang berdiri di tengah, bukan garis miring di tepi.

Kesalahan kedua: memakai diameter sebagai jari-jari. Soal memberi diameter alas $12$ cm, siswa memasukkan $12$ ke rumus. Hasilnya dua kali lipat dari yang benar. Di gambar TikZ, jari-jari saya gambar dari pusat ke tepi — bukan dari tepi ke tepi — supaya bedanya terlihat sebelum mereka menghitung.

Kedua kesalahan ini sama-sama tidak terlihat dari jawaban akhirnya. Keduanya hanya ketahuan kalau siswa diminta menunjuk garisnya di gambar. Itulah sebabnya saya bersikeras menggambar dulu: gambar yang benar membuat kesalahan tidak punya tempat bersembunyi.

## Penutup

Kerucut bukan bangun yang sulit. Yang sulit adalah membedakan tiga garis yang namanya mirip dan perannya berbeda. Sekali siswa melihat ketiganya — $r$ yang mendatar, $t$ yang tegak, $s$ yang miring — dan melihat segitiga siku-siku yang mengikat ketiganya, rumus luas selimut berhenti menjadi hafalan. Dia menjadi kesimpulan.

Minggu lalu, seorang siswa yang dulu selalu tertukar antara $t$ dan $s$ mengerjakan soal kerucut sambil menunjuk gambar di lembarnya, "Pak, yang miring ini dulu dicari, baru dikali." Dia tidak sedang menghafal langkah. Dia sedang membaca gambar. Dan bagi saya, itulah gunanya TikZ di kelas: bukan supaya gambarnya bagus, melainkan supaya gambarnya jujur — dan kejujuran itu yang akhirnya menolong siswa menghitung dengan benar.

> 📎 **Berkas TikZ lengkap:** [tikz-kerucut-garis-pelukis.tex](tex/tikz-kerucut-garis-pelukis.tex) — dokumen siap kompilasi (butuh paket `tikz`). Silakan ganti angka-angkanya untuk dokumen Anda sendiri.
