---
title: "Menggambar Poligon Bintang dengan TikZ: Lima Lompatan yang Tertutup Sempurna"
date: 2026-12-03T09:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Pentagram ternyata bisa digambar dalam satu perintah TikZ, asal kita paham aturan lompatnya. Catatan kecil tentang poligon bintang, modulo, dan kegembiraan siswa saat garisnya tertutup sendiri."
featuredImage: "featured-image.png"
tags: ["tikz", "geometri", "poligon", "peluang"]
categories: ["Matematika"]
math:
  enable: true
---

Ada satu bentuk yang pasti membuat kelas kelas VII mendadak ramai kalau saya gambar di papan: bintang lima. Bukan bintang yang ditulis simbol di buku nilai, tapi bintang yang digambar lima garis lurus tanpa mengangkat kapur. Hampir semua anak pernah mencobanya sendiri — biasanya di sudut buku tulis, biasanya hasilnya miring, satu ujung terlalu panjang, satu lagi tumpul. Lalu saya selalu lempar pertanyaan yang sama: "Kalau kita mau menggambar bintang itu dengan komputer, garisnya harus menyebut koordinat mana saja?"

Hampir selalu ada yang menjawab, "Tinggal sambungin ujung ke ujung kanan sebelahnya, Pak." Dan di situlah jebakan menariknya terbuka: ternyata **tidak**. Kalau lima titik di keliling lingkaran disambung berurutan — titik nol ke titik satu, titik satu ke titik dua, dan seterusnya — hasilnya bukan bintang, melainkan pentagon biasa. Bintang baru muncul kalau garisnya **melompat**. Artikel ini adalah catatan saya tentang lompatan itu, dan bagaimana TikZ memaksa saya menjelaskannya dengan lebih jujur.

![Pentagram yang digambar dengan satu perintah: lima titik di keliling lingkaran, disambung dengan lompatan dua langkah](pentagram.png)

*Pentagram hasil satu perintah \foreach: lima titik, lima lompatan, garis tertutup kembali ke titik awal.*

## Titik-titik di keliling lingkaran

Saya mulai dari lima titik yang jajarannya rapi: letakkan di keliling sebuah lingkaran, dengan jarak sudut yang sama. Kalau lingkaran kita bagi lima, setiap jarak adalah $360^\circ / 5 = 72^\circ$. Di TikZ, koordinat polar membuat ini sangat sederhana:

```latex
\foreach \k in {0,1,2,3,4} {
  \coordinate (P\k) at ({90 + 72*\k}:1);
}
```

Perintah ini menempatkan $P_0$ di atas (saya mulai dari $90^\circ$ supaya ada satu ujung bintang yang menghadap ke atas — lebih ramah untuk anak-anak), lalu $P_1$ sebesar $72^\circ$ searah jarum jam... eh, di TikZ berlawanan arah jarum jam, jadi $P_1$ ada di kiri atas, $P_2$ di kiri bawah, $P_3$ di kanan bawah, dan $P_4$ di kanan atas. Angka sudutnya: $90^\circ$, $162^\circ$, $234^\circ$, $306^\circ$, dan $18^\circ$.

Sejauh ini belum ada yang spektakuler. Anak-anak di kelas saya biasanya juga sanggup menandai lima titik itu di kertas berpetak, walaupun dengan sedikit gesekan karena memakai busur derajat. Bagian yang menarik justru setelahnya.

## Aturan lompat dua langkah

Bagian intinya cuma satu kalimat: **sambung setiap titik ke titik dua langkah setelahnya, lalu ulangi sampai kembali ke awal.** Dari $P_0$ kita melompat ke $P_2$, dari $P_2$ ke $P_4$, dari $P_4$ ke... tunggu, indeks setelah $P_4$ kalau ditambah dua jadi enam — padahal titik kita cuma lima. Di sinilah saya mengenalkan ide yang sebenarnya anak-anak sudah hafal dari jam dinding: **setelah melewati angka terakhir, kita kembali ke awal.** Enam berarti satu. Dalam bahasa matematika: indeksnya dihitung modulo 5.

Jadi urutan lengkapnya: $P_0 \to P_2 \to P_4 \to P_1 \to P_3 \to P_0$. Lima lompatan, dan garis terakhir ternyata sampai tepat di titik awal. Di TikZ, semuanya bisa ditulis dalam satu perintah gambar:

```latex
\draw[line width=1.1pt, blue!60!black]
  (P0) -- (P2) -- (P4) -- (P1) -- (P3) -- cycle;
```

Tidak ada perhitungan koordinat yang saya tulis manual. Tidak ada gesekan-gesekan mencari titik potong. Lima titik yang sudah ada, lima segmen garis, selesai.

Versi tanpa `\foreach`, dengan sudut yang ditulis eksplisit, akan terlihat seperti ini:

```latex
\draw (90:1) -- (234:1) -- (18:1) -- (162:1) -- (306:1) -- cycle;
```

Perhatikan pola sudutnya: $90^\circ \to 234^\circ \to 18^\circ \to 162^\circ \to 306^\circ$. Setiap kali sudut bertambah $144^\circ$ — dua kali $72^\circ$ — dan kalau melewati $360^\circ$ kita cukup memutar ulang, sama seperti indeks yang kembali ke nol. Karena $144 \times 5 = 720 = 2 \times 360^\circ$, putaran totalnya genap dua lingkaran, dan di sanalah garis menemukan titik awalnya lagi.

## Kenapa garisnya tertutup? Pertanyaan yang menyelamatkan pelajaran

Setelah gambar jadi, biasanya ada satu-dua siswa yang bertanya hal yang persis saya harapkan: "Kenapa kok pas, Pak? Kenapa garis terakhirnya mentok tepat di titik awal?"

Pertanyaan ini layak dilambungkan ke seluruh kelas, bukan dijawab langsung. Anak-anak biasanya mencoba sendiri dengan lompatan lain: kalau lompatnya satu langkah, hasilnya pentagon — dan garisnya juga tertutup. Kalau lompatnya tiga langkah? Ternyata bentuknya sama dengan lompatan dua, hanya arah jalannya terbalik. Kalau lompatan empat? Sama dengan lompatan satu. Dan kalau lompatannya lima langkah — sama dengan nol — yang muncul cuma garis-garis lurus keluar dari pusat, seperti roda berjari-jari.

Ada pola di sini, dan siswa yang jeli akan menemukannya sebelum saya sebut: **lompatan yang jumlahnya lima (atau kelipatannya) membuat garis tertutup kembali ke awal, sementara lompatan yang tidak habis dibagi lima membuat jalur mengelilingi berkali-kali sebelum tertutup.** Untuk bintang lima dengan lompatan dua, jalurnya sudah tertutup setelah satu putaran penuh karena $2 \times 5 = 10$, dan 10 habis dibagi 5. Ide yang sama, hanya dengan angka berbeda, bisa langsung dicoba untuk bintang tujuh atau bintang delapan — dan di kelas lain saya pernah mencobanya sebagai tugas lanjutan.

Yang saya suka dari diskusi kecil ini: konsep modulo — yang biasanya muncul jauh di kemudian hari — disentuh lewat sesuatu yang anak-anak sudah pegang sejak kecil, yaitu jam dinding dan lompatan keliling. Tidak perlu istilah "aritmetika modular" dulu; cukup "kalau kelewat, ulang dari awal".

## Notasi bintang yang muncul di literatur

Kalau rekan guru menemukan tulisan tentang poligon bintang di buku atau internet, akan ada notasi seperti {$5/2$} atau poligon bintang "5-gram". Angka 5 adalah jumlah titiknya, angka 2 adalah lompatannya. Dengan notasi ini bintang tujuh bisa menjadi {$7/2$} atau {$7/3$} — dua bentuk berbeda dari jumlah titik yang sama — dan percobaan cepat di TikZ akan menunjukkan kenapa keduanya tidak sama. Saya tidak masuk terlalu jauh di kelas SMP, tapi mencantumkan notasi ini di papan kadang membuat satu-dua anak menuliskannya di buku seperti sedang menyimpan kunci rahasia.

## TikZ memaksa kejujuran geometri

Pengalaman saya selama ini: menggambar di papan tulis memaafkan banyak kekasaran. Bintang yang sedikit miring tetap dibaca sebagai bintang. TikZ tidak sebaik itu — dan justru itu gunanya. Kalau lompatannya salah satu langkah, komputer tidak "mengertikan"; yang keluar benar-benar pentagon, dan siswa yang memperhatikan akan langsung protes. Ketidak-sabarannya komputer terhadap kesalahan membuat kesalahan jadi terlihat, dan melihat kesalahan sendiri adalah pelajaran yang tidak bisa saya ganti dengan penjelasan.

Karena itu juga, kode di artikel ini sengaja saya tulis dengan langkah yang bisa diikuti satu per satu: buat titiknya dulu, cek satu per satu, baru sambung. Rekan-rekan yang ingin langsung memakainya bisa menyalin berkas lengkap di bawah — sudah saya cek dan bisa dikompilasi utuh tanpa paket tambahan selain `tikz`.

> 📎 **Berkas TikZ lengkap:** [poligon-bintang-tikz.tex](tex/poligon-bintang-tikz.tex) — siap kompilasi (butuh paket `tikz`).

## Penutup: lompatan kecil yang membuka pintu

Saya tidak pernah menyangka bahwa bentuk yang paling sering dicoret di sudut buku siswa bisa jadi pintu masuk untuk ide sebesar modulo dan poligon bintang beraturan. Tapi kelas sering bekerja seperti itu: kita tidak memilih pintunya, kita hanya harus waspada ketika satu pintu terbuka. Lima titik, lima lompatan, satu garis yang tertutup dengan sempurna — dan di tengah kegembiraan itu, tanpa diumumkan, anak-anak baru saja berlatih berpikir tentang pola, sisa pembagian, dan kenapa beberapa jalur kembali ke rumah sementara yang lain terus mengelilingi.

Kalau Bapak/Ibu ingin mencobanya di kelas, saran saya sederhana: jangan langsung tunjukkan kodenya. Gambar dulu pentagon hasil sambungan berurutan, biarkan anak-anak mengakui bahwa itu bukan bintang, lalu tanyakan bagaimana garisnya seharusnya berjalan. Jawaban mereka, biasanya, lebih kreatif daripada yang saya siapkan di kepala.
