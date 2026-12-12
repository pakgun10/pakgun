---
title: "Barisan Fibonacci dari Keping Persegi yang Menumpuk"
date: 2026-11-28T20:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Mengajarkan barisan Fibonacci lewat susunan keping persegi yang tiap sisinya jumlah dua sisi sebelumnya, digambar dengan TikZ."
featuredImage: "featured-image.webp"
tags: ["fibonacci", "barisan", "tikz", "geometri"]
categories: ["Matematika"]

math:
  enable: true
---

Ada satu momen di kelas VIII yang saya ingat sampai sekarang. Saya baru menulis barisan angka di papan: 1, 1, 2, 3, 5, 8, 13. Belum sempat saya tanya polanya, sudah ada yang berseru dari bangku tengah, "Pak, kayak jumlah penjualan gapoktan di majelis!" Saya sempat terdiam. Ternyata angka Fibonacci itu tidak asing sama sekali untuk anak-anak yang tiap Jumat melihat orang dewasa menghitung setoran gabungan hasil panen: bulan ini jumlahnya bulan kemarin ditambah bulan lusa yang lalu. Barisan itu memang cara alam dan masyarakat mencatat pertumbuhan.

Tapi tanya kebalikannya, anak-anak langsung bengong. Kalau suku ke-sepuluh, berapa? Kalau diteruskan sampai dua puluh, masihkah masuk akal dihitung pakai jari? Di titik inilah saya biasa melambatkan laju kelas dan menyuruh mereka menggambar. Karena barisan Fibonacci punya satu keistimewaan yang tidak dimiliki kebanyakan barisan lain: ia bisa *dijabarkan menjadi gambar*, bukan sekadar ditulis sebagai angka.

<!--more-->

## Keping Persegi yang Menumpuk dengan Aturan Sendiri

Cara terkenal untuk memvisualisasikan Fibonacci adalah dengan menyusun persegi-persegi yang saling menempel. Mulailah dengan dua persegi kecil bersisi 1, letakkan berdampingan. Di atas keduanya, pasang persegi bersisi 2 — pas, karena lebarnya memang 1 + 1. Di sisi kiri, pasang persegi bersisi 3, yang tingginya menempel persis pada persegi 1 dan 2 yang sudah ada. Lalu di bawah, persegi bersisi 5. Di kanan, persegi 8. Di atas lagi, persegi 13.

Pola pemasangannya berputar terus: atas, kiri, bawah, kanan, dan kembali ke atas. Yang membuat susunan ini ajaib adalah tidak ada satu pun celah. Persegi baru selalu menempel pas, karena sisi terpanjang dari susunan lama memang sama dengan jumlah dua sisi sebelumnya:

$$1,\ 1,\ 2,\ 3,\ 5,\ 8,\ 13,\ 21,\ 34,\ \ldots$$

dengan aturan $F_n = F_{n-1} + F_{n-2}$. Ketika siswa menggambar sendiri keping ketiga dan keempat, mereka tidak menghafal rumus — mereka *mengalami* kenapa 3 harus 2 ditambah 1: kalau bukan, persegi barunya tidak akan menempel pas dan susunannya bocor.

![](diagram-fibonacci.png)
*Tujuh keping persegi pertama dengan sisi 1, 1, 2, 3, 5, 8, dan 13. Tiap persegi baru menempel pada susunan lama tanpa celah, karena sisinya memang jumlah dua sisi sebelumnya.*

Saya suka membiarkan siswa mencoba versi yang "salah" dulu. Ada yang memasang persegi bersisi 4 setelah persegi 3, dan wajahnya berubah ketika susunannya menyisakan lubang. Dari lubang itu, barisan Fibonacci berhenti jadi hafalan dan menjadi konsekuensi geometri.

## Menggambar dengan TikZ di Layar Proyektor

Di kelas, setelah siswa menggambar di kertas berpetak, saya tampilkan versi TikZ-nya lewat proyektor. Tujuannya bukan mengganti gambar tangan, tapi menunjukkan bahwa gambar yang mereka buat bisa dibuat presisi — dan presisi itu berasal dari angka yang baru saja mereka hitung.

Inti dari kodenya sesederhana menggambar persegi persegi:

```latex
\begin{tikzpicture}[x=1cm,y=1cm]
  \draw[aksen, fill=bg] (0,0) rectangle (1,1);
  \node at (0.5,0.5) {1};
  \draw[aksen, fill=bg] (1,0) rectangle (2,1);
  \node at (1.5,0.5) {1};
  \draw[aksen, fill=bg] (0,1) rectangle (2,2);
  \node at (1,1.5) {2};
  \draw[aksen, fill=bg] (-1,0) rectangle (0,2);
  \node at (-0.5,1) {3};
  \draw[aksen, fill=bg] (-1,-3) rectangle (2,0);
  \node at (0.5,-1.5) {5};
  \draw[aksen, fill=bg] (2,-3) rectangle (4,2);
  \node at (3,-0.5) {8};
  \draw[aksen, fill=bg] (-1,2) rectangle (4,5);
  \node at (1.5,3.5) {13};
\end{tikzpicture}
```

Perhatikan koordinatnya: persegi 3 adalah `(-1,0) rectangle (0,2)` — dia menempel di kiri, dengan tinggi 2 karena menyambung persegi 1 dan 2. Persegi 5 turun ke bawah dari $y=0$ sampai $y=-3$, lebar dari $x=-1$ sampai $x=2$, persis menempel pada sisi bawah persegi 3 dan dua keping awal. Kalau salah satu angka salah ketik, celahnya langsung kelihatan di gambar. Ini yang saya paling suka dari TikZ untuk materi seperti ini: gambar jadi alat kontrol mutu untuk hitungan, bukan sekadar hiasan.

Saya juga biasa mengajak siswa menambahkan busur seperempat lingkaran di dalam tiap persegi — yang kalau disambung membentuk spiral. Busur di persegi bersisi $s$ punya jari-jari $s$, dan di TikZ cukup memakai arc. Spiral Fibonacci yang terkenal itu ternyata tinggal "menyambung lengkungan dari keping yang sudah benar".

## Dari Gambar ke Pertanyaan yang Lebih Dalam

Dengan gambar yang sudah rapi, pertanyaan kelas berubah kualitas. Dulu pertanyaannya "berapa suku berikutnya?", sekarang muncul hal yang lebih menarik:

- "Pak, kalau persegi kepingnya diterus sampai 21, kertasnya cukup tidak?" — pintu masuk bicara pertumbuhan eksponensial.
- "Perbandingan sisi keping besar sama keping kecil itu berapa?" — siswa kelas VIII menghitung $13/8 = 1{,}625$, $21/13 \approx 1{,}615$, dan mulai curiga angkanya "mantap di satu bilangan". Perkenalan rasio emas datang sendiri, tanpa saya paksa.
- "Kenapa susunannya berputar?" — dan diskusi arah putar menjadi diskusi tentang konsistensi konstruksi, hal yang nanti mereka butuhkan saat menggambar transformasi.

Pertanyaan terakhir itu favorit saya. Seorang siswa berkata susunan boleh berputar ke mana saja asal urutannya benar, siswa lain menolak dan mencoba membalik arah putaran di kertasnya — dan berhasil juga. Keduanya benar, dan dari situ kelas paham bahwa Fibonacci spiral punya dua kembar: searah jarum jam dan berlawanan.

## Penutup: Barisan yang Bisa Diraba

Ada barisan yang hanya hidup di angka, dan ada yang bisa diraba. Fibonacci termasuk yang kedua: ia muncul di jumlah kelopak bunga, di pola spiral bunga matahari, di keping nanas yang dijual di pasar dekat sekolah. Ketika barisan itu diterjemahkan menjadi keping persegi yang menumpuk — di kertas berpetak, lalu di TikZ yang presisi — siswa tidak lagi melihat $F_n = F_{n-1} + F_{n-2}$ sebagai rumus yang dihafal untuk ulangan. Mereka melihatnya sebagai satu perjanjian geometri: persegi baru berjanji menempel tanpa celah, dan barisan angka hanyalah catatan dari janji itu.

Kalau Bapak/Ibu ingin mencoba di kelas, berkas LaTeX lengkapnya sudah saya siapkan di bawah. Tidak perlu menghafal koordinatnya — cukup ubah satu sisi, dan biarkan siswa yang menemukan kenapa gambar jadi bocor.

> 📎 **Berkas TikZ lengkap:** [fibonacci.tex](tex/fibonacci.tex) — siap kompilasi (butuh paket `tikz`).
