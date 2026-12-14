---
title: "Fokus dan Direktris Parabola dengan TikZ: Definisi yang Jelas karena Jaraknya Terlihat"
date: 2026-12-13T16:30:00+07:00
draft: false
authors: ["Gunanto"]
description: "Mengajarkan parabola bukan dari rumus $y=ax^2$, tapi dari definisinya: kumpulan titik yang berjarak sama ke fokus dan ke direktris. Digambar jujur dengan TikZ."
featuredImage: "featured-image.png"
tags: ["TikZ","parabola","geometri analitik","konteks"]
categories: ["Matematika"]
math:
  enable: true
---

Parabola muncul pertama kali di kelas VIII lewat grafik fungsi kuadrat. Siswa menggambar titik-titiknya, menyambung dengan kurva mulus, mencari sumbu simetri, selesai. Tidak ada satu pun dari kegiatan itu yang menyebutkan kata *fokus* atau *direktris*. Memang tidak wajib di SMP, tapi musim ini saya mulai menyesali hal itu — bukan karena ingin mengajarkan konik secara resmi, melainkan karena saya sadar siswa saya memahami parabola hanya sebagai "gambar yang muncul kalau menjumlah $x^2$ dan $-5x$". Kurva itu muncul, tapi tidak punya alasan punya bentuk.

<!--more-->

## Kalau tanpa Definisi, Parabola Tinggal Gambar

Awalnya miskonsepsi ini tidak saya tangkap. Saat membahas grafik $y = x^2 - 4x + 3$, seorang siswa bertanya, "Bu, kenapa bentuknya melengkung ke atas? Kenapa bukan menurun dulu?" Saya jawab dengan cara yang biasa: "Karena koefisien $x^2$ positif." Dia mengangguk, tapi anggukan itu anggukan anak yang menghafal aturan, bukan yang melihat alasan. Parabola ke atas kalau $a > 0$, ke bawah kalau $a < 0$ — itu cuma papan rambu, bukan penjelasan.

Definisi geometris parabola justru menjawab rasa penasaran itu: **parabola adalah kumpulan titik-titik yang berjarak sama ke sebuah titik tetap (fokus) dan ke sebuah garis tetap (direktris)**. Definisi ini tidak menyebut persamaan sama sekali. Persamaan $y = ax^2$ adalah *hasil*, bukan *titik awal*. Ketika saya menyadari hal ini, saya langsung terpikir satu hal: definisi semacam ini tidak boleh dijelaskan lewat kata-kata saja. Anak harus *melihat* jaraknya. Dan kalau harus melihat, media yang paling jujur di tangan saya adalah TikZ.

## Gambar Pertama: Fokus, Direktris, dan Satu Titik P

Saya mulai dengan kasus paling sederhana: fokus di $F(1,0)$ dan direktris di garis $x = -1$. Untuk setiap titik $P$ yang berada di parabola, jarak $PF$ ke fokus harus sama dengan jarak $PL$ ke direktris, di mana $L$ adalah kaki tegak lurus dari $P$ ke direktris.

![Parabola dengan fokus $F(1,0)$ dan direktris $x=-1$. Segmen $PF$ dan $PL$ sama panjang.](parabola-fokus-direktris.png)

*Gambar 1. Definisi parabola: $PF = PL$ untuk titik $P$ di kurva, dengan $L$ proyeksi tegak lurus $P$ ke direktris.*

Gambar di atas dibuat dengan kode TikZ berikut (versi lengkap dan siap kompilasi ada di berkas lampiran bawah):

```latex
\begin{tikzpicture}[scale=1.6]
  \draw[aksen,very thick,variable=\t,domain=-2.35:2.35,samples=200]
    plot({\t*\t/2},{\t});   % y^2 = 4x => parabola dengan p=2
  \fill (1,0) circle (2.2pt) node[below]{$F(1,0)$};
  \draw (-1.6,-2.4)--(-1.6,3.6) node[above]{direktris $\ell:\,x=-1$};
  \fill (1.28,1.6) circle (2.2pt) node[above right]{$P$};
  \fill (-1,1.6) circle (2.2pt) node[left]{$L$};
  \draw[dashed] (1.28,1.6)--(1,0);
  \draw[dashed] (1.28,1.6)--(-1,1.6);
\end{tikzpicture}
```

Ada satu hal yang saya suka dari kode ini: kurvanya tidak "ditarik bebas". Ia digambar dari parametrisasi $\left(\tfrac{t^2}{2},\,t\right)$, yang memang persis kurva $y^2 = 4x$ — parabola dengan fokus di $(1,0)$ dan direktris $x = -1$. Jadi gambar itu tidak hanya *terlihat* seperti parabola; ia *memang* parabola, dalam arti matematis yang paling harfiah. Titik $P$ di $(1.28, 1.6)$ juga bukan tempelan: $1.6^2/2 = 1.28$, jadi dia benar-benar di kurva. Segmen $PF$ dan $PL$ yang digambar putus-putus punya panjang yang benar-benar sama. Gambar yang jujur beginilah yang ingin saya bisa di papan tulis setiap hari.

## Gambar Kedua: Lima Titik, Satu Prinsip

Setelah satu titik, siswa biasanya masih menganggap kebetulan. "Mungkin cuma titik itu yang kebetulan sama jaraknya." Maka saya tunjukkan lima titik sekaligus, masing-masing dengan dua segmen jaraknya:

![Lima titik di parabola, masing-masing berjarak sama ke fokus dan ke direktris.](parabola-setiap-titik.png)

*Gambar 2. Untuk setiap titik $P$ di kurva, $PF = PL$. Inilah yang membuat kurva itu parabola.*

Dengan TikZ, lima titik itu cukup satu perulangan `\foreach \t in {-1.9,-1.1,0,1.1,1.9}` — karena setiap nilai $t$ langsung menghasilkan titik yang berada di kurva. Ini salah satu kekuatan TikZ yang paling sering saya sebut di blog ini: **gambar yang dibangun dari matematikanya sendiri**. Saya tidak pernah takut gambar salah bentuk, karena bentuknya tidak saya karang; ia lahir dari parametrisasi.

## Dari Gambar ke Persamaan

Di kelas yang lebih nyaman (biasanya setelah ulangan tengah semester, saat jadwal sedang longgar), saya lanjutkan sedikit: kalau $P = (x, y)$, berapa $PF$ dan $PL$?

$$PF = \sqrt{(x-1)^2 + y^2}, \qquad PL = |x + 1|$$

Syarat $PF = PL$ lalu saya kuadratkan di papan:

$$(x-1)^2 + y^2 = (x+1)^2$$

Setelah dijabarkan, semua suku $x^2$ saling menghilangkan dan tersisa:

$$y^2 = 4x$$

Di titik ini kelas biasanya hening sebentar — hening yang bagus. Persamaan kuadrat yang selama ini mereka anggap titik awal ternyata adalah *penyederhanaan* dari definisi geometris yang jauh lebih intuitif. Untuk kelas VIII, saya berhenti di sini, cukup sebagai "rahasia kecil". Untuk siswa yang penasaran (biasanya satu-dua anak), saya suruh mencoba sendiri dengan $p$ yang berbeda, dan mereka menemukan sendiri bentuk umum $y^2 = 4px$.

## Properti yang Mengikuti: Cermin dan Antena

Ada bonus yang menarik untuk dibagikan di akhir: parabola punya sifat refleksi. Setiap sinar yang datang sejajar dengan sumbu simetri akan dipantulkan tepat ke fokus. Itulah sebabnya antena penerima TV dan teleskop pemantul berbentuk parabolik — semua sinyal dari jauh berkumpul di satu titik. Sebaliknya, lampu sorot memakai prinsip kebalikannya: lampu di fokus, pantulan keluar sejajar.

Saya suka menutup bagian ini dengan satu pertanyaan: "Kalau bentuk parabola cuma kebetulan grafik $x^2$, kenapa para insinyur repot-repot memilih bentuk ini untuk antena?" Pertanyaan itu menempatkan definisi geometris di tempat yang layak: bukan trivia, tapi alasan kenapa bentuk itu *dipilih*.

## Catatan Teknis Kecil untuk Rekan Guru

Beberapa hal yang saya pelajari saat membuat gambar ini:

- Parametrisasi $\left(\tfrac{t^2}{2p},\,t\right)$ jauh lebih mudah dikontrol di TikZ daripada memplot $y = x^2$ langsung, karena $t$ berjalan rapi dari bawah ke atas dan setiap titik pasti di kurva.
- Sumbu koordinat dan garis bantu sebaiknya warna redup (`gray!60`), supaya fokus dan direktris yang penting menonjol. Kontras itu bukan soal estetika, tapi soal membaca.
- Segmen $PF$ dan $PL$ dibuat `dashed` agar terbaca sebagai *pengukuran jarak*, bukan bagian dari bangun. Detail kecil ini ternyata mengubah cara siswa membaca gambar.
- Sudut siku-siku di $L$ ditandai dengan kotak kecil — satu tanda kecil yang menegaskan bahwa $PL$ memang jarak tegak lurus ke garis, bukan sekadar segmen sewenang-wenang.

## Penutup: Kurva yang Punya Alasan

Selama bertahun-tahun saya mengajarkan parabola sebagai grafik fungsi kuadrat, penuh sumbu simetri dan titik puncak, tapi kosong dari alasan. Definisi fokus-direktris mengisi kekosongan itu. Sekarang, ketika siswa bertanya "kenapa bentuknya melengkung?", saya punya jawaban yang bisa digambar, bukan sekadar rambu "$a > 0$". Kurva itu punya alasan, dan alasannya bisa diukur dengan penggaris.

TikZ membuat definisi itu bisa tampil dengan jujur: bukan gambar yang saya atur supaya mirip, tapi gambar yang lahir dari matematikanya. Dan seperti biasa, saya berpegang pada prinsip yang sama sejak tulisan pertama di blog ini: **media yang bisa dipertanggungjawabkan**. Kalau gambar itu jujur, siswa yang mengamatinya ikut jujur pada matematika.

> 📎 **Berkas TikZ lengkap:** [parabola-fokus-direktris.tex](tex/parabola-fokus-direktris.tex) dan [parabola-setiap-titik.tex](tex/parabola-setiap-titik.tex) — siap kompilasi (butuh paket `tikz` dan `amsmath`).
