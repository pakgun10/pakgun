---
title: "Pecahan Campuran yang Digambar Jujur: Dari Pecahan Biasa ke Bilangan Campuran dengan TikZ"
date: 2026-12-02T20:30:00+07:00
draft: false
authors: ["Gunanto"]
description: "Mengajar pecahan campuran bukan soal menghafal cara membagi pembilang dengan penyebut, tapi soal melihat bahwa 7/4 memang lebih dari satu. Model batang TikZ membuat itu kelihatan."
featuredImage: "featured-image.webp"
tags: ["matematika", "tikz", "pecahan", "media pembelajaran"]
categories: ["Matematika"]
math:
  enable: true
---

Ada satu momen di kelas VIII yang tidak pernah saya lupakan. Saya menulis $\tfrac{7}{4}$ di papan, lalu bertanya, "Ini nilainya kira-kira berapa? Lebih kecil atau lebih besar dari satu?" Jawaban yang paling banyak muncul, dijawab dengan percaya diri: "Kecil, Pak, soalnya seven di atas empat... eh, maksudnya pecahan kan selalu di bawah satu."

Pecahan itu, dalam kepala banyak siswa, identik dengan "bagian kecil". Sebagian dari sesuatu. Maka ketika pembilangnya tiba-tiba lebih besar dari penyebut, mereka tidak punya tempat untuk meletakkan bilangan itu di peta pikiran mereka. Tidak heran kalau beberapa hari kemudian, saat kita masuk ke bilangan campuran, muncul pertanyaan yang sebenarnya jujur: "Bapak, ini satu bilangan atau dua bilangan?" Mereka melihat $1\tfrac{3}{4}$ dan bingung: apakah ini satu ditambah tiga per empat, atau semacam penulisan berdampingan yang artinya tidak jelas?

Pengalaman seperti itulah yang akhirnya membawa saya pada keputusan: sebelum menyentuh aturan konversi pecahan biasa ke pecahan campuran, siswa saya harus *melihat* dulu bahwa $\tfrac{7}{4}$ itu memang lebih dari satu. Bukan diberi tahu, tapi melihat.

<!--more-->

## Masalahnya Bukan Rumus, Tapi Gambaran di Kepala

Aturan konversinya sebenarnya sangat pendek: bagi pembilang dengan penyebut, hasil baginya jadi bilangan bulat, sisanya jadi pembilang baru. $7 \div 4 = 1$ sisa $3$, jadi $\tfrac{7}{4} = 1\tfrac{3}{4}$. Dua baris, selesai. Siswa kelas VIII pun bisa menghafalnya dalam sepuluh menit.

Tapi menghafal bukan tujuan saya. Karena begitu konteksnya berganti — misalnya muncul di soal cerita tentang $2\tfrac{1}{2}$ meter kain — aturan yang dihafal itu sering dipakai secara keliru, atau hilang sama sekali. Yang hilang bukanlah prosedurnya, melainkan gambarannya: **seberapa besar sebenarnya $1\tfrac{3}{4}$ itu dibandingkan satu utuh?**

Miskonsepsi "pecahan selalu kecil" ini bukan hal sepele. Ia menempel sampai jauh: siswa yang merasa $\tfrac{9}{8}$ pasti lebih kecil dari $\tfrac{1}{2}$ karena "delapan lebih besar dari dua" adalah siswa yang belum pernah melihat pecahan sebagai *bilangan*, bukan sekadar "dua angka bertumpuk".

## Model Batang: Melihat Utuh dan Sisa

Karena itu gambar pertama yang saya buat untuk mereka adalah model batang. Bukan diagram yang rumit — justru kesederhanaannya yang membuatnya jujur.

Kita ambil $\tfrac{7}{4}$. Gambar dua batang, masing-masing dibagi empat bagian. Batang pertama saya isi empat kotak biru: itu satu utuh, $\tfrac{4}{4}$. Batang kedua saya isi tiga kotak kuning dan satu kotak kosong: itu sisanya, $\tfrac{3}{4}$.

![Model batang dan garis bilangan untuk 7/4](model-pecahan-campuran.png)

*Gambar: $\tfrac{7}{4}$ sebagai satu batang utuh ($\tfrac{4}{4}$) plus sisa $\tfrac{3}{4}$, dan letaknya di garis bilangan.*

Dari gambar itu, siswa bisa membaca sendiri hubungannya:

$$\tfrac{7}{4} = \tfrac{4}{4} + \tfrac{3}{4} = 1\tfrac{3}{4}$$

Yang saya sukai dari model ini: tidak ada langkah yang "disembunyikan". Ketika saya menulis $1\tfrac{3}{4}$, siswa tahu persis bahwa angka $1$ itu *adalah* batang biru penuh, dan $\tfrac{3}{4}$ itu *adalah* batang kuning. Pertanyaan "satu bilangan atau dua bilangan" menjawab dirinya sendiri: itu satu bilangan yang terlihat sebagai dua bagian, karena memang wujudnya begitu.

Kode TikZ untuk model batangnya tidak sulit. Inti perulangannya kira-kira begini:

```latex
% batang pertama: 4/4 penuh
\foreach \i in {0,1,2,3}{
  \fill[biru] ({0.65*\i},1.9) rectangle ({0.65*\i+0.62},2.5);
  \node at ({0.65*\i+0.31},2.2) {\scriptsize$\tfrac{1}{4}$};
}
% batang kedua: 3/4 terisi, 1/4 kosong
\foreach \i in {0,1,2}{
  \fill[kuning] ({0.65*\i},1.1) rectangle ({0.65*\i+0.62},1.7);
}
```

Setiap kotaknya selebar $0{,}65$ cm dengan jarak kecil supaya bagian-bagiannya kelihatan terpisah — sesuatu yang sulit dilakukan rapi kalau menggambar tangan di papan, apalagi empat kali sehari.

## Garis Bilangan: Pecahan sebagai Bilangan yang Punya Alamat

Model batang menjawab pertanyaan "berapa bagian". Tapi ada satu kebiasaan lain yang ingin saya perbaiki: siswa perlu memperlakukan pecahan sebagai *bilangan* yang punya alamat di garis bilangan, sama seperti 1 dan 2.

Maka di panel kedua gambar yang sama, saya letakkan $\tfrac{7}{4}$ di garis bilangan. Tujuh tick kecil berjarak sama — masing-masing sebesar $\tfrac{1}{4}$ — dari 0. Titik ke tujuh jatuh persis di antara 1 dan 2, sedikit melewati 1. Labelnya saya tandai dengan titik kuning.

Ada satu detail kecil yang selalu saya tekankan saat memakai gambar ini: jarak antartick harus *benar-benar* sama. Kalau gambar di papan tidak proporsional, siswa yang rabit mengukur (dan saya punya beberapa) akan langsung curiga bahwa $\tfrac{7}{4}$ "ditaruh asal". Dengan TikZ, koordinatnya dihitung: tick ke-$i$ ada di $0{,}4 \times i$, angka 1 ada di $1{,}6$, dan titik $\tfrac{7}{4}$ jatuh di $2{,}8$ — dihitung, bukan ditaksir. Gambar menjamin apa yang ucapannya klaim.

Dari garis bilangan ini juga muncul diskusi yang tidak saya rencanakan: salah satu siswa memperhatikan bahwa $\tfrac{7}{4}$ dan $\tfrac{14}{8}$ jatuh di titik yang sama. Jawaban "ya, karena pecahan senilai" terasa jauh lebih masuk akal bagi seluruh kelas ketika mereka melihat dua panah menunjuk titik yang sama, ketimbang ketika saya menuliskan sifatnya secara abstrak.

## Dari Gambar ke Prosedur

Barulah setelah dua sesi bermain dengan model batang dan garis bilangan, saya tuliskan prosedur konversinya di papan. Dan yang menarik: prosedur itu sekarang terasa *masuk akal*, bukan jembatan keledai.

Ketika saya tanya, "kenapa pembilang dibagi penyebut?", ada siswa yang menjawab, "Karena kita menghitung ada berapa grup berisi empat per empat di dalam tujuh per empat." Itu bukan kalimat buku paket — itu kalimat anak yang sudah melihat gambar batangnya di kepala.

Arah sebaliknya pun jadi ringan. Mengubah $2\tfrac{2}{5}$ menjadi pecahan biasa kini bisa dibaca dari gambar: dua batang penuh masing-masing berisi lima bagian, plus dua bagian sisa, jadi $\tfrac{12}{5}$. Prosedur "bilangan bulat dikali penyebut ditambah pembilang" berhenti terasa seperti mantra; ia jadi ringkasan dari sesuatu yang bisa dibayangkan.

## Catatan untuk Rekan Guru

Kalau Bapak/Ibu ingin mencoba pendekatan serupa, beberapa hal kecil yang saya pelajari dari kelas saya sendiri:

Pertama, jangan gabungkan model batang dan garis bilangan dalam dua pertemuan terpisah kalau bisa digambar bersamaan. Ketika keduanya tampil berdampingan — batang di kiri, garis bilangan di kanan, menunjuk bilangan yang sama — siswa langsung menghubungkan "bagian" dan "bilangan". Jeda antar pertemuan malah membuat keduanya diperlakukan sebagai dua materi berbeda.

Kedua, minta siswa menggambar sendiri. Satu lembar kosong, satu soal: "Gambarlah $\tfrac{5}{3}$ dengan model batang dan tunjukkan letaknya di garis bilangan." Kesalahan menggambar mereka adalah data diagnostik yang lebih jujur daripada nilai ulangan: saya pernah menemukan siswa yang batang pertamanya dibagi tiga tapi batang keduanya dibagi empat — dan dari situ ketahuan bahwa ia belum meyakini bahwa penyebut harus konsisten.

Ketiga, untuk pecahan dengan penyebut besar seperti $\tfrac{13}{8}$, model batang mulai sempit di papan. Di titik ini gambar digital membantu: saya tinggal menampilkan versi TikZ-nya di proyektor, atau mencetaknya sebagai bagian dari lembar kerja. Sekali .tex-nya jadi, mengubah $\tfrac{7}{4}$ menjadi $\tfrac{13}{8}$ hanya soal mengganti angka di koordinat perulangan.

## Penutup: Yang Digambar Jujur, Dipahami Jujur

Saya mulai membiasakan diri menilai media pembelajaran dengan satu pertanyaan: apakah gambar ini *menjanjikan* sesuatu yang tidak ia tunjukkan? Garis bilangan yang tick-nya tidak berjarak sama menjanjikan kesamaan yang tidak ia penuhi. Model batang yang kotaknya tidak sama besar menjanjikan pecahan senilai yang tidak nyata. Siswa mungkin tidak mengeluh, tapi ketidakjujuran kecil seperti itu perlahan mengajarkan mereka untuk tidak percaya pada gambar — termasuk pada gambar yang benar.

Dengan menggambar sendiri — apalagi dengan koordinat yang dihitung seperti di TikZ — saya merasa seperti menandatangani gambar itu: bahwa setiap jarak, setiap titik, dan setiap kotak di dalamnya bisa dipertanggungjawabkan. Dan itu persis apa yang ingin saya wariskan ke siswa: bahwa $\tfrac{7}{4}$ bukan sekadar dua angka bertumpuk, melainkan sebuah bilangan yang punya tempat yang bisa ditunjuk dengan jari.

> 📎 **Berkas TikZ lengkap:** [pecahan-campuran.tex](tex/pecahan-campuran.tex) — siap kompilasi (butuh paket `tikz` dan `amsmath`).
