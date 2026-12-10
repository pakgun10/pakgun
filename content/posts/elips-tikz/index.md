---
title: "Dua Fokus, Satu Jumlah yang Tetap: Menggambar Elips dengan TikZ"
date: 2026-12-10T20:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Elips sering dilewatkan di kelas SMP, padahal ia lahir dari satu aturan sederhana: jumlah jarak dua fokus selalu tetap. Cerita mengajarkan elips dengan benang, papan paku, dan TikZ yang jujur pada geometrinya."
featuredImage: "featured-image.png"
tags: ["Elips", "TikZ", "Geometri", "Kelas IX"]
categories: ["Matematika"]

math:
  enable: true
---

Elips itu curang sedikit di buku paket kami. Ia muncul di bagian lampiran, satu halaman pendek, seolah hanya perlu diketahui bahwa "elips itu seperti lingkaran yang digeletakkan". Anak-anak menghafal bentuknya, lalu lupa. Tidak ada soal yang menagih pemahamannya, dan tidak ada guru yang menagih soalnya.

Saya pun dulu begitu, sampai satu kejadian kecil mengubahnya. Waktu mengawal kelompok projek kelas IX membuat poster tata surya, seorang murid bernama Rahma berdiri lama di depan poster mereka. Orbit Mars yang dia gambar kok tidak bulat, katanya, padahal di buku sains tertulis orbit planet berbentuk elips. Dia sudah mencoba menggambar "lingkaran gepeng" tapi hasilnya terlihat asal-asalan: satu sisi gendut, satu sisi kurus. "Elips yang benar itu seperti apa sih, Pak?" Pertanyaan itu yang akhirnya membawa elips masuk ke pelajaran matematika saya.

<!--more-->

## Definisi yang lahir dari benang

Sebelum bicara rumus, saya bawa benda sederhana ke kelas: papan paku kecil, dua paku, dan sepotong benang yang ujung-ujungnya diikat menjadi satu gelang. Dua paku saya tancapkan di papan, jaraknya misalnya $c = 6$ cm. Benang dengan panjang total $2a = 16$ cm saya selipkan mengelilingi kedua paku. Lalu saya tarik benang dengan pensil sampai kencang, dan menggerakkannya sambil menjaga tali tetap tegang.

Pensil itu menggambar sebuah kurva mulut yang tertutup. Itulah elips.

Dan definisinya pun terbaca langsung dari tali: setiap titik pada kurva itu berjarak ke paku pertama ditambah jaraknya ke paku kedua, dan jumlahnya **selalu sama** — sepanjang benang, tidak lebih tidak kurang. Dua paku itu kita sebut **fokus**, dan itulah makna sesungguhnya dari elips:

$$\text{jumlah jarak ke dua fokus} = 2a = \text{tetap.}$$

Kelas saya langsung menangkap inti dari aktivitas ini: lingkaran adalah kasus istimewa ketika kedua paku ditancapkan di titik yang sama. Satu fokus, jaraknya selalu sama, terbentuklah lingkaran. Elips muncul ketika kita "memisahkan" fokus itu. Tidak ada rumus baru yang perlu dihafal lebih dulu; yang ada adalah satu perjanjian tentang jumlah jarak.

## Menerjemahkan benang ke koordinat

Baru setelah aktivitas tali, saya pindah ke bidang koordinat. Elips dengan pusat di titik asal, sumbu besar sepanjang $2a$ mendatar, dan sumbu kecil sepanjang $2b$ tegak, memiliki persamaan:

$$\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1, \qquad a > b.$$

Kedua fokus terletak di sumbu x, masing-masing berjarak $c$ dari pusat dengan hubungan yang bisa kita cari bersama dari definisi tali. Titik paling kanan elips, $(a, 0)$, berjarak $a-c$ ke fokus kiri dan $a+c$ ke fokus kanan. Jumlahnya jelas $2a$ — persis panjang benang. Titik puncak atas, $(0, b)$, berjarak sama ke kedua fokus karena simetri, yaitu $\sqrt{b^2 + c^2}$ masing-masing. Jumlahnya juga harus $2a$:

$$2\sqrt{b^2 + c^2} = 2a \quad\Longrightarrow\quad b^2 + c^2 = a^2.$$

Hubungan ini saya biarkan murid menemukannya sendiri dari dua titik tersebut, bukan saya turunkan di papan sambil mereka mencatat. Nilai tambahnya besar: ketika nanti di SMA mereka bertemu persamaan elips lagi, ada benang dan paku yang bisa mereka panggil balik dari ingatan.

## Menggambar elips yang jujur dengan TikZ

Di sinilah TikZ masuk. Kalau saya menyuruh murid menggambar "lingkaran gepeng" dengan bebas, hasilnya seperti poster Rahma: bentuk yang terlihat elips tapi tidak menjamin apa-apa. Elips hasil garpu tangan tidak bisa saya pakai untuk menagih penalaran, misalnya soal "di manakah titik pada elips yang berjarak terjauh dari fokus kiri?"

Berikut inti kode yang saya pakai untuk menggambar elips beserta kedua fokus dan segmen jarak dari satu titik sembarang $P$:

```latex
\begin{tikzpicture}[scale=1.05]
  % lingkaran acuan (dashed): a = 4
  \draw[black!50, dashed, thin] (0,0) circle (4);
  % elips: a = 4, b = 2.5
  \draw[white, very thick] (0,0) ellipse (4 and 2.5);
  % fokus: c = sqrt(a^2 - b^2) ~= 2.65
  \fill[acc] (-2.65,0) circle (2.2pt);
  \fill[acc] (2.65,0) circle (2.2pt);
  % titik P pada elips (parameter 50 derajat)
  \coordinate (P) at ({4*cos(50)},{2.5*sin(50)});
  \draw[acc, thick] (P) -- (-2.65,0);
  \draw[acc, thick] (P) -- (2.65,0);
\end{tikzpicture}
```

Tiga hal yang selalu saya tekankan saat mengajarkan potongan kode ini. Pertama, perintah `ellipse (4 and 2.5)` menerima **dua jari-jari**: setengah sumbu besar dan setengah sumbu kecil, bukan panjang sumbunya. Murid yang menulis `ellipse (8 and 5)` karena mengira itu panjang total akan mendapat elips dua kali terlalu gendut. Kedua, posisi fokus tidak saya tulis asal: ia dihitung dari $c = \sqrt{a^2 - b^2} = \sqrt{16 - 6{,}25} \approx 2{,}65$. Kalau saya menggambar fokus di $x = 3$ untuk elips ini, gambarnya berbohong — fokusnya akan keluar dari tempat seharusnya, dan murid yang mengukur sendiri akan menemukan bahwa jumlah $r_1 + r_2$ tidak lagi tetap. Ketiga, titik $P$ dihitung dengan parameter $(4\cos 50°,\ 2.5\sin 50°)$, jadi ia dijamin benar-benar terletak pada elips, bukan ditebak-tebak lalu "kira-kira nyambung".

Hasil render lengkapnya seperti ini:

![Elips dengan a = 4 dan b = 2,5, kedua fokus, serta segmen r1 dan r2 dari titik P — dijamin $r_1 + r_2 = 2a$](diagram-elips.png)

Gambar di atas bukan ilustrasi bebas: lingkaran putus-putus berjari-jari $a$ sengaja saya gambar sebagai acuan, supaya terlihat bahwa elips "diikat" di dalam lingkaran itu dan menyentuhnya di empat titik, yakni $(\pm a, 0)$ dan $(0, \pm b)$.

## Menagih pemahaman lewat gambar

Potensi tanya-jawab dari satu gambar ini ternyata besar. Saya pernah meminta murid, hanya dengan melihat gambar, memperkirakan di titik mana $r_1$ paling panjang. Jawaban yang muncul biasanya "di atas, di puncak", karena terlihat paling tinggi. Padahal dari definisi benang, $r_1$ paling panjang justru di ujung kanan, titik $(a, 0)$, saat titik itu sedekat mungkin ke fokus kanan sehingga sisanya — panjang benang yang tersisa — jatuh semua ke jarak ke fokus kiri. Perdebatan singkat yang lahir dari gambar ini menyentuh penalaran yang tidak bisa dinagihkan dari hafalan rumus.

Latihan lanjutannya sederhana tapi menagih konsistensi gambar: berikan $a = 5$ dan $b = 3$, minta murid menghitung $c$, menggambar elipsnya di kertas berpetak, menandai kedua fokus, lalu memverifikasi dengan penggaris bahwa $r_1 + r_2$ di dua titik berbeda memberi hasil yang sama. Penggaris di sini bukan penurunan derajat; ia alat untuk menagih janji definisi. Kalau dua pengukuran meleset jauh, salah satu ada di gambar atau di hitungan, dan menemukan yang mana adalah latihan berpikir yang sesungguhnya.

## Penutup: bentuk yang selama ini dilewatkan

Saya tidak menuntut elips masuk inti kurikulum SMP. Tetapi pengalaman kecil dengan benang dan paku ini mengingatkan saya bahwa banyak bentuk geometri kita lewatkan bukan karena terlalu sulit, melainkan karena tidak pernah ada yang memperlihatkan aturan mainnya. Elips punya aturan yang sangat manusiawi: dua titik, satu tali, satu janji tentang jumlah yang tetap. Setelah aturan itu terasa di tangan, persamaannya di bidang koordinat bukan lagi hafalan, melainkan catatan rapi dari sesuatu yang sudah pernah digambar.

Dan untuk Rahma, orbit Mars di posternya akhirnya digambar ulang — kali ini dengan dua paku, sepotong benang, dan keyakinan bahwa bentuk yang ia gambar punya alasan.

> 📎 **Berkas TikZ lengkap:** [elips.tex](tex/elips.tex) — siap kompilasi (butuh paket `tikz`).
