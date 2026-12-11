---
title: "Menggambar Hiperbola dengan TikZ: Dua Cabang yang Tak Pernah Bertemu"
date: 2026-12-11T10:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Membandingkan hiperbola dengan elips lewat gambar TikZ: dua cabang, asimtot, fokus, dan pertanyaan siswa yang membuat saya berhenti sejenak di kelas."
featuredImage: "featured-image.png"
tags: ["TikZ", "LaTeX", "Hiperbola", "Konik"]
categories: ["Matematika"]
math:
  enable: true
---

Kemarin saya mengajar irisan dua bangun datar di kelas IX, dan di jurnal mengajar saya di teach.gezytech.web.id saya hanya menulis satu kalimat refleksi: "hiperbola berhasil membuat kelas ribut." Ribut dalam arti yang baik, tentu saja. Semula saya hanya berniat menunjukkan gambar hiperbola sebagai perbandingan dengan elips yang sudah kita bahas seminggu sebelumnya. Tapi ternyata gambar itu memicu pertanyaan-pertanyaan yang tidak saya duga.

Bapak/Ibu mungkin pernah mengalami hal serupa. Kita menggambar satu kurva di papan tulis, lalu tanpa sadar menggambar kurva keduanya di sisi lain, dan siswa-siswa menganggap itu dua hal yang berbeda. Padahal satu persamaan, satu grafik. Kebingungan semacam ini justru menjadi pintu masuk yang bagus untuk bicara tentang apa sebenarnya hiperbola itu.

<!--more-->

## Dari Selisih yang Tetap

Saat membahas elips, kunci ceritanya adalah *jumlah* jarak yang tetap. Titik bergerak, tapi jarak ke fokus pertama ditambah jarak ke fokus kedua selalu sama. Wajar kalau hasilnya satu kurva yang memeluk kedua fokus itu, bentuknya seperti lintasan planet.

Hiperbola mengganti penjumlahan dengan pengurangan. Titik $P$ disebut terletak pada hiperbola jika *selisih* jaraknya ke dua fokus selalu tetap:

$$|PF_1 - PF_2| = 2a$$

Dan di sinilah kejutan pertama muncul. Kalau selisihnya tetap, titik $P$ punya dua pilihan hidup: bisa jadi jaraknya ke $F_1$ lebih besar, bisa juga ke $F_2$ yang lebih besar. Kedua pilihan itu sama-sama sah, dan masing-masing melahirkan satu cabang kurva. Itulah sebabnya hiperbola selalu beranggota dua. Bukan dua grafik berbeda, tapi satu kurva yang terbelah oleh garis tengah di antara kedua fokusnya.

Dalam bentuk persamaan, hiperbola yang berpusat di titik asal dengan sumbu transversal di sumbu-$x$ ditulis:

$$\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1, \qquad c^2 = a^2 + b^2$$

Perhatikan tanda minus di tengah. Itu satu-satunya perbedaan penulisan dengan elips, tapi akibatnya sangat besar: nilai $y$ tidak lagi dibatasi, dan $x$ tidak boleh bernilai di antara $-a$ dan $a$. Persamaan dengan $x = 0$ langsung menghasilkan $-y^2/b^2 = 1$, yang tidak mungkin dipenuhi bilangan real mana pun. Dari sinilah muncul celah kosong di tengah gambar, dan dari celah itulah kedua cabang tumbuh ke arah yang berlawanan.

## Saat Siswa Bertanya: Kenapa Kurvanya "Membusuk" ke Garis Lurus?

Pertanyaan yang paling saya ingat kemarin datang dari Rani (bukan nama sebenarnya, tapi kejadian ini benar-benar terjadi). Ketika saya selesai menggambar, dia menunjuk bagian ujung kurva dan bertanya, "Pak, kenapa kurvanya jadi membusuk? Kayak mau jadi garis lurus tapi nggak pernah jadi."

Saya berhenti sejenak. Pertanyaan itu tepat sekali, dan tepatnya menyentuh konsep asimtot yang sering saya lewatkan karena kejar materi.

Kebiasaan buruk saya di papan tulis: menggambar hiperbola dengan dua goresan lengkung yang asal-asalan, seperti dua kurva puing-puing parabola yang terlepas. Hasilnya mirip, tapi tidak jujur. Ujung-ujungnya tidak mendekati garis lurus manapun, dan pertanyaan seperti Rani tidak bisa dijawab karena gambar saya sendiri yang salah. Kurva yang benar punya "pagar" — dua garis lurus yang dilampauinya kurva itu mendekati semakin jauh kita berjalan, tapi tidak pernah disentuh:

$$y = \frac{b}{a}x \qquad \text{dan} \qquad y = -\frac{b}{a}x$$

Asimtot inilah alasan saya akhirnya beralih dari tangan ke TikZ. Menggambar hiperbola dengan tangan sambil menjaga agar ujungnya mendekati asimtot itu pekerjaan yang melelahkan, dan hasilnya hampir selalu bohong. TikZ menghitung kurvanya sungguhan, sehingga yang tercetak di lembar soal benar-benar mendekati garis putus-putusnya, bukan sekadar mengagumkan dari jauh.

## Menggambar Hiperbola dengan TikZ

Kode intinya ternyata pendek. Berikut potongan yang saya pakai untuk menggambar hiperbola $\frac{x^2}{9} - \frac{y^2}{4} = 1$, jadi $a = 3$, $b = 2$, dan $c = \sqrt{13} \approx 3{,}61$:

```latex
% dua cabang hiperbola a=3, b=2
\draw[aksen,very thick,domain=3:5.6,samples=60,smooth]
  plot ({\x},{2*sqrt((\x*\x)/9-1)});
\draw[aksen,very thick,domain=3:5.6,samples=60,smooth]
  plot ({\x},{-2*sqrt((\x*\x)/9-1)});
\draw[aksen,very thick,domain=3:5.6,samples=60,smooth]
  plot ({-\x},{2*sqrt((\x*\x)/9-1)});
\draw[aksen,very thick,domain=3:5.6,samples=60,smooth]
  plot ({-\x},{-2*sqrt((\x*\x)/9-1)});

% asimtot y = ±(b/a)x digambar garis putus-putus
\draw[asim] (-5.25,-3.5) -- (5.25,3.5);
\draw[asim] (-5.25,3.5) -- (5.25,-3.5);
```

Beberapa hal yang perlu diperhatikan Bapak/Ibu kalau mau mencoba:

Pertama, dari persamaan $y^2 = b^2(x^2/a^2 - 1)$ kita dapat $y = \pm b\sqrt{x^2/a^2 - 1}$, dan itulah yang saya tulis di dalam `plot`. Domainnya mulai dari $3$, bukan dari $0$, karena untuk $x < 3$ fungsi akarnya negatif — kalau domainnya salah, TikZ langsung protes dengan pesan *domain invalid* dan menggambar apa adanya (saya pernah mengalaminya, dan protes itu justru membantu).

Kedua, saya menggambar empat `plot` alih-alih satu, karena keempatnya adalah empat potongan kurva: cabang kanan atas, kanan bawah, kiri atas, kiri bawah. Menyatukan mereka dalam satu `plot` dengan parameter yang melewati titik puncak bisa dilakukan, tapi versi empat potongan ini lebih mudah dibaca murid saya yang ikut belajar kodenya.

Ketiga, kotak kecil berukuran $2a \times 2b$ di tengah gambar ternyata alat bantu yang ampuh. Sudut-sudut kotak itulah tempat kedua asimtot lewat. Saat menunjukkan ini di kelas, saya meminta siswa menebak dulu ke mana garis putus-putus itu akan mengarah, sebelum saya menggambar garisnya. Tebakan mereka biasanya mengarah ke vertikal, dan keheranan mereka saat melihat garisnya miring justru membuat asimtot lebih mudah diingat.

Hasil render lengkapnya — hiperbola beserta asimtot, fokus, puncak, dan persamaannya — tampak seperti ini:

![Hiperbola x²/9 − y²/4 = 1 dengan asimtot y = ±(b/a)x dan fokus F₁ serta F₂](hiperbola-asimtot.png)

Gambar ini dihasilkan langsung dari berkas `.tex` yang saya sertakan di akhir artikel, jadi geometrinya persis sama dengan kode di atas: kurva kuning dihitung dari rumusnya, garis putus-putusnya benar-benar melewati sudut-sudut kotak asimtot, dan titik fokusnya diletakkan di $(\pm\sqrt{13}, 0)$.

## Kembali ke Kelas

Dengan gambar yang jujur, percakapan dengan Rani berjalan lain arah. Kita telusuri bersama: ambil $x = 4$, jarak vertikal kurva ke asimtotnya $|2\sqrt{16/9-1} - \tfrac{2}{3}\cdot 4| \approx 0{,}14$. Ambil $x = 10$, selisihnya tinggal sekitar $0{,}02$. Semakin jauh, semakin kecil — tapi tidak pernah nol. Kurvanya tidak membusuk, dia hanya semakin sopan mendekati pagarnya.

Anak laki-laki di bangku belakang kemudian menimpali, "Berarti elips itu kurangnya sedikit, hiperbola kurangnya banyak, Pak?" Saya tertawa. Kurang presisi secara matematis, tapi arahnya benar: ganti penjumlahan menjadi pengurangan, dan satu kurva yang memeluk menjadi dua kurva yang saling menjauh. Perbedaan satu tanda, perbedaan nasib.

Hal yang sama terjadi kalau kita tukar posisinya: $\frac{y^2}{b^2} - \frac{x^2}{a^2} = 1$ membuka cabang ke atas dan ke bawah. Dan untuk semua varian itu, asimtotnya tetap keluar dari kotak yang sama. Kotak kecil itu layak dapat tempat di papan tulis Bapak/Ibu semua.

Jadi kalau nanti ada siswa yang bertanya kenapa ada dua kurva padahal persamaannya satu, atau kenapa kurvanya "membusuk", itu bukan tanda kelas meleset dari rencana. Itu tanda gambar kita bekerja lebih keras dari yang saya duga. TikZ hanya alat gambar, tapi alat gambar yang tidak berbohong membuat pertanyaan-pertanyaan seperti itu punya tempat untuk dijawab.

> 📎 **Berkas TikZ lengkap:** [hiperbola-tikz.tex](tex/hiperbola-tikz.tex) — siap kompilasi (butuh paket `tikz`).
