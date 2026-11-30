---
title: "Seberapa Jauh Dua Titik? Menggambar Jarak Dua Titik di Bidang Koordinat dengan TikZ"
date: 2026-11-30T20:01:00+07:00
draft: false
authors: ["Gunanto"]
description: "Dua titik di bidang koordinat selalu membentuk segitiga siku-siku — menggambar segitiga itu dengan TikZ membuat rumus jarak terlihat, bukan sekadar dihafal."
featuredImage: "featured-image.webp"
tags: ["tikz", "koordinat", "pythagoras", "kelas viii", "bahan ajar"]
categories: ["Matematika"]
math:
  enable: true
---

Di kelas VIII, setelah murid-murid saya lancar membaca koordinat titik, saya menulis dua titik di papan tulis — $A(1, 2)$ dan $B(4, 6)$ — lalu bertanya, "Seberapa jauh $A$ dari $B$?" Seorang murid menjawab $3$, karena $4-1=3$. Yang lain menjawab $4$, karena $6-2=4$. Keduanya yakin, dan keduanya salah setengah. Jarak dua titik bukan selisih absisnya saja, bukan pula selisih ordinatnya saja — ia adalah sisi miring dari segitiga siku-siku yang dibentuk kedua titik itu. Dan segitiga itu, kalau digambar dengan TikZ, langsung terlihat oleh mata.

<!--more-->

## Dua titik selalu menyembunyikan segitiga siku-siku

Ambil titik $A(1, 2)$ dan $B(4, 6)$. Dari $A$, tarik garis mendatar sampai tepat di bawah $B$ — sampai di titik $(4, 2)$. Dari situ, tarik garis tegak ke atas sampai ke $B$. Dua garis itu tegak lurus, dan bersama garis $AB$ mereka membentuk segitiga siku-siku. Panjang kaki mendatarnya adalah selisih absis: $4-1=3$. Panjang kaki tegaknya adalah selisih ordinat: $6-2=4$. Maka jarak $AB$ adalah sisi miringnya: $\sqrt{3^2+4^2}=\sqrt{25}=5$.

![Dua titik A(1,2) dan B(4,6) membentuk segitiga siku-siku berkaki 3 dan 4, jaraknya 5](jarak-dua-titik-contoh-345.png)
*Gambar 1. Dua titik $A(1, 2)$ dan $B(4, 6)$ membentuk segitiga siku-siku berkaki $3$ dan $4$, sehingga jaraknya $d = \sqrt{3^2+4^2} = 5$.*

Kenapa cara ini selalu berhasil? Karena garis mendatar dan garis tegak selalu tegak lurus. Selama kedua titik tidak segaris mendatar atau segaris tegak, segitiga siku-sikunya selalu ada, tersembunyi di antara keduanya. Rumus jarak yang biasa ditulis di buku — $d = \sqrt{(x_2-x_1)^2+(y_2-y_1)^2}$ — sebenarnya tidak lain adalah Teorema Pythagoras yang ditulis dengan nama lain: $(x_2-x_1)$ dan $(y_2-y_1)$ adalah kedua kakinya, $d$ adalah sisi miringnya.

## Menggambar segitiganya dengan TikZ

Dalam TikZ, saya selalu mulai dari koordinatnya, bukan dari gambarnya. Saya tetapkan dulu kedua titik dengan `\def`, lalu semua garis lahir dari angka yang sama — mengganti koordinat di `\def` berarti mengganti seluruh gambar, dan gambarnya tidak pernah berbohong tentang angkanya. Ini pola untuk Gambar 1:

```latex
\begin{tikzpicture}[scale=0.85]
  \def\Ax{1} \def\Ay{2} \def\Bx{4} \def\By{6}
  \draw[step=1, gray!25, very thin] (-0.5,-0.5) grid (5.5,7.5);
  \draw[->, thick] (-0.5,0) -- (5.5,0) node[below right] {$x$};
  \draw[->, thick] (0,-0.5) -- (0,7.5) node[above left] {$y$};
  \draw[dashed, gray] (\Ax,\Ay) -- (\Bx,\Ay);
  \draw[dashed, gray] (\Bx,\Ay) -- (\Bx,\By);
  \draw[thick, navy] (\Ax,\Ay) -- (\Bx,\By);
  \draw[emas, thick] (3.7,2) -- (3.7,2.3) -- (4,2.3);
  \node[below] at (2.5,2) {$3$};
  \node[right] at (4,4) {$4$};
  \node[above left] at (2.5,4) {$d = 5$};
  \fill[navy] (\Ax,\Ay) circle (0.07);
  \fill[navy] (\Bx,\By) circle (0.07);
  \node[below left] at (\Ax,\Ay) {$A(1,2)$};
  \node[above right] at (\Bx,\By) {$B(4,6)$};
\end{tikzpicture}
```

Ada tiga keputusan kecil di kode ini. Pertama, kisi-kisi saya gambar tipis dan pucat (`gray!25`), supaya ia membantu membaca koordinat tanpa berebut perhatian dengan segitiganya. Kedua, kaki-kaki segitiga saya gambar putus-putus dan abu-abu, sedangkan sisi miringnya garis penuh berwarna navy — mata murid langsung tahu mana yang dicari. Ketiga, tanda siku-siku saya gambar sebagai garis patah tiga ruas berwarna emas di sudut $(4, 2)$ — tanda yang sama seperti di buku paket, supaya murid mengenalinya sebagai "di sinilah Pythagoras berlaku".

Label angka pun saya letakkan mengikuti garisnya: $3$ di bawah kaki mendatar, $4$ di kanan kaki tegak, dan $d = 5$ di atas sisi miring, digeser sedikit ke luar supaya tidak menimpa garisnya.

## Koordinat negatif: kuadrat menghapus tanda

Contoh kedua saya sengaja memakai koordinat negatif: $P(-2, 1)$ dan $Q(3, -3)$. Selisih absisnya $3-(-2)=5$, selisih ordinatnya $-3-1=-4$. Di sinilah sebagian murid berhenti — mereka tidak yakin apakah tanda minus itu ikut dihitung. Jawabannya: karena rumus jarak menguadratkan kedua selisih itu, dan kuadrat menghapus tanda. $d=\sqrt{5^2+(-4)^2}=\sqrt{25+16}=\sqrt{41}\approx 6{,}4$.

![Dua titik P(-2,1) dan Q(3,-3): selisih absis 5, selisih ordinat -4, jarak akar 41 sekitar 6,4](jarak-dua-titik-koordinat-negatif.png)
*Gambar 2. Dua titik $P(-2, 1)$ dan $Q(3, -3)$: selisih absis $5$, selisih ordinat $-4$, sehingga $d = \sqrt{5^2+(-4)^2} = \sqrt{41} \approx 6{,}4$.*

Di sinilah murid saya sering berhenti untuk kedua kalinya: $\sqrt{41}$ tidak bulat. Mereka bertanya, "Pak, jawabannya berapa?" Saya jawab: $\sqrt{41}$ itu sendiri sudah jawaban yang sah — ia adalah bilangan yang kalau dikuadratkan menghasilkan $41$. Angka $6{,}4$ hanya pendekatannya. Jarak tidak harus bilangan bulat, dan tidak semua soal memakai tripel Pythagoras yang rapi seperti contoh pertama. Justru contoh yang tidak bulat inilah yang mengajari mereka bahwa rumus lebih penting daripada kebetulan angka yang cantik.

Ada satu kasus istimewa: dua titik yang segaris tegak atau segaris mendatar. Untuk $(2, 1)$ dan $(2, 6)$, selisih absisnya $0$ — segitiganya gepeng menjadi garis, dan jaraknya tinggal selisih ordinat: $5$. Untuk $(1, 3)$ dan $(7, 3)$, selisih ordinatnya $0$ dan jaraknya tinggal selisih absis: $6$. Rumus yang sama tetap berlaku; satu kakinya nol, dan Pythagoras pun setuju: $\sqrt{5^2+0^2}=5$.

## Dua jebakan yang selalu muncul

Jebakan pertama: **hanya mengurangkan satu arah**. Murid yang menjawab $3$ atau $4$ untuk contoh pertama sebenarnya sudah menemukan kaki segitiganya — hanya saja ia mengira kaki itu adalah jaraknya. Gambar 1 menyembuhkan jebakan ini dengan cepat: begitu segitiganya terlihat, jelas bahwa $3$ dan $4$ adalah kaki, sedangkan yang ditanyakan adalah sisi miringnya.

Jebakan kedua: **lupa mengakarkan**. Setelah menghitung $3^2+4^2=25$, tidak sedikit murid yang berhenti dan menulis jaraknya $25$. Saya selalu meminta mereka kembali ke gambar: $25$ itu luas persegi pada sisi miring, bukan panjang sisi miringnya. Mengakarkan adalah langkah terakhir yang tidak boleh dilompati — dan label $d = 5$ di Gambar 1 saya tulis lengkap dengan akar di sebelahnya, supaya langkah itu terlihat.

## Latihan cepat: tebak dulu, hitung kemudian

Di akhir jam, saya memberi dua pasang titik tanpa gambar: $A(0, 0)$ dan $B(6, 8)$, lalu $C(-1, -1)$ dan $D(2, 3)$. Tugas murid: tebak dulu jaraknya, baru hitung. Yang pertama tripel $6$-$8$-$10$ — jaraknya $10$. Yang kedua selisihnya $3$ dan $4$ lagi — jaraknya $5$. Murid yang menebak sebelum menghitung biasanya lebih ingat, karena tebakannya menjadi taruhan kecil dengan dirinya sendiri.

Untuk pekerjaan rumah, saya meminta mereka menggambar sendiri satu pasang titik — bebas, asal tidak segaris — lalu menggambar segitiganya dengan pola kode yang sama dan menghitung jaraknya. Kode yang mereka tulis lebih jujur daripada jawaban di buku: kalau koordinatnya salah ketik, gambarnya ikut salah, dan mereka sendiri yang melihat.

Sejak menggambar segitiga ini di LKPD, pertanyaan "seberapa jauh" tidak lagi dijawab dengan menebak selisih. Murid melihat dulu segitiganya, baru menghitung. Rumus jarak bukan hafalan — ia adalah Pythagoras yang sedang menyamar sebagai soal koordinat.

> 📎 **Berkas TikZ lengkap:** [jarak-dua-titik-bidang-koordinat.tex](tex/jarak-dua-titik-bidang-koordinat.tex) — dokumen siap kompilasi (butuh paket `tikz`). Silakan ganti angka-angkanya untuk dokumen Anda sendiri.
