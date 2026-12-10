---
title: "Bar Model: Menggambar Perbandingan Soal Cerita dengan TikZ"
date: 2026-12-10T02:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Cerita kelas tentang memperkenalkan bar model untuk soal cerita perbandingan, dan bagaimana TikZ membantu saya menggambar model balok yang jujur pada proporsinya."
featuredImage: "featured-image.png"
tags: ["bar model", "soal cerita", "perbandingan", "tikz"]
categories: ["Matematika"]
math:
  enable: true
---

Soal cerita perbandingan selalu jadi momok di kelas saya. Bukan soalnya yang sulit, tapi kebiasaan siswa yang melompat langsung ke angka. Baru saja saya selesai membacakan soal, tangan-tangan sudah sibuk mencoret: 96 dibagi tiga, hasilnya dikali empat. Kadang benar. Kadang juga mereka membagi dengan angka yang salah, lalu kebingungan sendiri kenapa jawabannya tidak masuk akal. Yang tidak pernah mereka lakukan adalah berhenti sebentar untuk *melihat* soalnya dulu.

Tahun ini saya mencoba jalan yang berbeda: sebelum menghitung apa pun, siswa harus menggambar dulu. Alatnya sederhana — bar model, atau yang sering disebut model balok.

<!--more-->

## Dari Soal yang Sama, Dua Kelas yang Berbeda

Soalnya saya ambil dari buku paket, hampir tanpa saya ubah: Nur mempunyai Rp96.000. Uangnya tiga kali uang Dita. Berapa jumlah uang mereka berdua?

Di kelas VII A, saya ajarkan seperti biasa dulu. Saya tulis di papan: uang Nur = 3 × uang Dita, misalkan uang Dita = $x$, maka $3x + x = 96.000$, sehingga $4x = 96.000$. Persamaan linear satu variabel, materi yang memang sedang kita pegang. Sebagian besar siswa bisa mengikuti. Tapi ketika saya tanya, "Kenapa harus ditambah $x$-nya sekali?" jawaban yang datang adalah "soalnya begitu, Pak" — bukan karena mereka melihat bahwa total uang itu memang terdiri dari empat bagian yang sama besar.

Di kelas VII B, saya mencoba lewat gambar. Saya gambar satu balok panjang di papan, bagi menjadi tiga bagian sama panjang, dan tulis angka 96.000 di tengahnya. "Ini uang Nur," kata saya. Lalu di bawahnya saya gambar satu bagian saja. "Ini Dita." Tanpa saya jelaskan lebih jauh, sudah ada yang berseru: "Berarti satu kotaknya juga 96.000, Pak!"

Bar model memang demikian cara kerjanya. Satu balok panjang mewakili besaran yang besar, lalu dibagi menjadi beberapa bagian *sama panjang* sesuai perbandingan yang disebut soal. Balok yang pendek mewakili besaran pembandingnya. Begitu kedua balok berdampingan, hubungan "tiga kali" berubah dari kalimat verbal menjadi sesuatu yang bisa ditunjuk dengan jari: tiga kotak Nur itu, kalau disusun, sama panjang dengan... ya, tiga kotak Dita.

![Bar model soal Nur dan Dita: tiga unit kuning untuk Nur, satu unit biru untuk Dita, dan kurung total yang menunjukkan empat unit](diagram-bar-model.png)

## Mengapa Panjang Balok Tidak Boleh Diabaikan

Ada satu hal yang membuat saya keras kepala soal bar model: panjang setiap bagian harus digambar *sama*, dan panjang balok pembanding harus *proporsional*. Kalau saya menggambar balok Nur tiga kotak tetapi kotaknya asal-asalan — satu panjang, dua pendek — model itu malah menipu. Siswa yang jeli akan bingung, dan siswa yang tidak jeli akan menyerap kesan bahwa gambar soal hanyalah hiasan, bukan alat berpikir.

Ini alasan saya akhirnya menyerahkan tugas menggambar ke TikZ. Untuk lembar kerja, saya tulis kodenya sekali dan hasilnya selalu konsisten: tiga bagian persis sama panjang, balok Dita tepat sepertiga balok Nur. Kode yang saya pakai untuk gambar di artikel ini sederhana saja:

```latex
% bar Nur: 3 unit (tiap unit 3 cm)
\draw[aksen,fill=aksen!25] (0,3.4) rectangle (9,4.0);
\draw[aksen] (3,3.4) -- (3,4.0);
\draw[aksen] (6,3.4) -- (6,4.0);
\node at (4.5,3.7) {96.000};

% bar Dita: 1 unit
\draw[aksen2,fill=aksen2!25] (0,1.6) rectangle (3,2.2);
\node at (1.5,1.9) {96.000};
```

Perhatikan bahwa koordinatnya memang menghitung: balok Nur dari $x=0$ sampai $x=9$ (tiga unit, tiap unit 3 cm), balok Dita dari $x=0$ sampai $x=3$ (satu unit). Tidak ada kesan proporsi yang saya karang dengan mata — angkanya yang jaga. Di kelas, konsistensi semacam ini penting, karena siswa sering mengukur gambar di lembar soal dengan penggaris. Kalau gambarnya jujur, pengukuran mereka justru memperkuat pemahaman; kalau tidak, pengukuran itu menjadi sumber kebingungan baru.

Kurung di bawah kedua balok menandai pertanyaan soal: jumlah uang mereka berdua. Dengan model ini, pertanyaan "berapa jumlah uang mereka berdua?" berubah menjadi pertanyaan yang jauh lebih konkret: "berapa panjang semua kotak ini?" Dan siswa bisa menghitung sendiri: tiga kotak Nur ditambah satu kotak Dita sama dengan empat kotak, tiap kotak Rp96.000, jadi totalnya $4 \times 96.000 = 384.000$.

> 📎 **Berkas TikZ lengkap:** [bar-model-nur-dita.tex](tex/bar-model-nur-dita.tex) — siap kompilasi (butuh paket `tikz`).

## Ketika Siswa Mulai Menggambar Sendiri

Yang saya tidak duga justru terjadi setelahnya. Di ulangan berikutnya, saya memberi soal cerita perbandingan yang agak berbeda: umur ayah enam kali umur anaknya, selisih umur mereka 35 tahun. Soal ini biasanya membuat siswa tersesat, karena soal tidak menanyakan jumlah, melainkan selisih.

Tapi beberapa siswa VII B, tanpa saya suruh, menggambar dulu di bagian kertas yang kosong. Dua balok: yang panjang enam kotak, yang pendek satu kotak. Lalu mereka menandai bagian yang "menyisakan lima kotak" — dan dari situ langsung terlihat bahwa lima kotak itu nilai 35.000, sehingga satu kotak 7.000. Empat siswa bahkan menuliskan di bawah gambar mereka, "1 kotak = 7". Saya yang membaca lembar itu malam itu, dan merasa seperti menemukan sesuatu yang jarang saya temukan di lembar ulangan: jejak berpikir yang bisa saya ikuti dari awal sampai akhir.

Justru di sinilah nilai bar model yang paling saya hargai. Model itu memaksa siswa membuat *keputusan interpretasi* sebelum menghitung: besaran mana yang dibagi berapa bagian, mana yang lebih panjang, mana yang ditandai. Kesalahan membaca soal terlihat di gambar — balok yang terbalik, jumlah kotak yang tidak sesuai kalimat soal — sebelum sempat merusak perhitungan. Kesalahan yang tadinya tersembunyi di balik satu angka jawaban yang salah kini tampak di permukaan.

Tentu tidak semua langsung lancar. Ada siswa yang menggambar balok Nur lebih pendek dari Dita karena terkecoh kata "Nur disebut duluan". Ada juga yang membagi balok menjadi empat bagian karena angka empat muncul di langkah perhitungan yang mereka ingat dari temannya. Justru kesalahan-kesalahan kecil ini menjadi bahan diskusi kelas yang berharga: kita bandingkan gambar yang salah dengan kalimat soal, dan siswa sendiri yang menemukan letak kelirunya. Mengoreksi gambar ternyata jauh lebih tidak memalukan daripada dikoreksi jawabannya.

## TikZ Sebagai Penjaga Konsistensi, Bukan Pengganti Papan

Perlu saya tegaskan: bar model di kelas tetap saya gambar tangan di papan, sering kali agak miring, dan itu tidak masalah. Kode TikZ bekerja di tempat lain — lembar kerja yang saya cetak, soal latihan di aplikasi kuis buatan saya, dan gambar-gambar di blog ini. Di situ konsistensi bukan pilihan, tapi kebutuhan: lembar kerja yang sama dibaca tiga puluh dua pasang mata, dan semua mata itu berhak melihat proporsi yang sama.

Kalau Bapak/Ibu ingin mencoba, saya sarankan mulai dari soal perbandingan sederhana dengan dua besaran saja, seperti soal Nur dan Dita di atas. Dua balok cukup untuk mengubah kebiasaan siswa dari "langsung hitung" menjadi "gambar dulu, baru hitung". Setelah kebiasaan itu tumbuh, soal dengan tiga besaran atau soal selisih akan terasa jauh lebih ramah — karena siswa sudah punya tempat menaruh soalnya sebelum menghitungnya.

Soal cerita tidak akan pernah selesai menjadi sumber takutan bagi sebagian siswa. Tapi saya melihat bahwa sebagian ketakutan itu sebenarnya bukan takut pada matematikanya, melainkan takut pada soalnya — pada kalimat panjang yang tidak punya wajah. Bar model memberi soal itu wajah. Dan begitu soal punya wajah, siswa berani menatapnya lebih lama sebelum mulai mencoret angka.
