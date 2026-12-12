---
title: "Menggambar Garis Best-Fit di Diagram Pencar dengan TikZ: Garis yang Mendekati, Bukan Menepati"
date: 2026-12-13T03:30:00+07:00
draft: false
authors: ["Gunanto"]
description: "Setelah siswa menggambar diagram pencar, langkah berikutnya adalah garis best-fit. Kisah mengajarkan garis yang mendekati data dengan TikZ."
featuredImage: "featured-image.png"
tags: ["TikZ", "statistika", "diagram pencar", "garis best-fit", "keterampilan proses"]
categories: ["Matematika"]
math:
  enable: true
---

Bapak/Ibu masih ingat tulisan saya sebelumnya tentang diagram pencar? Nah, kemarin pekan ini saya lanjutkan ke babak berikutnya yang ternyata jauh lebih menantang: menggambar garis best-fit. Kalau diagram pencar adalah foto kumpulan titik, garis best-fit adalah kalimat ringkas yang merangkum foto itu. Dan justru di sinilah murid-murid saya paling banyak berdebat.

## Garis yang Tidak Harus Lewat Semua Titik

Pertama kalinya saya minta siswa menggambar garis yang mewakili data pencaran di papan, hampir separuh kelas menggambar garis yang "rajin": garis yang menyentuh titik sebanyak mungkin, meskipun harus belok-belok seperti ular. Ada yang bahkan menghubungkan titik demi titik persis seperti diagram garis.

Ketika saya tanya, "Apakah garis ini mewakili kecenderungan data?", seorang siswa bernama Farhan menjawab dengan percaya diri, "Iya, Bu—eh, Pak, kan semua titik dilewati!" Saya justru senang mendengar jawaban itu, karena di sanalah miskonsepsinya tampak jelas: siswa menganggap tugas garis adalah *mengunjungi* titik, padahal tugasnya adalah *merangkum* kecenderungan.

Kami lalu bicara tentang kata "best". Terbaik untuk apa? Bukan terbaik dalam lewat, tapi terbaik dalam memprediksi. Garis yang baik membuat tebakan kita tentang nilai yang belum diukur jadi masuk akal. Itu artinya garis boleh melewati sisi kiri kumpulan titik dan mengorbankan satu titik di kanan, asalkan secara keseluruhan ia "tengah-tengah" di antara awan titik.

## Data dari Kelas Sendiri

Supaya diskusinya tidak menggantung di angka fiktif, kami memakai data sederhana: lama belajar (dalam jam) dan skor latihan soal dari delapan siswa. Data kecil, delapan titik saja, supaya menggambar garisnya masih bisa dilakukan tangan di kertas berpetak. Delapan titik juga cukup untuk memunculkan wajah hubungan: makin lama belajar, makin tinggi skor — tapi tidak rapi, ada siswa yang belajar lama tapi skornya biasa saja, dan ada yang belajar sebentar tapi manjur.

Data seperti inilah yang membuat garis best-fit jadi menarik. Kalau datanya persis segaris, siswa tinggal memerangkan penggaris dan tidak ada pembelajaran apa pun. Tepat karena datanya "agak kacau", siswa harus menimbang: garis mana yang paling adil?

![](garis-best-fit-tikz.png)

*Diagram pencar data kelas dengan garis best-fit hasil pemilihan bersama siswa. Perhatikan garis tidak lewat semua titik — dan justru itu yang jujur.*

![](garis-kandidat.png)

*Tiga garis kandidat yang kami bandingkan di papan: terlalu curam, terlalu datar, dan pas. Siswa memilih yang putih setelah mencoba memakainya untuk memprediksi.*

## Menimbang Garis di Atas Kertas Berpetak

Metode yang saya pakai di kelas adalah metode sederhana yang sering diajarkan di SMP: ambil garis yang melewati "tengah" kumpulan titik. Ada dua petunjuk yang saya tekankan.

Pertama, garis harus mengikuti arah kumpulan titik. Kalau titik-titik cenderung naik, garisnya miring naik; kalau mendatar, garisnya mendatar. Ada satu kelompok yang awalnya menggambar garis turun padahal datanya naik, hanya karena satu titik ekstrem di pojok. Kami bahas kenapa satu titik tidak boleh membajak seluruh garis.

Kedua, jumlah titik di atas garis dan di bawah garis kira-kira seimbang, dan jarak titik-titik yang tidak dilewati kira-kira sama di kedua sisi. Ini bukan definisi matematika yang formal seperti kuadrat terkecil di kuliah statistika, tapi intuisinya sama: garis yang membuat sisa-sisa selisihnya sekecil mungkin dan tidak berat sebelah.

Di papan tulis kami bandingkan tiga garis kandidat yang saya gambar beda warna: satu terlalu curam, satu terlalu datar, satu pas. Siswa memilih garis ketiga bukan karena saya yang bilang, tapi karena mereka mencoba menggunakannya memprediksi: "Kalau ada siswa belajar 6 jam, skornya kira-kira berapa?" Garis yang pas memberi tebakan yang masuk akal; garis yang curam memberi tebakan yang berlebihan.

## Memindahkan Keputusan Itu ke TikZ

Setelah keputusan garis dibuat di kertas, barulah saya gambar ulang semuanya dengan TikZ untuk lembar kerja. Di sinilah saya justru belajar sesuatu: ketika menuliskan koordinat titik demi titik di kode, saya harus memutuskan posisi garis dengan angka yang pasti. Tidak ada lagi "kira-kira di situ". TikZ memaksa kejujuran geometris — dan justru itu yang membuat gambar hasilnya bisa dipertanggungjawabkan.

Kode intinya seperti ini:

```latex
\begin{tikzpicture}[x=1cm, y=0.5cm]
  % bidang: jam belajar 0-8, skor 0-100
  \draw[gray!60, very thin] (0,0) grid (8,20);
  \draw[->] (0,0) -- (8.4,0) node[below right] {jam belajar};
  \draw[->] (0,0) -- (0,21) node[above] {skor};

  % titik data (jam, skor/5)
  \foreach \x/\y in {1/6, 2/10, 2.5/7, 3.5/13, 4/11, 5/15, 6/16, 7.5/18}
    \fill[white!20!F7B538] (\x,\y) circle (3.2pt);

  % garis best-fit: lewat (0.5,5) dan (7.5,18)
  \draw[white, very thick] (0.5,5) -- (7.5,18);
\end{tikzpicture}
```

Perhatikan garis best-fit didefinisikan hanya oleh dua titik pilihannya sendiri, bukan oleh titik data. Itu keputusan penting yang saya taruh sengaja: garis best-fit bukan milik salah satu titik data, ia berdiri sendiri di tengah kumpulan. Kalau Bapak/Ibu ingin garis yang sedikit berbeda, cukup ubah dua koordinat itu dan seluruh kesimpulan gambar ikut berubah — perubahan yang terlihat langsung, dan bagus untuk diskusi kelas.

Kalau ingin lebih serius, TikZ juga bisa menghitung: pakai plot dengan koordinat yang dihitung, atau bahkan lingkaran sumbu yang membandingkan prediksi garis dengan data. Tapi untuk lembar kerja SMP, garis dua titik sudah cukup jujur dan tidak menakutkan siswa dengan kode yang panjang.

## Yang Membuat Saya Terpikir Panjang

Ada satu momen yang tidak ingin saya lupakan dari pekan ini. Setelah garis sepakat digambar, seorang siswa bertanya, "Pak, kalau nanti ada siswa baru yang belajar 0 jam, berapa skornya?" Kami baca dari grafik: sekitar 25-30. Lalu saya balik bertanya, "Berapa yang kita inginkan?" Dia menjawab pelan, "Nol, Pak. Karena kalau nggak belajar ya nggak bisa."

Itu peluang emas untuk bicara tentang batasan model. Garis best-fit menjawab "kira-kira berapa, kalau pola yang terlihat terus berlaku" — bukan kebenaran yang berlaku ke mana saja. Di luar jangkauan data, tebakan garis menjadi rapuh. Siswa kelas VIII bisa menangkap ide ini kalau kita memberi kesempatan lewat pertanyaan yang jujur.

Buat saya, garis best-fit adalah materi yang mengajarkan sesuatu yang lebih besar dari statistika: bahwa ringkasan selalu mengorbankan detail demi gambaran umum, dan tugas kita adalah memastikan pengorbanan itu adil. Gambar yang jujur di TikZ hanya alat. Pertanyaan siswa yang jujur itu intinya.

Kalau Bapak/Ibu mau langsung memakai atau menyesuaikan gambar ini, berkas lengkapnya saya siapkan di bawah — tinggal kompilasi dan ganti angka datanya dengan data kelas Bapak/Ibu sendiri.

> 📎 **Berkas TikZ lengkap:** [garis-best-fit.tex](tex/garis-best-fit.tex) — siap kompilasi (butuh paket `tikz`).
