---
title: "Lancip, Siku-siku, Tumpul: Menggambar Tiga Jenis Sudut dengan TikZ"
date: 2026-11-30T08:01:00+07:00
draft: false
authors: ["Gunanto"]
description: "Satu patokan, tiga jenis: menggambar sudut lancip, siku-siku, dan tumpul dengan TikZ — supaya gambar dan angkanya tidak pernah bertengkar."
featuredImage: "featured-image.webp"
tags: ["tikz", "sudut", "kelas vii", "bahan ajar"]
categories: ["Matematika"]
math:
  enable: true
---

Di kelas VII, minggu pertama materi sudut, saya menulis tiga baris di papan tulis: sudut lancip kurang dari $90^\circ$, sudut siku-siku sama dengan $90^\circ$, dan sudut tumpul lebih dari $90^\circ$ tapi kurang dari $180^\circ$. Murid-murid mengangguk. Lalu saya minta mereka menggambar satu sudut tumpul di buku masing-masing — dan dari tiga puluh dua anak, ada yang menggambar sudut $120^\circ$ dengan kaki sepanjang dua sentimeter, ada yang menggambar sudut $60^\circ$ dengan kaki sepanjang sepuluh sentimeter lalu menuliskan "tumpul" di bawahnya. Gambar dan angkanya bertengkar.

Sejak itu saya tidak lagi meminta murid menggambar sudut "kira-kira". Saya menggambarnya dulu dengan TikZ, dengan angka yang sama persis dengan gambarnya, lalu mencetaknya di LKPD. Kalau gambarnya benar, murid bisa melihat sendiri: yang menentukan jenis sudut hanyalah besar bukaannya, bukan panjang kakinya, bukan pula arah hadapnya.

<!--more-->

## Tiga jenis sudut, satu patokan: 90 derajat

Patokannya hanya satu: sudut siku-siku. Bayangkan pintu yang terbuka tepat tegak lurus terhadap kusennya — itulah $90^\circ$. Sudut yang bukaannya lebih sempit dari itu disebut lancip, sudut yang bukaannya lebih lebar disebut tumpul, dengan batas atas $180^\circ$, yaitu garis lurus.

Contoh yang saya pakai di kelas: $40^\circ$ itu lancip, $90^\circ$ itu siku-siku, $130^\circ$ itu tumpul. Tiga angka ini sengaja saya pilih jauh dari batas, supaya perbedaannya langsung terlihat. Sudut yang dekat dengan batas — $89^\circ$ atau $91^\circ$ — saya simpan untuk latihan, karena di situlah murid belajar bahwa jenis sudut ditentukan oleh angka, bukan oleh kesan mata.

![Tiga jenis sudut: lancip 40 derajat, siku-siku 90 derajat, tumpul 130 derajat](jenis-sudut-tiga.png)
*Gambar 1. Tiga jenis sudut dengan satu patokan: $90^\circ$. Lancip kurang dari $90^\circ$, siku-siku sama dengan $90^\circ$, tumpul lebih dari $90^\circ$ dan kurang dari $180^\circ$.*

## Menggambar ketiganya dengan satu pola kode

Pola kode saya selalu sama untuk ketiga sudut: tetapkan dulu besar sudutnya dengan `\def`, letakkan titik puncak di $(0,0)$, gambar satu kaki mendatar, lalu kaki kedua dengan koordinat kutub — besar sudut dan posisi titik lahir dari angka yang sama, jadi saya tidak bisa menggambar lancip tapi menulis tumpul. Ini pola untuk sudut $40^\circ$:

```latex
\begin{tikzpicture}[scale=1.1]
  \def\sudut{40}
  \coordinate (O) at (0,0);
  \draw[thick, navy] (O) -- (3.2,0);
  \draw[thick, navy] (O) -- (\sudut:3.2);
  \draw[emas, thick] (1.1,0) arc (0:\sudut:1.1);
  \node at (20:1.7) {$40^\circ$};
  \node[below] at (1.6,-0.6) {lancip};
\end{tikzpicture}
```

Busur emas saya gambar dengan `arc` berjari-jari 1,1 satuan, dari $0^\circ$ sampai besar sudutnya. Label angka saya letakkan di tengah-tengah bukaan, pada arah separuh sudutnya — untuk $40^\circ$, labelnya di arah $20^\circ$. Aturan kecil ini membuat label tidak pernah menabrak kaki sudut, berapa pun besarnya.

Untuk sudut siku-siku, busur saya ganti dengan kotak kecil di dekat puncak — tanda yang sudah disepakati di buku paket. Kotak itu saya gambar sebagai garis patah tiga ruas, masing-masing 0,5 satuan: dari $(0{,}5, 0)$ ke $(0{,}5, 0{,}5)$ lalu ke $(0, 0{,}5)$. Sederhana, tapi murid langsung mengenalinya sebagai "tanda siku-siku", bukan sekadar hiasan.

Untuk menggambar ketiganya berdampingan seperti Gambar 1, saya tidak menulis ulang tiga kali. Setiap sudut saya bungkus dalam `scope` yang digeser — `xshift=5.5cm` untuk sudut kedua, `xshift=11cm` untuk sudut ketiga — dan hanya angka `\def\sudut` yang berubah. Mengubah satu angka di daftar, ketiga gambar ikut berubah, dan gambarnya tetap jujur.

## Dua jebakan yang selalu muncul

Jebakan pertama: **kaki yang panjang dikira sudut yang besar**. Di Gambar 2, sudut $40^\circ$ saya gambar dengan kaki sepanjang 4,5 cm, sementara sudut $130^\circ$ kakinya hanya 2 cm. Kalau hanya melihat panjang garisnya, yang pertama tampak "lebih besar". Tapi busur yang bicara: busur $130^\circ$ jauh lebih panjang, dan itulah ukuran sudut yang sebenarnya. Sejak melihat gambar ini, murid saya berhenti mengukur sudut dengan penggaris.

Jebakan kedua: **sudut siku-siku yang dimiringkan dikira bukan siku-siku lagi**. Di panel kanan Gambar 2, sudut $90^\circ$ saya putar $30^\circ$ — tidak ada kaki yang mendatar — tapi kotak kecilnya ikut berputar dan besarnya tetap $90^\circ$. Sudut tidak peduli arah hadapnya; ia hanya peduli seberapa lebar bukaannya. Murid yang hanya hafal gambar siku-siku yang "berdiri tegak" akan ragu di sini, padahal soalnya sama saja.

![Dua jebakan sudut: kaki panjang tetap lancip, kaki pendek tetap tumpul, sudut siku-siku dimiringkan tetap 90 derajat](jenis-sudut-jebakan.png)
*Gambar 2. Panjang kaki tidak menentukan besar sudut, dan arah hadap pun tidak. Yang menentukan hanyalah lebar bukaannya.*

## Latihan cepat: tebak dulu, gambar kemudian

Di akhir jam, saya memberi empat sudut tanpa label: $55^\circ$, $89^\circ$, $91^\circ$, dan $175^\circ$. Tugas murid: tebak jenisnya dulu, baru periksa dengan busur derajat. Yang $89^\circ$ dan $91^\circ$ selalu memecah kelas menjadi dua kubu — dan justru di situlah pelajarannya: satu derajat di seberang batas mengubah nama sudutnya, walaupun mata hampir tidak bisa membedakan keduanya.

Untuk pekerjaan rumah, saya meminta mereka menggambar tiga sudut — $55^\circ$, $90^\circ$, dan $145^\circ$ — dengan pola kode yang sama, lalu menukar berkasnya dengan teman sebangku untuk diperiksa. Kode yang tertukar itu lebih jujur daripada jawaban di buku: kalau angkanya salah, gambarnya ikut salah, dan temannya langsung melihat.

Mengajar sudut akhirnya bukan soal menghafal tiga nama. Ini soal membiasakan mata melihat bukaan, bukan panjang kaki atau arah hadap. Dan gambar yang angkanya bisa dipercaya — seperti yang dibuat TikZ — membuat kebiasaan itu lebih cepat terbentuk.

> 📎 **Berkas TikZ lengkap:** [jenis-sudut-lancip-siku-tumpul.tex](tex/jenis-sudut-lancip-siku-tumpul.tex) — dokumen siap kompilasi (butuh paket `tikz`). Silakan ganti angka-angkanya untuk dokumen Anda sendiri.
