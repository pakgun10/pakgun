---
title: "Deret Harmonik yang Tidak Ingin Berhenti: Bukti Oresme dengan TikZ"
date: 2026-11-28T20:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Mengapa penjumlahan pecahan paling sederhana — 1 + 1/2 + 1/3 + 1/4 + ... — bisa melampaui semua batas, dan bagaimana bukti Nicolas Oresme dari abad ke-14 saya gambar ulang dengan TikZ supaya siswa melihatnya sendiri."
featuredImage: "featured-image.webp"
tags: ["tikz", "deret harmonik", "sejarah matematika", "barisan dan deret"]
categories: ["Matematika", "TikZ"]
math:
  enable: true
---

Ada satu soal yang setiap saya ajukan di kelas selalu berhasil membuat ruangan hening bukan karena siswa tidak tahu, tapi karena mereka terlalu yakin dengan jawaban pertamanya. Soalnya sederhana sekali: kalau kita terus menambahkan setengah, lalu sepertiga, lalu seperempat, lalu seperlima, dan seterusnya tanpa henti, apakah jumlahnya berhenti di suatu angka, atau justru terus membesar sampai kapan pun kita mau menambahkan?

Hampir seluruh kelas yakin jumlahnya pasti berhenti. Alasan mereka terdengar masuk akal: setiap suku baru makin kecil, bahkan kecilnya makin lama makin drastis. Kalau kita terus menambahkan hal-hal yang makin lama makin kecil, wajar rasanya jumlahnya "kasiu" di suatu nilai. Berapa kira-kira? Ada yang menjawab sepuluh, ada yang menjawab lima, ada yang berhati-hati menjawab dua. Tidak ada yang menyangka bahwa jawaban yang benar justru: tidak ada batasnya.

<!--more-->

## Deret yang menyembunyikan kebiasaannya

Penjumlahan yang saya maksud adalah yang sekarang kita sebut deret harmonik:

$$1 + \frac{1}{2} + \frac{1}{3} + \frac{1}{4} + \frac{1}{5} + \cdots$$

Suku-sukunya adalah kebalikan dari bilangan asli. Suku pertama $1$, suku kedua $\tfrac{1}{2}$, suku ketiga $\tfrac{1}{3}$, dan seterusnya. Angka-angka ini tidak asing bagi siswa; mereka mengenalnya sebagai pecahan biasa yang muncul setiap hari di pelajaran, di resep masakan, di skala peta. Justru karena begitu akrab, siswa merasa sudah cukup mengenal perilakunya. Padahal deret harmonik punya sifat yang bisa dibilang Nakal: tiap sukunya menuju nol, tetapi jumlahnya tidak pernah mau berhenti tumbuh. Para matematikawan butuh waktu lama untuk benar-benar yakin soal ini. Bukti bahwa deretnya melebihi bilangan mana pun diberikan Nicolas Oresme, uskup dari Normandia, sekitar tahun 1350-an — ratusan tahun sebelum kalkulus muncul.

Dan inilah bagian yang saya suka: bukti Oresme sama sekali tidak butuh kalkulus, tidak butuh limit dalam bentuk formal, tidak butuh apa pun di luar penjumlahan pecahan yang bisa dikerjakan siswa SMP. Bukti itu hanya butuh gambar.

## Ide Oresme: mengelompokkan yang makin kecil

Trik Oresme sederhana tetapi cerdik. Karena sukunya makin kecil, dia tidak menjumlahkan satu per satu dari depan. Dia mengelompokkan: satu suku pertama saja, lalu dua suku berikutnya, lalu empat suku setelahnya, lalu delapan, dan terus menggandakan.

$$\left(1\right) + \left(\frac{1}{2} + \frac{1}{3}\right) + \left(\frac{1}{4} + \frac{1}{5} + \frac{1}{6} + \frac{1}{7}\right) + \left(\frac{1}{8} + \cdots + \frac{1}{15}\right) + \cdots$$

Sekarang kita mainkan trik perbandingan yang biasa kita pakai di kelas. Pada kelompok kedua, $\tfrac{1}{3}$ lebih besar daripada $\tfrac{1}{4}$, jadi:

$$\frac{1}{2} + \frac{1}{3} > \frac{1}{2} + \frac{1}{4} = \frac{1}{2}$$

Pada kelompok ketiga, keempat sukunya masing-masing lebih besar daripada $\tfrac{1}{8}$, jadi kelompok itu bernilai lebih dari empat kali $\tfrac{1}{8}$, yaitu $\tfrac{1}{2}$. Kelompok keempat berisi delapan suku, masing-masing lebih besar daripada $\tfrac{1}{16}$, jadi juga lebih dari $\tfrac{1}{2}$. Dan seterusnya selamanya: setiap kelompok berikutnya, betapapun kecil sukunya, berisi cukup banyak suku sehingga totalnya selalu melebihi setengah.

Kalau begitu jumlah seluruhnya lebih besar daripada

$$\frac{1}{2} + \frac{1}{2} + \frac{1}{2} + \frac{1}{2} + \cdots$$

Yang tidak pernah berhenti. Berapa pun batas yang kita pilih — seratus, seribu, sejuta — kita cukup menyusun cukup banyak kelompok, dan jumlahnya sudah melampauinya. Deret harmonik tidak berhenti. Bukan karena sukunya besar, tapi karena ia berkelit: ia berjalan sangat pelan, tetapi tidak pernah kehabisan langkah.

## Menggambar bukti itu dengan TikZ

Ketika saya menjelaskan ini secara lisan di papan tulis, siswa biasanya ikut sampai di sini lalu mulai gelisah. Kata "lebih dari setengah, terus setengah lagi, terus setengah lagi" terdengar seperti sulap verbal. Mereka percaya saya, tapi belum melihatnya. Jadi saya buat gambar TikZ yang mengubah bukti Oresme jadi sesuatu yang bisa ditatap.

Gambarnya seperti berikut. Sumbu mendatar saya pakai untuk lebar kumulatif — berapa banyak suku yang sudah masuk. Setiap kelompok Oresme saya gambar sebagai satu baris persegi panjang: baris pertama satu blok lebar 1 dan tinggi 1, baris kedua dua blok masing-masing setinggi $\tfrac{1}{2}$, baris ketiga empat blok setinggi $\tfrac{1}{4}$, dan baris keempat delapan blok setinggi $\tfrac{1}{8}$.

![Bukti Oresme sebagai barisan persegi panjang: setiap baris berluas setengah](diagram-oresme.png)

Hal yang langsung terlihat dari gambar: luas setiap baris selalu sama, yaitu setengah. Baris kedua lebih rendah dari baris pertama, tetapi lebih panjang. Baris ketiga makin rendah lagi, tetapi makin panjang lagi. Rendahnya suku "dibayar" oleh banyaknya suku. Dan karena barisnya bisa dibuat tanpa batas, luas totalnya — yang berarti jumlah deretnya — juga tanpa batas.

Kode inti gambar itu tidak sulit. Untuk satu baris berisi $m$ blok setinggi $\tfrac{1}{m}$, tinggal diulang:

```latex
% Baris 3: empat persegi panjang lebar 1 tinggi 1/4
\foreach \k in {0,...,3} {
  \fill[akses!80!white] (3+\k,1.5) rectangle (4+\k,1.75);
  \draw[bg,thick] (3+\k,1.5) rectangle (4+\k,1.75);
}
```

Bagian yang menurut saya paling berkesan justru kesan visualnya: barisan blok itu terlihat seperti tangga yang makin landai tapi tidak pernah selesai naik. Ketika siswa melihat gambar ini, biasanya ada jeda hening sebentar, lalu pertanyaan yang saya tunggu-tunggu: "Berhentinya di mana, Pak?"

Tidak ada. Justru itu intinya.

## Di kelas: percaya setelah menghitung sendiri

Kemarin saya coba di kelas VIII dengan cara lain. Sebelum menunjukkan bukti, saya minta mereka menghitung jumlah parsial dengan kalkulator: jumlah 10 suku pertama, lalu 20, lalu 50. Hasilnya: sekitar 2,93; 3,60; dan 4,50. Tumbuhnya lambat sekali — dari 10 ke 50 suku, tambahannya cuma sekitar 0,9. Anak-anak makin yakin jumlahnya pasti berhenti, mungkin di angka 5.

Lalu saya tanyakan: kalau begitu, di angka berapa berhentinya? Tidak ada yang bisa menjawab, karena tidak ada jawabannya. Pertumbuhannya lambat, tetapi tidak pernah berhenti; untuk melewati 10, deret ini butuh lebih dari 12.000 suku. Untuk melewati 20, butuh ratusan juta suku. Lambat memang — tapi bandel.

Saya pikir kejutan terbesar bukan di angkanya, melainkan di fakta bahwa buktinya datang dari tahun 1350-an. Ketika saya sebut bahwa Oresme mengerjakan ini tanpa kalkulator, tanpa notasi aljabar modern, hanya dengan penjumlahan pecahan dan akal sehat, ada yang berkomentar, "Berarti anak zaman dulu juga bisa mikir kayak gini, Pak?" Iya. Dan itu justru pesan yang ingin saya tinggalkan: matematika bukan soal alat yang canggih, tapi soal ide yang berani menguji kebiasaan berpikir.

## Kenapa topik ini layak masuk kelas SMP

Saya tahu deret harmonik bukan materi kurikulum SMP. Tapi justru karena itu, dia cocok jadi materi pengayaan: topik yang tidak akan keluar di ulangan, sehingga kita bisa memperlakukannya sebagai makanan enak, bukan kewajiban. Tiga hal yang menurut saya berharga darinya:

Pertama, dia melatih kejujuran pada intuisi. Intuisi siswa di sini salah, dan buktinya bisa mereka pahami sendiri tanpa alat canggih. Pengalaman "intuisiku ternyata keliru, tapi saya bisa mengikuti alasan kenapa ia keliru" itu pendidikan numerasi yang sesungguhnya.

Kedua, dia perbandingan pecahan dalam bentuk paling bermakna. Langkah kunci bukti — $\tfrac{1}{3} > \tfrac{1}{4}$, $\tfrac{1}{5} > \tfrac{1}{8}$, dan seterusnya — adalah kompetensi pecahan murni yang justru sering lemah. Di sini pecahan bukan latihan rutin, tapi senjata.

Ketiga, dia gerbang menuju sejarah matematika. Dari Oresme kita bisa bercerita panjang: Jacob Bernoulli yang membuktikan ulang dengan cara lain, murid-murid Euler yang menyelidiki jumlah parsialnya, sampai fakta bahwa deret ini masih dipakai untuk menganalisis algoritma sampai hari ini.

## File lengkap dan penutup

Kalau Bapak/Ibu ingin mencoba gambar ini di kelas, berkas TikZ lengkapnya siap kompilasi di bawah. Cukup ganti warna aksen kalau mau menyesuaikan selera, dan atur skala `x` di awal kalau baris keempat kepanjangan untuk proyektor Bapak/Ibu.

Menggambar bukti matematika memang tidak menggantikan bukti itu sendiri. Tapi untuk bukti yang berjalan pelan seperti ini — bukti yang sifatnya "tidak pernah berhenti", sesuatu yang tidak bisa ditunjukkan dengan menunjuk satu angka — gambar melakukan pekerjaan yang tidak bisa dilakukan kalimat. Siswa tidak sekadar percaya pada saya; mereka melihat tangga yang tidak punya puncak.

> 📎 **Berkas TikZ lengkap:** [tikz-deret-harmonik-bukti-oresme.tex](tex/tikz-deret-harmonik-bukti-oresme.tex) — siap kompilasi (butuh paket `tikz` dan `amsmath`).
