---
title: "Seratus Lampu di Koridor: Misteri Prima yang Saya Bawa ke Kelas VII"
date: 2026-11-30T18:30:00+07:00
draft: false
authors: ["Gunanto"]
description: "Sebuah teka-teki lama tentang seratus lampu yang ditekan berulang-ulang ternyata menjadi cara terbaik untuk membuat siswa menemukan sendiri peran bilangan kuadrat dan faktorisasi prima. Catatan dari kelas VII."
featuredImage: "featured-image.webp"
tags: ["bilangan prima", "faktorisasi", "pola bilangan", "pembelajaran aktif", "Kelas VII"]
categories: ["Pembelajaran Matematika"]
math:
  enable: true
---

Kelas VII kemarin saya datang membawa satu pertanyaan saja, tanpa slide, tanpa soal latihan, tanpa rumus di papan tulis. Saya hanya meminta lampu kelas dimatikan sekejap, lalu menyalakannya kembali, dan menulis di papan: *"Di sebuah koridor panjang ada seratus lampu, semuanya masih mati. Seratus anak lewat berjalan satu per satu. Anak pertama menekan saklar setiap lampu nomor satu, dua, tiga, dan seterusnya — semua lampu menyala. Anak kedua menekan saklar setiap lampu bernomor kelipatan dua — lampu nomor dua, empat, enam, dan seterusnya, sehingga lampu-lampu itu mati lagi. Anak ketiga menyentuh setiap lampu kelipatan tiga, anak keempat kelipatan empat, dan begitu terus sampai anak keseratus. Lampu berapa yang akhirnya menyala?"* Ruangan hening sebentar. Lalu, seperti biasa, ada suara dari bangku belakang: "Pak, hitungnya kok satu per satu? Gila ya." Itulah pintu masuk yang saya tunggu.

<!--more-->

## Mulai dari Sepuluh Lampu, Bukan Seratus

Seratus lampu terdengar menakutkan — dan justru karena itu, saya tidak memulai dari seratus. Saya minta kelas mencoba versi kecilnya dulu: sepuluh lampu, sepuluh anak. Sepuluh itu angka yang bisa digarap pakai jari, jadi tidak ada anak yang menyerah sebelum mulai. Saya membagi kelas menjadi beberapa kelompok dan memberi setiap kelompok satu lembar kosong berisi sepuluh kotak kecil, ditulis mati atau nyala.

Kelompok pertama menyelesaikannya dengan cara paling jujur: menyimulasi langsung. Anak 1 menyala-kan semua; anak 2 memadamkan lampu 2, 4, 6, 8, 10; anak 3 menyentuh lampu 3 dan 9; dan seterusnya sampai anak 10. Di lembar mereka akhirnya muncul jawaban: lampu 1, 4, dan 9 yang tersisa menyala. Ada kelompok lain yang sampai di angka yang sama dengan cara berbeda — mereka menyusun daftar "siapa saja yang menyentuh lampu nomor lima" (jawabannya anak 1 dan anak 5, jadi lampu 5 mati) dan berhenti di sana karena merasa sudah cukup. Saya biarkan; cara mereka sendiri juga jalan, hanya lebih lambat.

Lalu saya menulis di papan hanya satu pertanyaan: **"Apa istimewanya 1, 4, dan 9?"** Beberapa anak menebak "kelipatan tiga?" — tidak, karena lampu 3 padam. Ada yang menyebut "bilangan yang bisa dipangkatkan" — lebih dekat, tapi masih kabur. Akhirnya seorang anak menyebut: "Yang punya banyak pembagi ganjil." Itulah momen yang saya tunggu: kelas menemukan sendiri kata kuncinya, tanpa saya turunkan dari atas papan tulis.

## Mengapa Jumlah Pembagi yang Ganjil?

Fakta menariknya begini: sebuah lampu akan menyala di akhir kalau dan hanya kalau ia ditekan **ganjil kali**. Setiap lampu nomor $n$ ditekan oleh setiap anak yang nomornya adalah pembagi dari $n$. Jadi jumlah tekanan pada lampu $n$ = jumlah pembagi positif dari $n$. Lampu 12 ditekan oleh anak 1, 2, 3, 4, 6, dan 12 — enam kali, jadi mati. Lampu 9 ditekan oleh anak 1, 3, dan 9 — tiga kali, ganjil, jadi menyala.

Untuk sebagian besar bilangan, pembagi berpasangan: $1$ berpasangan dengan $n$, $2$ berpasangan dengan $n/2$, dan seterusnya, sehingga jumlahnya selalu genap. Tetapi ada satu keistimewaan: kalau $n$ adalah **bilangan kuadrat**, sepasang pembaginya adalah bilangan yang sama. Pembagi 36, misalnya, adalah 1, 2, 3, 4, 6, 9, 12, 18, 36 — sembilan buah, ganjil, karena 6 berpasangan dengan dirinya sendiri ($6 \times 6 = 36$). Tidak ada bilangan lain yang punya pasangan di tengah seperti itu, karena dua bilangan berbeda tidak mungkin sama. Inilah alasan bilangan kuadrat punya pembagi ganjil.

Maka jawabannya: lampu 1, 4, 9, 16, 25, 36, 49, 64, 81, 100 menyala — sepuluh lampu, tepat jumlah bilangan kuadrat dari $1^2$ sampai $10^2$. Ketika sekelompok murid menyadari pola ini, suara mereka pecah: "Pak, dari $1^2$ sampai $10^2$, nggak usah dihitung satu per satu!" Saya hanya tersenyum dan menambahkan di papan: *teka-teki seratus lampu selesai dalam sepuluh detik kalau kita tahu rahasianya.* Yang tadinya tampak pekerjaan gila, berubah jadi pemahaman yang elegan. Kalimat itu sendiri — *rahasianya* — adalah momen paling jujur dalam pembelajaran hari itu.

## Kaitannya dengan Bilangan Prima

Setelah pola kuadrat ketemu, saya melangkah lebih jauh. Saya tanya: "Kalau lampu nomor prima — lampu 2, 3, 5, 7, 11, dan seterusnya — bagaimana nasibnya?" Jawabannya cepat: setiap bilangan prima hanya punya dua pembagi, yaitu 1 dan dirinya sendiri. Jadi lampu prima ditekan tepat dua kali — sekali oleh anak 1, sekali oleh dirinya sendiri — jumlahnya genap, dan lampunya mati. Mereka menganggap ini sepele sampai saya arahkan: "Coba lihat lagi lampu nomor 4, 8, 16, 32, 64 — kelipatan 2 yang kuadrat, pangkat tiga, pangkat empat. Berapa kali ditekan?" Lampu 16, misalnya, ditekan oleh anak 1, 2, 4, 8, 16 — lima kali, ganjil, jadi menyala. Lampu 64 ditekan oleh anak 1, 2, 4, 8, 16, 32, 64 — tujuh kali, juga ganjil.

Di sinilah siswa melihat sesuatu yang tidak pernah diajarkan lewat hafalan: **jumlah pembagi** sebuah bilangan bisa dihitung dari faktorisasi primanya. Kalau $n = p^{a}$, maka pembaginya ada $a+1$ buah (yaitu $p^0, p^1, \ldots, p^a$). Kalau $n = p^{a} \cdot q^{b}$ dengan $p$ dan $q$ prima berbeda, jumlah pembaginya $(a+1)(b+1)$. Lampu 36, misalnya, punya faktorisasi $36 = 2^2 \cdot 3^2$, jumlah pembaginya $(2+1)(2+1) = 9$ — ganjil, jadi menyala. Lampu 72, dengan $72 = 2^3 \cdot 3^2$, punya $(3+1)(2+1) = 12$ pembagi — genap, jadi mati. Saya tidak sempat menurunkan rumus itu di papan secara formal hari itu; yang penting adalah siswa merasakan bahwa **faktorisasi prima adalah alamat resmi** sebuah bilangan, bukan sekadar latihan pohon faktor untuk ulangan.

## Gambar: Peta Lampu dan Faktornya

Agar pola ini tidak tinggal di kepala saja, saya menggambar dua peta sederhana di papan dan meminta siswa menyalinnya. Peta pertama adalah barisan lampu 1 sampai 10, ditandai mati/nyala, sehingga siswa bisa melihat langsung pola kuadratnya. Peta kedua memetakan setiap nomor lampu dengan faktorisasi primanya dan jumlah pembaginya, sehingga terlihat mana yang ganjil dan mana yang genap. Gambar pendukung di bawah ini adalah salinan dari papan itu.

![Peta lampu 1 sampai 10: nomor yang menyala adalah bilangan kuadrat, di samping faktorisasi prima dan jumlah pembaginya](peta-lampu-prima.png)

Saya sengaja tidak membuat grafik yang terlalu rapi. Gambar di papan harus terasa seperti hasil berpikir bersama — ada panah, ada garis bawah, ada tanda tanya di nomor yang belum selesai. Kalau gambar terlalu sempurna, siswa menganggapnya sebagai jawaban, bukan sebagai jejak proses. Jejak proses itu penting: ia bilang pada anak, "kamu boleh berhenti sejenak di sini, ini pertanyaan bagus."

## Yang Saya Belajarkan dari Aktivitas Ini

Ada tiga hal yang saya tarik dari satu jam pelajaran ini. Pertama, **teka-teki yang jujur** — yaitu yang benar-benar bisa dihitung sampai tuntas dengan cara naif — jauh lebih kuat daripada soal yang sudah dipangkas agar "praktis". Sepuluh lampu bisa disimulasi; seratus lampu *memaksa* siswa mencari pola. Kombinasi keduanya (mulai kecil, selesai besar dengan pola) adalah struktur yang bisa saya pakai untuk topik lain juga.

Kedua, **jumlah pembagi ganjil** adalah jembatan alami menuju sifat bilangan kuadrat. Saya tidak pernah mengira faktorisasi prima bisa diajarkan lewat cerita lampu — saya selalu menganggapnya topik hafalan mekanis. Ternyata kalau pertanyaannya cukup dalam, anak-anak mau berjalan sampai ke sana sendiri.

Ketiga, **jawaban yang tak terduga** (lampu prima ternyata mati; lampu 64 ternyata menyala) membuat kelas lebih hidup daripada jawaban yang bisa ditebak. Ketika seorang anak berkata, "Lho, kok nomor 64 nyala, padahal 65 padam?" — itu bukan kebingungan; itu tanda dia benar-benar berpikir.

## Penutup: Misteri yang Bisa Dibawa Pulang

Sebelum bel pulang, saya sengaja meninggalkan satu pertanyaan terbuka: "Kalau di koridor itu ada seribu lampu dan seribu anak, berapa yang menyala, dan nomor berapa saja?" Saya tidak memberi jawaban. Sebagian anak langsung menyebut $31^2 = 961$ dan $32^2 = 1024$ (yang kelewatan), jadi jawabannya 31 lampu — tapi saya biarkan mereka membuktikannya sendiri di rumah. Tugas yang saya tempel di papan hanya satu kalimat: *"Tunjukkan bahwa lampu $n$ menyala kalau dan hanya kalau $n$ bilangan kuadrat, dengan berpatokan pada faktorisasi primanya."*

Teka-teki seratus lampu ini sudah ada sejak lama — saya dulu juga pernah membacanya di majalah. Tetapi baru hari itu saya benar-benar merasakan kekuatannya sebagai *pembuka jalan*: ia menyatukan bilangan kuadrat, bilangan prima, dan faktorisasi prima dalam satu cerita yang bisa disimulasi anak-anak dengan tangan kosong. Tidak perlu aplikasi, tidak perlu kalkulator, tidak perlu maket — hanya sepuluh kotak kecil di atas kertas, dan keberanian membiarkan siswa menghitung satu per satu dulu sebelum ditunjukkan jalan pintasnya. Kalau Bapak/Ibu guru mencoba di kelas, sarankan saya: jangan buru-buru menunjukkan polanya. Biarkan mereka dulu merasa kewalahan. Rasa kewalahan itu justru yang membuat momen "ternyata" terasa seperti milik mereka.
