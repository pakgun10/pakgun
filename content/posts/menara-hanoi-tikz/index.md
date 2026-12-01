---
title: "Menara Hanoi dengan TikZ: Cakram yang Berpindah dan Pola yang Tersembunyi di Baliknya"
date: 2026-11-30T16:30:00+07:00
draft: false
authors: ["Gunanto"]
description: "Permainan Menara Hanoi ternyata hampir tidak pernah muncul di buku paket, padahal melatih pola bilangan dan berpikir rekursif dengan cara yang bisa dilihat mata. Saya menggambarnya dengan TikZ supaya siswa bisa melihat posisi cakram tahap demi tahap."
featuredImage: "featured-image.webp"
tags: ["TikZ", "pola bilangan", "rekursi", "media pembelajaran"]
categories: ["Matematika"]

math:
  enable: true
---

Permainan yang saya sebut menara ini sebenarnya cuma tiga tiang dan beberapa kepingan kayu bulat dengan ukuran berbeda. Di tempat saya, versi aslinya sulit dicari, tapi versi kardusnya bisa saya buat sendiri: potongan karton tebal yang dipotong melingkar dengan tiga ukuran, dicat kuning agar terlihat di bangku belakang. Aturannya sederhana: pindahkan seluruh tumpukan dari tiang A ke tiang C, satu cakram tiap langkah, dan tidak boleh meletakkan cakram besar di atas cakram kecil.

<!--more-->

Yang membuat saya penasaran pertama kali bukan permainannya, tapi angkanya. Tiga cakram butuh 7 langkah. Empat cakram butuh 15. Lima cakram butuh 31. Setiap kali jumlah cakram bertambah satu, jumlah langkah tidak bertambah satu atau dua, melainkan *berlipat ganda lalu dikurangi satu*. Angka seperti ini jarang muncul begitu saja di kehidupan kelas, dan justru karena itu layak dihadirkan.

## Memulai dari yang bisa dipegang

Saya biasanya mulai dengan tiga cakram saja. Kelas VII boleh mencoba langsung dengan karton di meja. Peraturan saya satu: setiap perpindahan dicatat dengan gambar sederhana — A, B, atau C, menunjukkan ke mana cakram pindah. Tanpa pencatatan, anak-anak akan berputar-putar dan lupa sudah mencoba jalur mana. Pencatatan ini sebenarnya sudah setengah dari pelajaran matematikanya: bukti langkah demi langkah yang bisa diperiksa ulang.

Tiga cakram, kebanyakan kelompok selesai dalam beberapa menit. Tujuh langkah. Lalu saya taruh cakram keempat dan minta mereka mencoba lagi. Di sinilah kelas biasanya berubah suasana. Empat cakram butuh lima belas langkah, dan hampir semua kelompok tersesat di tengah jalan — biasanya saat cakram terbesar sudah berpindah ke C tapi sisa tumpukannya "salah alamat" di tiang B. Beberapa kelompok menyerah dan menebak-nebak. Yang berhasil, umumnya tanpa sadar sudah memakai ide yang sama: jangan pikirkan semua cakram sekaligus, pikirkan tumpukan atas sebagai satu bungkusan.

## Ide rekursi yang tidak perlu diberi nama dulu

Ide itulah yang akhirnya saya gali di papan tulis. Untuk memindahkan $n$ cakram dari A ke C:

1. pindahkan $n-1$ cakram atas ke tiang B (pakai C sebagai tempat bantu),
2. pindahkan cakram terbesar ke C,
3. pindahkan $n-1$ cakram dari B ke C (pakai A sebagai bantu).

Siswa kelas VII tidak perlu tahu kata "rekursi" untuk merasakan pola ini. Yang penting mereka melihat bahwa soal yang besar selalu berubah menjadi soal yang sama tapi lebih kecil. Baru setelah pola langkahnya muncul saya tuliskan rumusnya: banyak langkah untuk $n$ cakram adalah

$$S(n) = 2^n - 1.$$

Kami uji bersama: $S(3) = 2^3-1 = 7$, $S(4) = 2^4-1 = 15$, $S(5) = 2^5-1 = 31$. Pencocokan angka dengan pengalaman tangan mereka — "iya, lima cakram rasanya memang panjang sekali" — membuat rumus ini terasa ditemukan, bukan diturunkan dari langit. Ada satu siswa yang bahkan menanya: "kalau cakramnya 64, Pak?" Saya tinggal tunjukkan: $2^{64}-1$ langkah. Kalau satu langkah satu detik tanpa henti, melebihi lima ratus miliar tahun. Kelas senyap sesaat. Angka sebesar itu tidak pernah bisa saya jelaskan serius di bagian lain kurikulum dengan cara yang terasa sesungguhnya.

## Menggambarnya dengan TikZ supaya jujur

Masalahnya, ilustrasi Menara Hanoi di internet umumnya tidak sesuai dengan aturan yang saya ajarkan: cakramnya sama besar, atau tumpukannya tertukar urutan, atau tiangnya tidak jelas. Untuk bahan ajar, saya menggambar sendiri dengan TikZ. Diagram dasar yang saya pakai di kelas menampilkan tiga tiang dan keempat cakram di posisi awal, lengkap dengan labelnya:

![Posisi awal Menara Hanoi dengan empat cakram di tiang A; lebar cakram disusun menurun dan diberi label eksplisit](hanoi-awal.png)

*Posisi awal permainan: cakram 4 (terbesar) sampai cakram 1 (terkecil) bertumpuk di tiang A. Lebar setiap cakram saya buat turun teratur supaya urutannya tidak bisa disangkal.*

Bagian penting dari kodenya seperti ini:

```latex
% cakram di tiang A: lebar menurun, tinggi naik 0.45 tiap lapis
\foreach \w/\h/\op in {2.4/0/1, 1.8/0.45/0.75,
                       1.2/0.9/0.55, 0.6/1.35/0.35}{
  \fill[aksen, opacity=\op, rounded corners=2pt]
    (-\w/2, \h) rectangle (\w/2, \h+0.4);
}
```

Yang saya sukai dari cara menggambar ini: lebar cakram ditulis eksplisit — 2.4, 1.8, 1.2, 0.6 — dan siswa yang membaca gambar bisa mengukur sendiri di layar kalau penasaran. Tidak ada ruang untuk gambar yang "kurang lebih". Ketika nanti kita membahas langkah ketiga atau keempat, saya tinggal mengubah posisi `\foreach`-nya; geometri tiap keadaan tumpukan selalu konsisten dengan aturan permainan, karena konsistensi itu dijaga oleh angka di dalam kode, bukan oleh tangan saya yang menggambar.

## Dari permainan ke pola bilangan

Setelah sesi karton, kami kembali ke pola. Saya tulis di papan: 1, 3, 7, 15, 31, dan tanyakan apa hubungannya. Jawaban klasik yang muncul: "selalu dikali dua dikurangi satu". Bagus, tapi saya dorong lebih jauh — coba lihat selisihnya: 2, 4, 8, 16. Selisih antar suku justru bilangan pangkat dua. Perhatikan:

$$S(n) = 1 + 2 + 4 + \dots + 2^{n-1} = 2^n - 1.$$

Jadi jumlah langkah ternyata sama dengan *penjumlahan semua pangkat dua sebelum $n$*. Ini persis pola yang pernah kami temukan lewat segitiga kotak-kotak di materi pola bilangan, dan murid yang ingat pelajaran itu langsung menyambung sendiri. Momen seperti ini yang selalu saya tunggu: bukan saya yang menunjukkan hubungan antarmateri, tapi mereka.

Untuk penutup, biasanya saya beri tantangan rumah yang ringan: berapa langkah enam cakram, dan coba buktikan dengan mencatat permainan versi aplikasi atau gambar. Anak yang punya HP banyak yang menemukan simulasi Menara Hanoi gratis, dan justru itu baik — mereka mencocokkan catatan tangan dengan mesin. Yang saya larang hanya satu: jangan berhenti di jawaban mesin tanpa catatan langkahnya.

## Kenapa topik ini layak masuk kelas SMP

Menara Hanoi tidak ada di buku paket kelas manapun yang saya pegang, dan mungkin karena itu jarang diajarkan. Padahal ia menyentuh tiga hal sekaligus dalam satu kegiatan: pola bilangan (kurikulum kelas VIII), penalaran langkah demi langkah, dan pengalaman bahwa soal besar bisa dipecah jadi soal kecil. Ketiganya lebih mahal harganya daripada sekadar hafalan rumus $2^n-1$.

Kalau Bapak/Ibu ingin mencoba, perangkatnya murah: karton, gunting, dan tiga gelas plastik sebagai tiang sudah cukup untuk satu kelompok. TikZ-nya justru bagian yang paling hemat tenaga, karena sekali templatnya jadi, semua keadaan tumpukan tinggal digeser angkanya.

> 📎 **Berkas TikZ lengkap:** [menara-hanoi.tex](tex/menara-hanoi.tex) — siap kompilasi (butuh paket `tikz`).
