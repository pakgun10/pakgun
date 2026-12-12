---
weight: 1
title: "Curam Berarti Cepat: Membaca Laju Perubahan dari Grafik Tangki Air dengan TikZ"
date: 2026-12-13T05:40:00+07:00
draft: false
authors: ["Gunanto"]
description: "Grafik pengisian tangki air mengajarkan laju perubahan dengan cara yang terlihat mata: garis curam berarti keran mengalir cepat, garis datar berarti berhenti. Lengkap dengan hitungan laju tiap ruas dan kode TikZ untuk menggambarnya."
featuredImage: "featured-image.webp"
tags: ["TikZ", "Laju Perubahan", "Grafik", "Gradien", "Kelas VIII"]
categories: ["Matematika"]

math:
  enable: true
---

Coba bayangkan sebuah tangki air kosong di halaman sekolah. Keran dibuka penuh, air mengalir deras, lalu di tengah jalan keran ditutup sebentar karena selangnya perlu dipindah. Setelah itu keran dibuka lagi, tetapi hanya setengah. Kalau volume air di dalam tangki dicatat setiap menit lalu digambar sebagai grafik, bentuknya bukan satu garis lurus yang membosankan, melainkan tiga ruas garis dengan kemiringan berbeda: curam, datar, lalu landai.

Tiga ruas itulah pintu masuk paling jujur untuk memahami laju perubahan. Murid tidak perlu menghafal definisi dulu. Mereka cukup menjawab pertanyaan sederhana: pada ruas yang mana air bertambah paling cepat, dan bagaimana kamu tahu hanya dari melihat gambarnya?

<!--more-->

## Tinggi bukan kecepatan

Kesalahan pertama yang hampir selalu muncul ketika murid membaca grafik seperti ini adalah menyamakan *tinggi* garis dengan *kecepatan*. Ruas terakhir letaknya paling tinggi di gambar, jadi dianggap paling cepat. Padahal tinggi garis hanya bercerita tentang berapa banyak air yang sudah terkumpul. Kecepatan bercerita tentang hal lain: seberapa besar pertambahannya dalam waktu tertentu. Dan pertambahan itu, di dalam grafik, terbaca sebagai kemiringan.

Supaya angkanya konkret, mari kita pakai catatan pengisian berikut. Tangki mulai kosong. Dalam empat menit pertama, volume naik dari $0$ menjadi $80$ liter. Menit keempat sampai keenam keran ditutup, volume tetap $80$ liter. Lalu keran dibuka setengah selama empat menit berikutnya, dan volume naik dari $80$ menjadi $120$ liter.

![Diagram pengisian tangki air: ruas curam dari (0, 0) ke (4, 80), ruas datar ke (6, 80), lalu ruas landai ke (10, 120)](diagram-laju-tangki.png)

Perhatikan bentuknya sebelum menghitung apa pun. Ruas pertama menanjak tajam, ruas kedua mendatar, ruas ketiga menanjak lagi tetapi lebih santai. Mata kita sudah tahu urutan kecepatannya. Tugas matematika adalah mengubah kesan mata itu menjadi angka yang bisa dipertanggungjawabkan.

## Laju adalah perubahan dibagi perubahan

Laju perubahan selalu merupakan perbandingan dua perubahan: perubahan besaran yang diamati dibagi perubahan waktunya. Untuk tangki kita:

$$\text{laju} = \frac{\text{perubahan volume}}{\text{perubahan waktu}}$$

Ruas pertama, keran dibuka penuh:

$$\text{laju}_1 = \frac{80 - 0}{4 - 0} = \frac{80}{4} = 20 \text{ liter per menit}$$

Ruas kedua, keran ditutup:

$$\text{laju}_2 = \frac{80 - 80}{6 - 4} = \frac{0}{2} = 0 \text{ liter per menit}$$

Ruas ketiga, keran dibuka setengah:

$$\text{laju}_3 = \frac{120 - 80}{10 - 6} = \frac{40}{4} = 10 \text{ liter per menit}$$

Hasilnya persis seperti yang dikatakan mata: $20$ lebih besar dari $10$, dan $0$ berarti tidak ada perubahan sama sekali. Garis datar bukan garis yang "tidak penting" — ia justru informasi bahwa selama dua menit itu tidak terjadi apa-apa, dan dalam soal cerita, jeda seperti itu sering menjadi kunci.

Di sinilah hubungan dengan gradien menjadi terasa, bukan sekadar rumus. Gradien garis lurus yang selama ini dihitung sebagai $\dfrac{\Delta y}{\Delta x}$ ternyata punya nama dan makna di dunia nyata: ia adalah laju. Satuan ikut bercerita. Liter dibagi menit menghasilkan liter per menit, sama seperti kilometer dibagi jam menghasilkan kilometer per jam. Kalau murid bingung harus membagi apa dengan apa, tanyakan saja satuan jawaban yang masuk akal.

## Membaca grafik ke dua arah

Grafik yang baik bisa dibaca maju dan mundur. Membaca maju: berapa volume air pada menit ketiga? Karena ruas pertama mengalir $20$ liter per menit, pada menit ketiga volume adalah $20 \times 3 = 60$ liter. Pada menit kedelapan, kita sudah berada di ruas ketiga: mulai dari $80$ liter pada menit keenam, ditambah $10$ liter per menit selama dua menit, menjadi $100$ liter.

Membaca mundur berupa prediksi: kalau keran setengah itu dibiarkan mengalir terus dengan laju yang sama, kapan volume mencapai $200$ liter? Kekurangannya $200 - 120 = 80$ liter, dan dengan laju $10$ liter per menit dibutuhkan $80 \div 10 = 8$ menit lagi. Jadi volume $200$ liter tercapai pada menit ke-$10 + 8 = 18$. Prediksi seperti ini sah selama kita sadar syaratnya: lajunya dianggap tetap. Kalau kerannya diubah lagi, grafiknya pun berubah cerita.

Ada satu pertanyaan jebakan yang layak diajukan: berapa laju rata-rata pengisian selama sepuluh menit penuh? Banyak murid tergoda merata-ratakan $20$, $0$, dan $10$ menjadi $10$. Padahal laju rata-rata tetap dihitung dari perubahan total dibagi waktu total:

$$\text{laju rata-rata} = \frac{120 - 0}{10 - 0} = 12 \text{ liter per menit}$$

Hasilnya $12$, bukan $10$, karena ruas-ruasnya tidak sama panjang waktunya: ruas cepat berlangsung empat menit, ruas berhenti hanya dua menit. Rata-rata laju tidak bisa dihitung dengan merata-ratakan laju begitu saja; yang dirata-ratakan harus perubahan totalnya. Ini pelajaran kecil yang berguna jauh melampaui soal tangki — kecepatan rata-rata perjalanan pun bekerja dengan cara yang sama.

## Menggambarnya dengan TikZ

Untuk lembar kerja, grafik ini enak digambar dengan TikZ karena seluruh ceritanya ditentukan oleh empat titik sudut: $(0,0)$, $(4,80)$, $(6,80)$, dan $(10,120)$. Skala sumbu tegaknya perlu diperkecil supaya $120$ liter tidak menjulang keluar halaman; di kode berikut setiap liter digambar setinggi $0{,}045$ cm, sedangkan setiap menit selebar $0{,}85$ cm.

```latex
\begin{tikzpicture}[x=0.85cm, y=0.045cm]
  % kisi dan sumbu: waktu 0-10 menit, volume 0-120 liter
  \draw[gray!40, very thin] (0,0) grid[xstep=2, ystep=20] (10,120);
  \draw[->, thick] (0,0) -- (10.8,0) node[below right] {waktu (menit)};
  \draw[->, thick] (0,0) -- (0,132) node[above] {volume (liter)};

  % label sumbu
  \foreach \x in {0,2,4,6,8,10}
    \node[below] at (\x,0) {\x};
  \foreach \y in {0,20,40,60,80,100,120}
    \node[left] at (0,\y) {\y};

  % tiga ruas pengisian: curam, datar, landai
  \draw[very thick, blue!60!black]
    (0,0) -- (4,80) -- (6,80) -- (10,120);

  % titik-titik sudut
  \foreach \x/\y in {0/0, 4/80, 6/80, 10/120}
    \fill[orange!85!black] (\x,\y) circle (2.6pt);
\end{tikzpicture}
```

Yang saya sukai dari kode ini adalah kejujurannya. Tidak ada ruas yang digambar "kira-kira di situ"; kemiringan setiap ruas lahir dari koordinat titik sudutnya, persis seperti laju lahir dari perubahan volume dan waktu. Kalau Bapak/Ibu ingin variasi soal, cukup ubah satu titik sudut — misalnya keran ditutup lebih lama, atau ruas terakhir dibuat lebih curam daripada ruas pertama — lalu minta murid bercerita ulang: apa yang terjadi pada kerannya? Pertanyaan terbalik seperti itu, dari gambar menuju cerita, adalah latihan penalaran yang sesungguhnya.

Gagasan laju perubahan ini menjembatani banyak hal di matematika SMP: perbandingan senilai, gradien garis lurus, kecepatan, sampai kelak turunan di jenjang berikutnya. Semuanya berangkat dari pertanyaan yang sama sederhana: berubah seberapa banyak, dalam waktu seberapa lama? Tangki air dan selang di halaman sekolah sudah cukup untuk membuat pertanyaan itu terlihat oleh mata — curam berarti cepat, datar berarti berhenti, dan angka-angkanya tinggal mengikuti.

> 📎 **Berkas TikZ lengkap:** [laju-tangki-air.tex](tex/laju-tangki-air.tex) — siap kompilasi (butuh paket `tikz`).
