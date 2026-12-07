---
title: "Titik yang Disambung atau Tidak: Diskret dan Kontinu dalam Grafik"
date: 2026-12-06T11:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Kapan titik-titik data boleh disambung dengan garis, dan kapan harus dibiarkan berdiri sendiri? Pengalaman kelas mengajarkan saya bahwa pertanyaan sederhana ini menyimpan pelajaran besar tentang data dan fungsi."
featuredImage: "featured-image.webp"
tags: ["tikz", "statistika", "fungsi", "diagram"]
categories: ["Matematika"]
math:
  enable: true
---

Sore itu saya sedang memeriksa hasil tugas statistika kelas IX. Di lembar salah satu siswa — sebut saja Rara — ada diagram garis yang rapi: tujuh titik pengukuran laju pertumbuhan kecambah, satu untuk setiap hari, dihubungkan dengan garis lurus dari satu titik ke titik berikutnya. Warna pensilnya konsisten, titiknya bulat-bulat cantik. Lalu di bagian bawah lembar yang sama, dia mengerjakan soal kedua: data banyak siswa yang membeli jajanan di kantin per hari dalam seminggu. Tanpa pikir panjang, tujuh titik itu pun dia sambung juga dengan garis.

Di sinilah saya berhenti sejenak. Kedua diagram itu kelihatan sama bentuknya — titik-titik pada bidang koordinat. Tapi apakah keduanya *layak* disambung? Pertanyaan yang kelihatan sepele ini ternyata menyimpan salah satu perbedaan paling penting dalam matematika SMP: perbedaan antara **data diskret** dan **hubungan yang kontinu**. Dan jujur saja, selama bertahun-tahun mengajar, saya sendiri pernah menganggapnya begitu saja.

<!--more-->

## Dari mana masalahnya mulai

Masalahnya begini. Kalau Rara menyambung titik-titik pengukuran kecambah hari pertama ke hari kedua, dia secara diam-diam mengklaim: *di antara hari pertama dan hari kedua, misalnya hari 1,3, laju pertumbuhannya ada, dan kira-kira mengikuti garis itu.* Untuk kecambah yang tumbuh terus-menerus, klaim ini masuk akal. Tanaman tidak berhenti tumbuh pada tengah malam lalu lanjut lagi pagi harinya. Pertumbuhan itu proses yang berlangsung setiap saat, sehingga setiap nilai waktu di antara hari ke-1 dan hari ke-2 memang punya nilai laju pertumbuhan. Inilah yang nantinya, di jenjang berikutnya, disebut **kontinu**.

Tapi coba terapkan logika yang sama ke data kantin. Titik "4 siswa membeli di hari Senin" disambung ke titik "7 siswa membeli di hari Selasa" — lalu apa artinya titik di tengah garis itu? 5,5 siswa? Jelas mustahil. Jumlah siswa yang membeli jajanan selalu bilangan bulat: 4, 5, 6, 7, tidak pernah 5,5. Di antara Senin dan Selasa sebagai *entri data*, tidak ada pengukuran lain; hari Kamis tidak berada "di antara" Senin dan Selasa dengan jumlah siswa yang bisa diinterpolasi. Data ini **diskret**: titik-titiknya berdiri sendiri, dan menyambungnya berarti mengarang data yang tidak pernah ada.

$$\text{diskret: } x \in \{1, 2, 3, \ldots\} \qquad \text{kontinu: } x \text{ boleh bilangan apa saja di sebuah interval}$$

Perhatikan bahwa perbedaannya bukan pada *bentuk gambar*, tapi pada *makna variabel bebasnya*. Kalau variabel bebasnya hanya masuk akal untuk nilai-nilai tertentu yang terpisah — hari ke berapa, nomor urut, banyaknya anak, banyaknya mobil — data itu diskret. Kalau variabel bebasnya boleh bernilai apa saja dalam selang — waktu yang mengalir, suhu, panjang, berat — di situ sambungan antartitik punya arti.

## Diagram yang saya gambar untuk kelas

Ketika saya menyadari bahwa siswa saya sering menyambung titik secara otomatis — karena di buku paket kedua jenis grafik itu sama-sama tampak sebagai "kumpulan titik di bidang koordinat" — saya membuat satu gambar pembanding untuk ditempel di papan. Dua bidang koordinat berdampingan: di kiri, titik-titik hasil pengukuran yang dibiarkan berdiri sendiri; di kanan, sebuah kurva mulus yang lewat di *setiap* nilai $x$.

![](diagram-diskret-kontinu.png)
*Diagram pembanding yang saya pasang di kelas: kiri, data diskret yang titik-titiknya tidak disambung; kanan, fungsi kontinu yang punya nilai di setiap $x$. Diagram ini saya gambar dengan TikZ — berkas lengkapnya ada di akhir artikel.*

Ketika saya tanyakan ke kelas, "mana yang boleh disambung?", hampir semua menjawab "dua-duanya boleh, Pak, toh sama-sama titik." Tapi ketika saya gali dengan satu pertanyaan lagi — "titik di tengah garis itu datanya dari mana?" — kelasnya jadi hening. Hening yang bagus. Dari keheningan itu, seorang siswa di bangku belakang akhirnya berkata, "kalau datanya tidak ada, berarti garisnya cuma karangan?" Ya. Persisnya begitu. Garis pada diagram garis *bukan data*, ia hanya pembantu mata mengikuti urutan titik — dan itu pun boleh, asal kita sadar bahwa antartitiknya tidak ada kandungan data.

## Kalau begitu, diagram garis itu boleh apa tidak?

Pertanyaan lanjutan yang selalu muncul: kalau menyambung titik data diskret itu "mengarang", apakah diagram garis (line chart) salah semua? Tidak juga. Di sinilah saya mengajarkan perbedaan antara dua peran garis:

Pertama, garis sebagai **pemandu mata**. Pada data diskret, segmen garis hanya membantu pembaca melihat urutan dan kecenderungan — naik, turun, mendatar. Itu boleh, bahkan lazim di surat kabar dan laporan. Tetapi kita tidak boleh *membaca nilai* di antara titik-titiknya. Kalau ada yang bertanya "berapa banyak pembeli di hari 1,5?", jawabannya bukan "baca di garis", melainkan "pertanyaannya tidak bermakna".

Kedua, garis sebagai **model**. Pada data kontinu, kurva itu sendiri adalah benda yang dibicarakan. Grafik $y = 0{,}5x + 1$ tidak "menyambung beberapa titik yang diukur"; ia menyatakan bahwa *setiap* $x$ punya pasangan $y$. Di sini membaca nilai di antara dua titik bukan hanya boleh — itu justru inti dari grafiknya.

$$f(x) = 0{,}5x + 1, \quad x \in [0, 7]$$

Untuk fungsi seperti ini, tidak ada satu titik pun di selang $[0,7]$ yang "bolong". Bandingkan dengan diagram garis data kantin: bolongnya justru di mana-mana kecuali pada tujuh titik pengukuran.

## Cara saya menutup pelajaran di kelas

Karena saya tidak ingin pelajaran ini berhenti sebagai aturan hafalan — "diskret jangan disambung, kontinu boleh" — saya menutup pertemuan itu dengan aktivitas kecil. Saya minta setiap kelompok menyebutkan satu data dari kehidupan mereka, lalu memutuskan: diskret atau kontinu, dan *kenapa*. Hasilnya menarik dan tidak selalu seperti yang saya duga.

Data tinggi badan siswa per tanggal lahir? Mereka sempat berdebat — tinggi badan itu kontinu (bisa 151,3 cm), tapi data yang dicatat cuma satu per siswa, jadi titik-titiknya diskret tetapi *besaran yang diukur* kontinu. Data suhu ruang kelas yang dicatat setiap jam? Kontinu besarannya, diskret pengukurannya. Diskusi-diskusi kecil ini justru yang membuat mereka sadar bahwa keputusan menyambung-tidaknya bukan soal selera, tapi soal menjawab pertanyaan: **apakah di antara dua titik itu ada kenyataan yang sedang berlangsung?**

Di pertemuan berikutnya, saya sengaja menampilkan grafik hasil CBT kelas — rata-rata nilai per percobaan latihan — yang di aplikasi kami tampilkan sebagai titik tanpa garis. Ada siswa yang protes: "Pak, di aplikasi lain biasanya ada garisnya." Saya balik pertanyaan: "percobaan ke-2,5 itu kapan?" Dia tertawa, dan tidak ada lagi yang mempermasalahkan titik-titik yang berdiri sendiri itu.

## Penutup: gambar yang jujur pada datanya

Kalau Anda mengikuti tulisan-tulisan saya tentang TikZ, Anda tahu prinsip yang saya pegang: gambar pada bahan ajar harus jujur pada matematikanya. Perbedaan diskret–kontinu ini salah satu contoh favorit saya, karena pelanggarannya halus — grafiknya tetap "kelihatan benar" — padahal klaim matematisnya berbeda total. Sebuah diagram yang menyambung titik data kantin dengan garis tebal sedang diam-diam mengajarkan siswa bahwa 5,5 siswa itu ada. Tidak ada guru yang berniat mengajarkan itu, tapi gambarnya mengajarkan.

Karena itu setiap kali saya menyiapkan soal atau bahan presentasi yang memuat data, saya selalu mengambil jeda sebentar sebelum menggambar: variabel bebasnya apa, dan apakah di antara dua nilainya ada kenyataan? Kalau jawabannya tidak, titik-titiknya saya biarkan berdiri sendiri — dan justru di situ gambar itu jadi lebih jujur daripada sekadar cantik.

> 📎 **Berkas TikZ lengkap:** [titik-yang-disambung-atau-tidak-tikz.tex](tex/titik-yang-disambung-atau-tidak-tikz.tex) — siap kompilasi (butuh paket `tikz`).
