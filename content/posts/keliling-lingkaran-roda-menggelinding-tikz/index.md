---
weight: 1
title: "Roda yang Menggelinding Satu Putaran Penuh: Keliling Lingkaran yang Tidak Dihafal"
date: 2026-11-30T21:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Kalau roda berputar satu putaran penuh, jarak yang dilaluinya sama dengan keliling lingkaran. Dari satu pengamatan sederhana itu, saya mengajak siswa menemukan sendiri hubungan keliling dan diameter — dan menggambarnya dengan TikZ supaya kebenarannya bisa dipertanggungjawabkan."
featuredImage: "featured-image.webp"

tags: ["Lingkaran", "Keliling", "Ide Mengajar", "TikZ"]
categories: ["Matematika"]

math:
  enable: true
---

Bab lingkaran di kelas VIII biasanya saya mulai dengan menulis dua rumus di papan: $K = \pi d$ dan $L = \pi r^2$. Siswa menyalin. Lalu latihan: hitung keliling lingkaran berdiameter 14 cm. Jawaban seragam, $\frac{22}{7} \times 14 = 44$ cm. Rapi. Tapi tahun lalu ada satu momen yang mengganggu saya: seorang siswa bertanya, "Pak, dari mana asalnya $\pi$ itu? Kenapa kok selalu dikali?" Saya jawab, "Itu perbandingan keliling dan diameter, angkanya memang selalu sama." Dia mengangguk sopan, tapi wajahnya bilang lain: kok bisa sebuah angka selalu sama untuk lingkaran ukuran apa saja?

<!--more-->

Pertanyaan itu menggantung di kepala saya berhari-hari. Akhirnya semester ini saya putuskan mengubah urutannya: rumus tidak diberikan di awal, tapi ditemukan dulu. Alatnya sederhana sekali — roda, atau apa pun yang bentuknya silinder dan bisa digelindingkan.

## Roda di Lantai Kelas

Saya bawa ke kelas satu gulung lakban bekas berdiameter kira-kira 21 cm. Cara pengukurannya sengaja saya bikin sederhana: saya tempel sepotong lakban kecil di sisi roda sebagai penanda, taruh roda di lantai dengan penanda menyentuh lantai, lalu gelindingkan tepat satu putaran penuh sampai penandanya kembali menyentuh lantai. Jarak antara dua bekas kontak itulah keliling roda. Dua siswa saya minta mengukurnya dengan meteran jahit: hasilnya sekitar 66 cm.

Lalu pertanyaan kunci: "Keliling 66, diameter tadi 21. Coba bagi, berapa?" Anak-anak berhitung di kalkulator, dan muncul 3,1428... Saya gelindingkan juga tutup botol yang lebih kecil, diameter 7 cm. Kelilingnya terukur sekitar 22 cm. Dibagi: 22 dibagi 7, hasilnya 3,1428... lagi. Kelas jadi hening sebentar — hening yang bagus, hening orang yang sedang melihat sesuatu.

![Roda digelindingkan satu putaran penuh: jarak yang dilalui sama dengan keliling lingkaran.](roda-menggelinding.png)

Satu putaran roda, satu keliling. Berapa pun ukuran lingkarnya, hasil pembagian keliling dengan diameter selalu jatuh di angka yang sama. Itulah $\pi$ — bukan konstanta ajaib yang diturunkan dari langit, tapi sebuah perjanjian yang bisa mereka buktikan sendiri di lantai kelas dengan lakban bekas dan meteran jahit.

## Dari Pengukuran Kasar ke Ketelitian

Tentu saja pengukuran kami tidak presisi. Keliling tutup botol 22 cm itu ada selisih beberapa milimeter, karena roda tidak pernah benar-benar menggelinding di garis lurus sempurna, dan penanda lakban punya tebal. Justru di situ pelajaran berikutnya: seberapa jauh hasil kasar bisa membawa kita pada kebenaran? Saya tunjukkan bahwa matematikawan tidak berhenti di roda — mereka membuktikan bahwa perbandingan itu persis sama untuk semua lingkaran, dan angkanya tidak pernah habis ditulis: 3,14159...

Di papan, kami rangkum:

$$\frac{K}{d} = \pi \quad\Longrightarrow\quad K = \pi d = 2\pi r$$

Dari sini siswa bisa menghitung keliling lingkaran mana pun tanpa menggelindingkan apa-apa lagi. Yang menarik, saat ulangan, siswa yang ikut kegiatan roda ini hampir tidak ada yang tertukar antara diameter dan jari-jari. Mungkin karena mereka pernah *melihat* diameter sebagai jarak lurus roda yang menentukan satu langkah gelindingan, bukan sekadar huruf $d$ di rumus.

## Menggambar Roda yang Jujur dengan TikZ

Karena blog ini sudah lama jadi tempat saya menyimpan gambar-gambar soal, saya tidak mau cukup dengan foto kelas. Saya buat versi TikZ-nya: sebuah lingkaran dengan penanda di titik sentuh, garis horizontal sebagai lintasan, dan jarak yang ditempuh ditandai dengan panah dua arah. Bagian yang paling saya perhatikan adalah *saat* roda menggelinding: kalau roda berputar sebesar sudut $\theta$, titik pusatnya bergeser ke kanan sejauh $r\theta$. Untuk satu putaran penuh, $\theta = 2\pi$, dan pergeserannya jadi $2\pi r$ — persis keliling. Angka $\pi$ muncul bukan karena rumus, tapi karena geometri putaran itu sendiri.

Kode intinya seperti ini:

```latex
\begin{tikzpicture}[scale=1]
  % lintasan
  \draw[thick, gray] (-1,0) -- (9,0);
  % roda di posisi awal, penanda di titik sentuh
  \draw[thick, F7B538] (0,1.2) circle (1.2);
  \fill[F7B538] (0,0) circle (2.5pt);
  % roda di posisi akhir setelah satu putaran
  \draw[thick, F7B538] (7.54,1.2) circle (1.2);
  \fill[F7B538] (7.54,0) circle (2.5pt);
  % jarak yang ditempuh = keliling
  \draw[<->, white] (0,-0.45) -- node[below]{$K = 2\pi r$} (7.54,-0.45);
  \draw[<->, white] (0,2.75) -- node[above]{$r$} (0,1.2);
\end{tikzpicture}
```

Perhatikan angka 7,54 di sana: itu $2\pi \times 1,2$ yang saya potong jadi dua desimal. Kalau saya asal menulis 7,5, gambar berbohong — jarak antar pusat roda tidak lagi sama dengan kelilingnya. Untuk gambar soal matematika, kejujuran angka semacam ini penting; siswa yang mengukur gambar dengan penggaris tidak boleh menemukan bukti bahwa gambar itu mengarang.

Ada satu hal lagi yang saya latih dengan gambar ini: menggambar *busur* penanda. Saat roda setengah berputar, titik penanda berpindah ke atas. Saya minta siswa menebak posisi penanda setelah roda menggelinding sejauh setengah keliling. Banyak yang menjawab "di sebelah kanan roda" — padahal jawaban yang benar justru di atas. Menebak posisi titik pada roda yang berputar ternyata latihan intuisi rotasi yang murah dan efektif, sekaligus jembatan alami menuju materi transformasi rotasi di kelas IX.

## Apa yang Saya Catat dari Kegiatan Ini

Tiga hal. Pertama, konstanta yang ditemukan sendiri tidak mudah dilupakan; keliling lingkaran kini punya "cerita" di kelas, bukan sekadar rumus di bab 5. Kedua, kesalahan pengukuran justru bahan ajar: siswa belajar bahwa kasar tidak berarti salah arah, dan ketelitian itu ada gunanya. Ketiga, TikZ memaksa saya jujur. Ketika saya menggambar roda di komputer, saya tidak bisa sembunyi di balik "ya sudahlah, kira-kira begitulah" — angka $2\pi r$ harus dihitung sungguhan, dan kalau gambarnya tidak konsisten, saya sendiri yang pertama melihatnya.

Musim depan, kalau lagi bersih-bersih gudang dan menemukan roda gerobak tua, saya ingin coba membalik kegiatannya: memberi siswa roda dan meteran, lalu meminta mereka memperkirakan diameter tanpa mengukurnya langsung — cukup dari jarak gelindingan satu putaran. Soal kebalikan biasanya lebih membuat berpikir. Dan seperti biasa, begitu soalnya sudah jalan di kelas, gambar TikZ-nya akan ikut saya simpan di sini, supaya tahun depan tidak perlu mengarangnya dua kali.

> 📎 **Berkas TikZ lengkap:** [keliling-roda-menggelinding.tex](tex/keliling-roda-menggelinding.tex) — siap kompilasi (butuh paket `tikz`).