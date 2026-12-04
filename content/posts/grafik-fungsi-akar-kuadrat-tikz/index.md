---
title: "Menggambar Grafik Fungsi Akar Kuadrat dengan TikZ: Kurva yang Berhenti di Titik Nol"
date: 2026-12-04T22:20:00+07:00
draft: false
authors: ["Gunanto"]
description: "Fungsi akar kuadrat punya domain yang tegas: tidak boleh negatif. Artikel ini membahas cara menggambar grafiknya dengan TikZ agar kurva berhenti tepat di titik nol, tidak mengarang bagian yang tidak ada."
featuredImage: "featured-image.png"
tags: ["TikZ", "fungsi akar kuadrat", "geometri", "media pembelajaran"]
categories: ["Matematika"]
math:
  enable: true
---

Ada satu momen yang setiap tahun saya sambut dengan senyum geli di kelas IX. Kami sedang membahas fungsi akar kuadrat, dan saya baru saja menuliskan $y = \sqrt{x}$ di papan ketika seorang siswa di barisan depan, katanya Rafi, angkat tangan. "Pak, kalau $x$-nya negatif gimana?"

Pertanyaan bagus. Sayangnya, di buku yang biasa kami pakai, grafik $y = \sqrt{x}$ sering digambar begitu saja seperti kurva lainnya: muncul dari kiri bawah, naik ke kanan atas, lengkap. Padahal justru karakter grafik inilah yang paling jujur: **ia tidak ada untuk $x$ negatif**. Kurvanya berhenti di titik asal dan tidak berani melangkah ke kiri.

<!--more-->

## Domain yang Tegas: Titik Awal yang Tidak Bisa Ditawar

Sebelum bicara TikZ, saya biasa menggali dulu ke makna fungsinya. Akar kuadrat dari bilangan negatif bukanlah bilangan real, jadi fungsi $f(x) = \sqrt{x}$ hanya punya nilai untuk $x \geq 0$. Itu artinya domainnya $[0, \infty)$, dan grafiknya **harus mulai di titik $(0,0)$**.

Kesalahan yang paling sering saya lihat di kertas siswa bukanlah salah hitung, tapi salah *gambar*: kurva digambar seolah-olah menyambung dari kuadran kedua, atau parabola diputar dan langsung diklaim sebagai grafik akar. Ketika saya tanya, "Bagian kiri ini nilainya apa?", mereka terdiam. Di titik itulah mereka menyadari bahwa grafik bukan hiasan, tapi *klaim* — klaim bahwa setiap titik di kurva itu benar-benar memenuhi rumusnya.

Karena itu pula, gambar grafik akar kuadrat di lembar soal atau slide harus jujur. Kalau kurvanya digambar lewat di $x$ negatif, itu bukan sekadar kurang rapi; itu salah secara matematis. Dan di sinilah TikZ justru jadi teman yang baik, karena TikZ tidak menggambar apa pun di luar domain yang kita tentukan.

## Merencanakan Kurva Sebelum Menggambar

Persamaan kurvanya sendiri sederhana:

$$y = \sqrt{x}$$

Beberapa titik kunci yang biasa saya pakai:

- $(0,0)$: titik awal, ujung kurva.
- $(1,1)$ dan $(4,2)$: titik-titik yang mudah dihitung siswa.
- Karakternya: naik terus, tapi makin landai — naik cepat di awal lalu melambat.

Sifat "cepat di awal, lambat kemudian" ini penting untuk ditangkap gambar. Kurva $\sqrt{x}$ itu cekung ke bawah: di dekat nol ia tegak, makin ke kanan ia merunduk lembut. Kalau siswa menggambar dengan menghubungkan tiga titik pakai penggaris, hasilnya jadi segmen garis putus-putus yang tidak mewakili sifat fungsi itu sama sekali.

![Grafik $y=\sqrt{x}$ yang berhenti di titik asal, dengan titik bantu $(1,1)$ dan $(4,2)$](grafik-akar-kuadrat.png)

## Menggambar dengan TikZ: Kurva yang Berhenti di Nol

Perintah utamanya adalah `plot` dengan `domain`:

```latex
\begin{tikzpicture}[scale=1.05,>=stealth]
  \draw[very thick,->] (-0.8,0) -- (8.2,0) node[below] {$x$};
  \draw[very thick,->] (0,-0.8) -- (0,4.2) node[left] {$y$};
  \draw[ultra thick,ak,domain=0:4,samples=200] plot (\x,{sqrt(\x)});
\end{tikzpicture}
```

Dua hal yang membuat gambar ini jujur:

**Pertama, `domain=0:4`.** Kurva hanya digambar dari $x=0$ sampai $x=4$. TikZ tidak akan "baik hati" memperpanjang kurva ke kiri. Batas domain inilah yang secara visual mengucapkan kalimat yang sama dengan kalimat saya di papan: *fungsi ini tidak ada di kiri nol*.

**Kedua, `samples=200`.** Tanpa sampel yang cukup, kurva di dekat titik nol bisa tampak patah atau bergelombang. Padahal justru di sanalah bentuk khasnya paling terlihat — bagian yang hampir vertikal tanda "cepat naik di awal". Dengan sampel rapat, lengkungannya halus dan siswa bisa melihat sifat cekungnya dengan mata telanjang.

Saya juga menambahkan titik bantu $(1,1)$ dan $(4,2)$ dengan garis putus-putus ke kedua sumbu. Ini bukan hiasan. Ketika siswa membaca grafik, garis putus-putus itu mengajak mereka melakukan hal yang sama saat mereka membaca nilai fungsi: "dari $x = 4$, naik ke kurva, lalu ke sumbu $y$ — dapat $2$."

```latex
\foreach \x/\y in {1/1, 4/2} {
  \fill[ak] (\x,{sqrt(\x)}) circle (2.2pt);
  \draw[thin,dotted] (\x,{sqrt(\x)}) -- (\x,0);
  \draw[thin,dotted] (\x,{sqrt(\x)}) -- (0,{sqrt(\x)});
}
```

Perhatikan satu detail: koordinatnya ditulis `\x,{sqrt(\x)}`, bukan angka yang saya ketik manual. Kalau saya mengubah domain jadi `0:9`, titik bantu ikut bergeser otomatis karena dihitung dari fungsi yang sama. Gambar tidak pernah berbohong karena ia tidak pernah diberi kesempatan — semuanya diturunkan dari satu sumber kebenaran, rumusnya sendiri.

## Di Kelas: Grafik Sebagai Alat Bicara

Dalam satu pertemuan, gambar ini saya pakai untuk tiga hal yang berbeda.

Pertama, **pembacaan nilai**. Saya tunjuk $x = 2$ dan tanya nilainya. Siswa menjawab "sekitar $1{,}4$", dan di situ kami bahas kenapa jawabannya *tidak bulat* — tidak seperti fungsi linear yang rapi. Akar kuadrat sengaja saya pilihkan karena jawabannya sering irasional, dan itu bagus untuk menggeser keyakinan keliru bahwa "grafik di kertas pasti melalui titik-titik yang cantik".

Kedua, **perbandingan dengan $y = x^2$**. Saya gambar keduanya berdampingan dan tanya, "Apa hubungan keduanya?" Siswa lambat laun menemukan sendiri bahwa keduanya saling mencerminkan terhadap garis $y = x$. Ini cerita yang sama dengan invers fungsi, tapi datang lewat gambar dulu, bukan lewat simbol. Ada siswa yang akhirnya bilang, "Oh, jadi grafik akarnya itu grafik kuadrat yang diputar?" — kalimat yang tidak akan muncul kalau saya langsung memberi rumus inversnya di awal.

Ketiga, **pertanyaan Rafi tadi: bagaimana kalau $x$ negatif?** Dengan gambar yang jujur, jawabannya terlihat: tidak ada kurva di sana. Lalu kami lanjutkan diskusinya ke wilayah bilangan imajiner hanya sebagai *kabar*, bukan materi ujian — cukup sampai "nanti di SMA kalian tahu ada dunia lain di sana". Menunda sesuatu dengan jujur lebih baik daripada memanipulasi gambar supaya terlihat "lengkap".

## Nota Kecil untuk Gambar Soal

Kalau Bapak/Ibu hendak memakai grafik ini di lembar soal, ada beberapa hal yang sudah terbukti menyelamatkan waktu saya:

- Selalu gambar titik bantu pada $x$ kuadrat sempurna ($1$, $4$, $9$) supaya pembacaan nilainya bersih.
- Jangan pernah menggambar kurva menembus kuadran kedua, sekecil apa pun, "supaya kelihatan penuh".
- Untuk pertanyaan "di mana kurva memotong sumbu $x$?", jawabannya satu titik saja: di nol. Jadi kalau soal meminta *titik potong* (jamak), periksa lagi soalnya.

Detail-detail kecil ini terasa sepele sampai kita menemukan siswa yang menghafal gambar yang salah dari soal lembar fotokopian yang kurvanya digambar asal.

## Penutup: Gambar yang Berhenti Berarti Gambar yang Jujur

Ada pelajaran yang lebih luas dari sekadar fungsi akar kuadrat di sini. Mengajar matematika lewat gambar itu menuntut kejujuran ganda: gambar harus jujur pada rumus, dan guru harus jujur pada batas-batas materi. Grafik $y = \sqrt{x}$ yang berhenti di titik asal adalah dua kejujuran itu sekaligus — ia tidak melangkah ke wilayah yang tidak ia pahami.

TikZ membantu saya menahan diri. Kurvanya digambar hanya sejauh domainnya, sampelnya cukup rapat supaya bentuknya bisa dipercaya, dan titik-titik bantunya dihitung dari fungsi yang sama dengan kurvanya. Saya tinggal memilih apa yang mau saya tanyakan pada siswa setelah gambar itu menempel di papan.

Dan kalau suatu hari ada lagi siswa yang bertanya, "Pak, kalau $x$-nya negatif gimana?" — saya sudah punya jawaban yang bisa ditunjuk, bukan cuma dijelaskan.

> 📎 **Berkas TikZ lengkap:** [akar-kuadrat.tex](tex/akar-kuadrat.tex) — siap kompilasi (butuh paket `tikz`).
