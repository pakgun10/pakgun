---
title: "Grafik Fungsi Kosinus dengan TikZ: Kembar Sinus yang Bergeser Seperempat Putaran"
date: 2026-12-03T20:00:00+07:00
draft: false
authors: ["Gunanto"]
description: "Setelah grafik sinus, murid saya selalu bertanya soal kosinus. Catatan kelas tentang mengajarkan fungsi kosinus sebagai gelombang yang dimulai dari puncak, dan menggambar grafiknya dengan TikZ yang dihitung sungguhan."
featuredImage: "featured-image.png"
tags: ["TikZ", "Trigonometri", "Fungsi", "Bahan Ajar"]
categories: ["Matematika", "TikZ"]
math:
  enable: true
---

Pekan lalu, begitu lembar kerja grafik sinus selesai dibagikan dan kurva kuning di lembar mereka mulai terbaca, seorang murid di kelas VIII—sebut saja Rani—mengangkat tangan dengan wajah ragu. "Pak, kalau kosinus? Kemarin di ponsel saya, kalkulatornya ada tombol cos. Katanya mirip sin. Sama atau beda, Pak?" Pertanyaan itu datang justru saat saya baru selesai puas dengan sinus. Padahal saya sudah tahu, pertanyaan itu akan datang—selalu datang—hampir di jam yang sama setiap tahun.

Tahun-tahun pertama mengajar materi ini, saya menjawab dengan definisi: "Kosinus itu perbandingan sisi samping dengan sisi miring." Dan saya langsung menyesal. Wajah-wajah di kelas yang tadi hidup karena roda feris mendadak kosong lagi. Definisi segitiga itu benar secara matematika, tapi ia menjawab pertanyaan yang belum ditanyakan. Yang ditanyakan Rani bukan definisi—ia bertanya tentang *hubungan*: kalau sinus sudah kita kenal sebagai jejak ketinggian titik di roda yang berputar, kosinus itu siapa?

<!--more-->

## Mulai dari Pertanyaan yang Sama, Roda yang Sama

Cara yang saya pakai sekarang sederhana: roda feris yang sama dengan materi sinus, tapi titik yang diawasi diganti. Dulu kami memantau *tinggi* titik di tepi roda. Kali ini saya menaruh patok di titik start—di ujung kanan roda, sejajar dengan poros—dan kami memantau jarak *mendatar* titik itu dari patok, bukan tingginya.

Peragaannya bahkan lebih mudah dari sinus, karena tidak perlu mengukur ke atas-bawah. Saya minta satu siswa berdiri tepat di samping papan, sejajar dengan titik start, lalu kami putar roda perlahan. Saat roda baru seperempat putaran, siswa itu harus melangkah mendekat ke papan. Saat setengah putaran, ia paling jauh di sebelah kiri. Kami catat jaraknya di setiap seperempat putaran, dan barisan angkanya muncul:

$$1,\ 0,\ -1,\ 0,\ 1,\ 0,\ -1,\ \dots$$

Barisan yang sama dengan sinus! Hanya saja posisi awalnya berbeda. Sinus mulai dari nol dan baru naik ke satu seperempat periode kemudian. Kosinus mulai dari satu *langsung di awal*—karena titik yang diawasi memang sudah di posisi paling kanan sebelum roda berputar. Di titik inilah biasanya ada murid yang berteriak lebih dulu daripada saya: "Berarti sama aja, Pak, cuma geser!" Ya. Dan gesernya bukan angka asal, tapi seperempat putaran—seperempat periode. Dari peragaan itu, hubungan yang nanti di kelas lanjutan ditulis sebagai rumus $\cos t = \sin\left(t + \tfrac{\pi}{2}\right)$ terasa seperti kesimpulan yang mereka temukan sendiri, bukan fakta yang saya turunkan dari langit.

## Kurva yang Mulai dari Puncak

Untuk lembar kerja, saya ingin grafik kosinus dua periode penuh, dari nol sampai $4\pi$, dengan titik awal yang jelas terlihat menempel di satu. Kalau di sinus puncak pertama berada di tengah-tengah antara nol dan seperempat periode, di kosinus puncaknya *sudah ada di situ* sejak $t = 0$. Perbedaan kecil ini justru kunci visualnya: murid yang tadi kemarin menggambar sinus bisa langsung membandingkan dua lembar itu berdampingan dan melihat sendiri geserannya.

Kode TikZ-nya nyaris sama dengan grafik sinus yang pernah saya tulis, dengan dua perubahan kecil yang justru sering jadi bahan diskusi:

```latex
\begin{tikzpicture}[x=0.72cm,y=1.5cm]
  \draw[->] (-1.2,0) -- (13.6,0) node[below left] {$t$};
  \draw[->] (0,-1.6) -- (0,1.9) node[left] {$h(t)$};
  \draw[very thick, domain=0:12.56637, samples=300, smooth]
    plot (\x, {cos(deg(\x))});
\end{tikzpicture}
```

Perubahan pertama jelas: `cos(deg(\x))` menggantikan `sin(deg(\x))`. Tetap wajib pakai `deg()`, karena TikZ menghitung trigonometri dalam derajat sementara sumbu kita radian—kesalahan yang sama yang dulu membuat kurva saya osilasi gila. Perubahan kedua lebih halus dan sering luput: domainnya tetap `0:12.56637` (itu $4\pi$ yang sudah dihitung, bukan ditaksir), tapi kalau seseorang mengganti domainnya jadi mulai dari angka negatif, kurva sinus dan kosinus yang dibandingkan harus digeser konsisten—kalau tidak, gambar perbandingan itu justru akan berbohong tentang geserannya. Detail sekecil ini yang membuat saya selalu mengecek ulang koordinat awal dan akhir setiap grafik fungsi sebelum dicetak.

![](grafik-kosinus-tikz.png)
*Dua periode fungsi $h(t) = \cos t$ untuk $0 \le t \le 4\pi$. Titik kuning di $(0,1)$ menandai sesuatu yang tidak dimiliki sinus: grafik ini tidak pernah mulai dari nol. Ia lahir di puncak, turun ke lembah di $\tfrac12 T$, dan kembali ke puncak di $T$.*

## Titik Kunci yang Bisa Dipertanggungjawabkan

Pola lima titik kunci di kosinus ternyata lebih mudah diingat murid daripada sinus, karena titiknya jatuh persis di tanda pembagi yang sudah mereka hafal dari sinus sendiri:

```latex
\fill (0,1) circle (2.4pt);        % puncak di t = 0
\fill (1.5708,0) circle (2.4pt);   % nol di t = 1/4 T
\fill (3.1416,-1) circle (2.4pt);  % lembah di t = 1/2 T
\fill (4.7124,0) circle (2.4pt);   % nol di t = 3/4 T
\fill (6.2832,1) circle (2.4pt);   % puncak di t = T
```

Dari lima titik itu, siswa yang tadi kemarin berhasil menyusun sinus dengan pola "naik ke satu, turun ke nol, turun ke minus satu, naik ke nol, naik ke satu" kini menyusun kosinus dengan pola yang hampir cermin: "mulai di satu, turun ke nol, turun ke minus satu, naik ke nol, kembali ke satu." Bedanya hanya posisi awal. Dan saat dua lembar kerja itu diletakkan bersebelahan di meja kelompok, geseran seperempat periode itu bukan lagi pernyataan di papan tulis—ia sesuatu yang bisa diukur dengan jari.

Momen favorit saya tahun ini datang dari murid yang biasanya paling diam, sebut saja Danu. Ia menaruh dua lembar kerja itu berdampingan, menyoakan jarinya dari puncak sinus ke puncak kosinus, lalu berkata pelan, "Jadi kalau roda-nya digeser dikit, semua kurvanya ikut geser, Pak? Rodanya aja yang beda, jalannya sama?" Saya belum pernah menjelaskan konsep *fase* dengan kalimat sebagus itu. Dan kalimat itu tidak ada di buku paket—ia muncul karena gambar yang dibandingkan dihitung dengan jujur, bukan ditarik asal, sehingga pergeserannya benar-benar kelihatan sama jauh di mana pun kita membandingkannya.

## Penutup: Satu Roda, Dua Cara Memandang

Kalau saya refleksikan, pasangan sinus-kosinus ini salah satu materi yang paling diuntungkan oleh gambar yang presisi. Di geometri, gambar asal sering masih bisa dimaafkan karena konsepnya bisa diselamatkan lewat hitungan. Di gelombang, tidak. Gambar yang asal langsung mencemarkan konsep periodisitas dan pergeseran fase—dua hal yang justru menjadi seluruh isi materi ini. Karena itu saya berhenti menggambar kurva ini dengan tangan di papan (kecuali sebagai sketsa cepat yang saya akui sendiri "ini kasar, ya"), dan memindahkannya ke TikZ yang setiap puncak dan setiap nolnya dihitung.

Bagi rekan guru yang ingin mencoba, berkas lengkapnya saya sertakan di bawah. Butuh paket `tikz` dan `amsmath`, dan grafiknya siap untuk lembar kerja atau perbandingan dua kurva berdampingan.

> 📎 **Berkas TikZ lengkap:** [tikz-grafik-fungsi-kosinus.tex](tex/tikz-grafik-fungsi-kosinus.tex) — siap kompilasi (butuh paket `tikz`).

Setahun terakhir, saya mulai melihat pasangan sinus-kosinus bukan sebagai dua materi terpisah yang disusul-menyusul, tapi satu materi tunggal tentang satu roda yang sama—hanya beda sudut pandang. Kosinus, akhirnya, bagi murid-murid saya bukan lagi "fungsi lain di kalkulator" seperti yang Rani tanyakan pekan lalu. Ia adalah jawaban atas pertanyaan yang sama, ditanyakan dari arah yang berbeda. Dan itu, saya rasa, pelajaran matematika yang jauh lebih berharga daripada sekadar tahu letak puncak dan lembahnya.
