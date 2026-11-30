---
title: "Empat Warna yang Cukup: Menggambar Pewarnaan Peta dengan TikZ"
date: 2026-11-29T15:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Mengajak siswa mewarnai peta dengan aturan sederhana: daerah bertetangga tidak boleh senada. Dari sana muncul pertanyaan yang berujung pada Teorema Empat Warna."
featuredImage: "featured-image.webp"
tags: ["tikz", "teori graf", "pewarnaan", "media pembelajaran"]
categories: ["Matematika"]
math:
  enable: true

---

Minggu lalu saya membawa satu kegiatan yang kelihatannya sangat sederhana ke kelas VIII: sebuah lembar berisi peta wilayah fiktif — enam daerah yang saling menempel — dan kotak pensil warna. Satu-satunya aturan: **dua daerah yang bertetangga tidak boleh berwarna sama.** Dari aturan semacam ini, sebuah pertanyaan muncul hampir pasti di setiap kelas yang saya coba. *Sebenarnya butuh berapa warna?*

<!--more-->

## Mulai dari Kontes Berapa Krayon

Kegiatannya saya bungkus sebagai kontes: kelas dibagi berkelompok, dan kelompok yang berhasil mewarnai peta dengan paling sedikit warna menang. Pertarungan yang biasanya terjadi bukan soal siapa yang rapi, tapi siapa yang berani "hemat".

Ada kelompok yang langsung beramai-ramai mengambil lima krayon, "biar aman, Pak." Ada juga yang berkeras pakai dua warna saja — dan tentu saja kesandung di suatu tempat: dua daerah yang ternyata bertetangga (menempel di satu titik sudut saja pun sering diperdebatkan, apakah itu "bertetangga"? diskusi bagus, itu bonus) mendapat warna yang sama. Setelah beberapa menit negosiasi, satu kelompok berhasil dengan empat warna. Kelas berbisik: kok bisa cuma empat?

Di titik itulah saya ceritakan sesuatu yang cukup menggelitik untuk diceritakan kepada anak SMP: pertanyaan yang mereka barusan alami adalah salah satu soal paling terkenal dalam sejarah matematika — *Teorema Empat Warna*. Diklaim pertama tahun 1852, diuji puluhan tahun oleh para matematikawan, dan baru dibuktikan pada tahun 1976 dengan bantuan komputer yang memeriksa lebih dari seribu kasus. Anak-anak baru saja, dalam sepuluh menit, merasakan apa yang dirasakan para matematikawan selama lebih dari satu abad.

## Kenapa Peta, dan Kenapa Suka Menggoda Siswa

Peta wilayah punya daya tarik tersendiri. Anak-anak melihat peta Indonesia di dinding, peta kabupaten di kantor camat, bahkan peta zona di halaman olahraga. Semuanya punya sifat yang sama: daerah-daerah menempel, dan kalau semua daerah diberi warna sama, tidak ada yang bisa dibaca. Jadi pewarnaan bukan hiasan — dia bagian dari *keterbacaan*.

Dan yang menarik, setiap peta di dunia ini — betapa pun banyak dan betapa pun tidak beraturan daerahnya — bisa diwarnai hanya dengan empat warna tanpa dua tetangga senada. Klaim yang terdengar terlalu bagus. Siswa yang kritis pasti mencoba mengecoh: "Kalau daerahnya seperti spiral, Pak? Kalau bentuknya aneh?" Saya biarkan mereka mencoba. Semua usaha mengecoh gagal di tempat yang sama, dan kegagalan itu sendiri adalah pelajaran: aturannya tidak soal bentuk, tapi soal *hubungan antardaerah*.

Titik perdebatan klasik — dua daerah yang hanya bertemu di satu titik, seperti yang sering terjadi di perbatasan negara — juga bagus didiskusikan. Kesepakatan yang lazim: bertetangga artinya berbagi *garis* batas, bukan hanya titik. Jika dua daerah hanya bertemu di satu titik, mereka boleh senada. Tanpa kesepakatan ini teoremanya justru tidak berlaku.

## Menerjemahkan Peta Menjadi Gambar TikZ

Untuk bahan ajar, saya menggambar petanya sendiri dengan TikZ, bukan mengambil gambar dari internet. Selain soal hak dan konsistensi gaya, menggambar sendiri memaksa saya memikirkan setiap batas daerah — dan justru di situ perangkapnya muncul.

Versi yang saya pakai di kelas terlihat seperti ini (empat daerah, keempatnya saling bertemu di satu titik pusat):

```latex
\coordinate (P) at (5.6,3.5);
\fill[merah]  (0,0) -- (0,7) -- (2.5,7) -- (3.4,4.6) -- (P) -- (2.2,0) -- cycle;
\fill[kuning] (2.5,7) -- (11,7) -- (11,5.2) -- (7.6,4.3) -- (P) -- (3.4,4.6) -- cycle;
\fill[biru]   (0,0) -- (2.2,0) -- (P) -- (6.4,2.2) -- (5.2,0) -- cycle;
\fill[hijau]  (5.2,0) -- (6.4,2.2) -- (P) -- (7.6,4.3) -- (11,5.2) -- (11,0) -- cycle;
```

![](diagram-peta.png)
*Peta empat daerah yang dibangun dari satu titik pusat $P$: setiap pasangan daerah bertetangga berbagi garis batas, dan empat warna terbukti cukup.*

Perhatikan bahwa keempat daerah bertemu di satu titik $P$. Dengan kesepakatan "bertetangga = berbagi garis", keempat daerah ini boleh saja berbeda warna satu sama lain — dan itu memang yang terjadi. Bagus untuk didiskusikan: kalau titik temu itu di-"regang" menjadi segmen garis kecil, situasinya berubah dan empat warna menjadi *wajib*, bukan sekadar cukup.

Satu hal teknis yang saya pelajari dengan cara yang agak menyebalkan: saat menggambar peta dengan banyak `\fill`, mudah sekali menghasilkan celah kecil antar daerah — garis batas yang seharusnya tertutup justru menyisakan garis tipis warna latar. Solusinya sederhana tapi harus disiplin: setiap pasangan daerah bertetangga harus benar-benar berbagi *koordinat yang sama* (di kode di atas, semua daerah memakai titik $P$ yang sama, bukan dua titik yang kebetulan dekat). Kalau koordinatnya diketik dua kali dengan angka sedikit berbeda, celahnya muncul dan di layar proyektor langsung terlihat. Siswa yang teliti bahkan akan menunjuknya: "Pak, daerah ini bolong." Malu sedikit, tapi bagus — itu bukti mereka membaca gambar dengan sungguh-sungguh.

## Dari Peta ke Graf: Jembatan yang Bisa Dijelaskan ke Siswa

Bagian yang paling saya suka dari topik ini: peta bisa "diterjemahkan" menjadi sesuatu yang jauh lebih sederhana. Setiap daerah kita jadikan sebuah **titik**, dan setiap pasangan daerah yang bertetangga kita hubungkan dengan **garis**. Peta yang rumit tadi menjadi gambar yang terdiri hanya dari titik dan garis — yang matematikawan sebut **graf**.

Dan pertanyaan pewarnaan peta berubah bentuk: berapa warna yang dibutuhkan untuk mewarnai titik-titik graf sehingga tidak ada dua titik bertetangga yang senada? Masalah yang sama, tapi pakainya jauh lebih ringkas. Sekarang soal "bentuk daerah" benar-benar hilang — tinggal hubungan saja. Inilah kenapa bentuk spiral atau daerah aneh-aneh tidak bisa mengecoh teoremanya.

Kepada siswa saya menawarkan cara berpikirnya begini: dalam satu titik pertemuan, misal di titik $P$ pada peta empat daerah di atas, keempat daerah saling "mengintip". Mereka semuanya saling bertetangga sepasang-sepasang. Maka butuh empat warna berbeda — satu per daerah. Kalau titik temu itu hanya tiga daerah, tiga warna cukup di sekitar titik itu. Secara praktis, siswa bisa menghitung sendiri berapa "tuntutan warna" di setiap pertemuan.

Untuk latihan mandiri, peta yang saya berikan dikerjakan berpasangan: satu anak mewarnai, satunya memeriksa aturan. Peran pemeriksa ternyata lebih dibutuhkan daripada yang saya duga — dan lebih dicari juga. "Aku jadi pemeriksa dulu, ya" adalah kalimat yang lima tahun lalu tidak akan pernah saya dengar di kelas matematika.

## Teorema yang Dibuktikan Komputer: Bahan Refleksi, Bukan Cuma Cerita

Di penutup pembahasan, saya selalu menceritakan bagaimana teorema ini akhirnya dibuktikan: pada tahun 1976, Appel dan Haken mereduksi semua kemungkinan peta menjadi 1.936 konfigurasi dasar, lalu komputer memeriksa semuanya satu per satu. Tidak ada manusia yang bisa memeriksa sebanyak itu dengan tangan.

Reaksi siswa terbelah, dan pembelahan itu sendiri menarik. Ada yang merasa tidak nyaman: "Lalu matematikanya gimana kalau komputernya yang percaya?" Ada yang justru lega: "Berarti matematika boleh minta tolong mesin?" Perdebatan ini saya jalankan sepolanya, tanpa putusan mutlak — karena sebenarnya perdebatan itu masih hidup sampai sekarang di kalangan para matematikawan sendiri.

Dari sudut pandang saya sebagai guru, ini momen yang jarang: siswa SMP menyentuh pertanyaan filosofis tentang apa itu "bukti", bukan lewat ceramah, tapi lewat pengalaman mereka sendiri mencoba mengecoh teorema dan gagal. Ketika mereka mengalami sendiri betapa banyaknya kemungkinan yang harus diperiksa, klaim bahwa "komputer memeriksa 1.936 kasus" terasa nyata, bukan sekadar angka di buku.

## Menutup Lembar Kerja

Rencananya, pertemuan berikutnya saya lanjutkan dengan peta enam atau tujuh daerah yang lebih "berkerlip" — dan siswa diminta membuat peta mereka sendiri, menggambarnya di TikZ sederhana (atau sekadar kertas berpetak), lalu menukar dengan teman sebangku untuk diwarnai. Ada kepuasan tersendiri melihat anak-anak sengaja membuat peta yang *sulit* diwarnai — dan setelah itu menyadari bahwa empat warna tetap saja cukup. Keinginan mengalahkan teorema selalu kalah, dan kekalahan yang bisa diprediksi seperti itu anehnya justru bikin teoremanya makin dihormati.

Kalau Bapak/Ibu ingin mencoba, yang penting hanya tiga hal: peta dengan daerah yang cukup banyak, aturan yang ditegaskan sejak awal (bertetangga = berbagi garis batas), dan keberanian membiarkan satu pertanyaan besar menggantung di akhir pelajaran — pertanyaan yang jawabannya sudah ditunggu dunia selama 124 tahun.

> 📎 **Berkas TikZ lengkap:** [pewarnaan-peta.tex](tex/pewarnaan-peta.tex) — siap kompilasi (butuh paket `tikz`).
