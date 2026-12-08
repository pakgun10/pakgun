---
title: "Enam Garis Kuning: Memperkenalkan Kombinasi tanpa Menyebut Rumusnya Lebih Dulu"
date: 2026-12-08T16:30:00+07:00
draft: false
authors: ["Gunanto"]
description: "Cerita kelas tentang mengajar kombinasi kelas VIII mulai dari garis penghubung antar siswa, bukan dari rumus faktorial."
featuredImage: "featured-image.png"
tags: ["kombinasi", "peluang", "tikz", "media pembelajaran"]
categories: ["Matematika"]
math:
  enable: true
---

Ada satu momen yang saya ingat betul dari pengajaran kombinasi tahun lalu. Saya baru selesai menjelaskan soal sederhana: dari empat siswa, dipilih dua untuk menjadi petugas piket. Seorang siswa di bangku tengah, Raihan, mengangkat tangan dan bertanya, "Pak, kalau Ani dipilih duluan terus Budi kemudian, apa bedanya sama Budi duluan terus Ani?"

Pertanyaan itu justru menjadi jalan masuk terbaik untuk seluruh materi hari itu. Saya diam sebentar — lima detik yang sudah saya latih sejak lama, supaya siswa lain ikut berpikir — lalu saya balik bertanya ke kelas: "Menurut kalian, piketnya berubah tidak kalau urutannya dibalik?" Kelas berbunyi gemuruh kecil, setengah jawab "tidak", setengah ragu. Dari titik itulah kombinasi mulai berpijak di kepala mereka: yang penting siapa saja yang terpilih, bukan urutan pemilihannya.

<!--more-->

## Kombinasi Selalu Kalah Populer dari Permutasi

Kalau diperhatikan, di banyak buku, kombinasi diperkenalkan setelah permutasi, dan sering kali hanya sebagai "permutasi yang dibagi urutan". Rumusnya muncul cepat:

$$C_k^n = \frac{n!}{k!\,(n-k)!}$$

Masalahnya, bagi siswa kelas VIII yang baru saja akrab dengan faktorial, rumus ini terasa seperti sulap. Angka-angkanya benar, hasilnya benar, tapi mengapa faktorial penyebut begitu, dan mengapa harus dibagi dua, tidak pernah mereka lihat dengan mata. Yang mereka pegang adalah prosedur, bukan pengertian.

Saya mengalami sendiri betapa rapuhnya prosedur tanpa makna. Di ulangan, sebagian siswa rajin mencocokkan rumus, tapi begitu soalnya berbunyi "membentuk kata dua huruf dari empat huruf yang tersedia" — yang jelas-jelas membedakan urutan — mereka tetap menjawab dengan rumus kombinasi. Sebaliknya, soal piket yang tidak memedulikan urutan dijawab dengan permutasi. Rumusnya hafal, pemisahan situasinya belum.

## Menggambar Pasangan, Bukan Menghitung Urutan

Tahun ini saya mencoba jalan lain. Sebelum menyebut istilah kombinasi, saya mulai dari hal yang sangat konkret: berapa banyak pasangan yang bisa dibentuk dari empat siswa?

Karena saya gemar membawa TikZ ke kelas, saya gambar empat lingkaran — Ani, Budi, Cici, dan Dwi — lalu menghubungkan setiap dua lingkaran dengan garis. Yang menarik, siswa langsung paham "pasangan" secara visual: satu garis berarti satu pasangan.

![Enam pasangan dari empat siswa: satu garis kuning berarti satu pasangan, dan urutan tidak dihitung](diagram-kombinasi.png)

Gambar ini saya buat dengan kode TikZ yang sengaja sederhana, supaya bisa saya tulis langsung di papan digital atau cetak sebagai bagian soal:

```latex
\foreach \x/\y/\n in {0/3.4/Ani, 2/2.0/Budi, 4/3.4/Cici, 6/2.0/Dwi} {
  \node[titik] (s\x) at (\x,\y) {};
}
\draw[pasang] (s0) -- (s2);
\draw[pasang] (s0) -- (s4);
% ... dan seterusnya untuk semua pasangan
```

Dari gambar itu, kegiatan kelasnya sederhana: siswa diminta menghitung ada berapa garis. Banyak yang mulai menebak — "enam, Pak" — tapi ketika saya minta menunjukkan garis mana saja yang sudah dihitung, barulah mereka sadar perlunya cara menghitung yang sistematis supaya tidak ada pasangan yang terlewat atau terhitung dua kali.

Di sinilah saya mengantar mereka menyusun hitungan: Ani bisa berpasangan dengan tiga orang, Budi dengan dua orang yang belum terhitung, Cici dengan satu. Total $3+2+1=6$. Tanpa faktorial, tanpa rumus, jumlahnya sudah tiba dengan jalan yang bisa dijelaskan ulang oleh siswa mana pun.

## Ketika Rumus Akhirnya Datang, Ia Punya Alamat

Baru setelah hitungan $3+2+1$ melekat, saya tarik ke arah rumus. Saya tanyakan: kalau siswanya bukan empat tapi dua puluh, mau menggambar dua puluh lingkaran dan menghitung garis satu-satu? Di situlah kita butuh mesin hitung, dan rumus kombinasi datang bukan sebagai hukum yang diturunkan dari langit, melainkan sebagai alat yang menggantikan hitungan manual.

Bahkan proses membaginya pun bisa dibaca dari gambar. $4 \times 3$ menghitung setiap pasangan dua kali — Ani-Budi dan Budi-Ani dihitung terpisah — maka dibagi $2$. Ini persis yang ditunjukkan penyebut $2!$ pada rumus:

$$C_2^4 = \frac{4!}{2!\,2!} = \frac{24}{4} = 6$$

Saat rumus tiba dengan alamat seperti ini, siswa yang bertanya "kenapa dibagi dua" bisa dijawab dengan menunjuk gambar, bukan dengan "memang begitu rumusnya".

## Satu Kelas yang Berbeda

Yang paling saya nikmati dari pendekatan garis-penghubung ini adalah berubahnya watak pertanyaan di kelas. Dahulu, setelah rumus, pertanyaan siswa biasanya teknis: "Pak, ini permutasi atau kombinasi?" — mereka mencari tanda pengenal agar tahu rumus mana yang dipakai. Kini pertanyaannya bergeser ke makna: "Pak, kalau petugasnya tiga orang, garisnya gimana?", atau bahkan dari Raihan versi baru: "Kalau satu garis satu pasangan, berarti banyak garis itu kayanya setengah dari $4 \times 3$, ya?"

Anak yang menemukan bahwa $C_2^4 = \frac{4 \times 3}{2}$ dengan logikanya sendiri — itu momen yang tidak bisa saya ganti dengan apapun. Ia menemukan rumus sebelum saya menuliskannya.

Saya juga mulai terbiasa menyisipkan soal pembanding berdampingan: satu soal piket (urutan tak penting) dan satu soal membentuk susunan dua angka (urutan penting), keduanya dari empat siswa yang sama. Siswa yang sudah melewati gambar garis jarang tertukar lagi, karena mereka membaca situasinya dulu, bukan mencocokkan bentuk soal dengan rumus.

## Gambar yang Jujur, Rumus yang Berumah

Kalau saya boleh menarik pelajaran yang lebih umum dari pengalaman kecil ini, mungkin begini: rumus matematika itu seperti tamu. Kalau datang tanpa dikenal, ia dianggap aneh dan dihafal saja demi sopan santun. Kalau datang setelah dikenali — lewat gambar, hitungan manual, dan pertanyaan siswa — ia diterima di rumah dan bisa diajak bicara.

TikZ membantu saya menghadirkan tamu itu lebih awal. Gambar enam garis kuning itu sederhana, hanya butuh sepuluh baris kode, tapi ia melakukan pekerjaan yang tidak bisa dilakukan definisi formal: membuat kata "pasangan" terlihat, dihitung, dan bisa ditunjuk dengan jari.

Dan seperti biasa, saya menyimpan kode lengkapnya di sini, siap dipakai rekan guru lain yang ingin mencobanya di kelas masing-masing.

> 📎 **Berkas TikZ lengkap:** [kombinasi-tikz.tex](tex/kombinasi-tikz.tex) — siap kompilasi (butuh paket `tikz`).
