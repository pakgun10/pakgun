---
weight: 1
title: "Bayangan yang Membesar dari Satu Titik: Mengajar Dilatasi di Kelas IX"
date: 2026-12-17T05:40:00+07:00
draft: false
authors: ["Gunanto"]
description: "Dilatasi bukan sekadar memperbesar gambar. Setiap titik bergerak menjauhi atau mendekati satu titik pusat sejauh faktor skala yang sama — dan dari aturan sederhana itu lahir bayangan yang sebangun, terbalik, atau menyusut."
featuredImage: "featured-image.webp"
tags: ["Geometri", "Dilatasi", "Transformasi Geometri", "Faktor Skala", "Kesebangunan", "Kelas IX"]
categories: ["Matematika"]

math:
  enable: true
---

"Pak, ini seperti bayangan dari senter, ya?" Seorang murid bertanya begitu ketika saya menggambar satu titik di papan, lalu segitiga kecil di dekatnya, lalu segitiga yang lebih besar di belakangnya. Ia benar, dan pertanyaan itu jauh lebih baik daripada definisi mana pun yang bisa saya tuliskan. Bayangan sebuah benda dari lampu yang kecil memang membesar ke segala arah dari satu titik. Dilatasi adalah cara matematika menuliskan bayangan senter itu dengan rapi.

Di antara empat transformasi yang dipelajari di kelas IX — translasi, refleksi, rotasi, dan dilatasi — dilatasi adalah satu-satunya yang mengubah ukuran. Tiga yang lain memindahkan bangun apa adanya; dilatasi memperbesar atau memperkecilnya, tetapi dengan aturan yang sangat disiplin: semua titik bergerak terhadap satu titik pusat, dengan faktor yang sama.

<!--more-->

## Dua hal yang menentukan segalanya

Sebuah dilatasi ditentukan oleh tepat dua hal: **titik pusat** dan **faktor skala**, yang biasanya ditulis $k$. Aturannya berbunyi begini: bayangan sebuah titik $P$ adalah titik $P'$ yang terletak pada garis dari pusat melalui $P$, dengan jarak dari pusat sama dengan $k$ kali jarak semula.

Kalau pusatnya titik asal $O(0,0)$, aturannya menjadi sangat sederhana. Titik $P(x,y)$ berpindah ke $P'(kx, ky)$: kedua koordinatnya cukup dikalikan $k$. Kesederhanaan inilah yang kadang membuat murid mengira dilatasi hanya soal mengalikan koordinat. Padahal perkalian itu hanyalah akibat; sebabnya adalah jarak dari pusat yang membesar $k$ kali. Murid yang memahami sebabnya tidak akan bingung ketika pusatnya bukan titik asal, sedangkan murid yang hanya menghafal perkalian akan berhenti di soal pertama yang pusatnya bergeser.

## Segitiga yang menjauh dari pusat

Ambil segitiga dengan titik sudut $A(1,1)$, $B(3,1)$, dan $C(1,3)$, lalu dilatasikan dengan pusat $O(0,0)$ dan faktor skala $k=2$. Setiap koordinat dikalikan dua:

$$A(1,1) \to A'(2,2), \qquad B(3,1) \to B'(6,2), \qquad C(1,3) \to C'(2,6).$$

![Segitiga ABC dengan A(1,1), B(3,1), C(1,3) didilatasikan dari pusat O dengan faktor skala 2 menjadi segitiga A'B'C' dengan A'(2,2), B'(6,2), C'(2,6); garis putus-putus dari O melewati setiap titik sudut menuju bayangannya](diagram-dilatasi-segitiga.png)

Perhatikan garis putus-putus pada gambar. Setiap titik sudut, bayangannya, dan titik pusat selalu segaris — inilah sidik jari dilatasi, dan cara tercepat memeriksa apakah sebuah gambar benar. Sisi $AB$ yang semula panjangnya 2 satuan menjadi $A'B'$ sepanjang 4 satuan; sisi $AC$ dari 2 menjadi 4. Semua sisi membesar dua kali, sudut-sudutnya tetap, sehingga segitiga bayangan sebangun dengan segitiga asal. Luasnya pun mengikuti aturan yang sudah kita kenal: luas asal $\tfrac12 \times 2 \times 2 = 2$ satuan luas, luas bayangan $\tfrac12 \times 4 \times 4 = 8$ satuan luas — empat kali lipat, yaitu $k^2$.

Di sinilah dilatasi bertemu kesebangunan. Dua bangun yang sebangun selalu bisa dipandang sebagai hasil dilatasi (mungkin ditambah pergeseran atau putaran), dan faktor skala dilatasi adalah perbandingan sisi-sisi yang bersesuaian. Murid yang melihat hubungan ini tidak lagi menghafal dua bab yang terpisah.

## Faktor skala bercerita banyak

Nilai $k$ menentukan nasib bayangannya, dan membacanya sebelum menghitung adalah kebiasaan yang saya latih terus:

| Faktor skala | Yang terjadi |
| --- | --- |
| $k > 1$ | bayangan membesar, searah dari pusat |
| $k = 1$ | tidak berubah sama sekali |
| $0 < k < 1$ | bayangan menyusut, mendekati pusat |
| $k = -1$ | sama besar, tetapi terbalik ke sisi berlawanan pusat |
| $k < -1$ | membesar sekaligus terbalik |

Dengan segitiga yang sama, $k = \tfrac12$ menghasilkan $A'(\tfrac12,\tfrac12)$, $B'(\tfrac32,\tfrac12)$, $C'(\tfrac12,\tfrac32)$: segitiga kecil yang merapat ke pusat, seperti bayangan yang mendekati lampunya. Sedangkan $k = -1$ menghasilkan $A'(-1,-1)$, $B'(-3,-1)$, $C'(-1,-3)$: ukurannya persis sama, tetapi segitiganya kini berada di seberang pusat dan terbalik arah hadapnya. Tanda negatif bukan hiasan; ia memerintahkan titik untuk menyeberang ke sisi lain pusat. Inilah pula yang terjadi pada bayangan di kamera lubang jarum dan pada lensa: gambar terbalik karena sinar-sinarnya bersilangan di satu titik.

Satu hal yang sering luput: yang membesar $k$ kali adalah jarak ke pusat, bukan jarak antar-titik sembarang — meskipun akibatnya memang semua jarak ikut membesar $k$ kali. Dan titik pusat sendiri tidak pernah berpindah; ia adalah satu-satunya titik yang diam, seperti lampu senter yang tidak ikut membesar bersama bayangannya.

## Ketika pusatnya bukan titik asal

Soal yang membuat kelas terdiam biasanya berbunyi: titik $P(3,2)$ didilatasikan dengan pusat $(1,1)$ dan faktor skala 2. Tangan yang terbiasa mengalikan koordinat akan menulis $(6,4)$, dan itu keliru. Cara yang benar selalu kembali ke makna: ukur kedudukan titik *terhadap pusat*, kalikan kedudukan itu dengan $k$, lalu tambahkan kembali pusatnya.

Titik $P(3,2)$ berada 2 satuan ke kanan dan 1 satuan ke atas dari pusat $(1,1)$. Kedudukan relatifnya $(2,1)$ dikalikan 2 menjadi $(4,2)$. Tambahkan pusatnya: $(1+4,\ 1+2) = (5,3)$. Jadi bayangannya $P'(5,3)$, bukan $(6,4)$. Rumus umumnya tidak perlu dihafal sebagai mantra; ia hanya menuliskan tiga langkah itu:

$$P'(x',y') = \big(a + k(x-a),\ b + k(y-b)\big)$$

untuk pusat $(a,b)$. Dibaca dengan suara keras, rumus itu berkata: mulai dari pusat, lalu berjalan $k$ kali langkah semula. Murid yang bisa mengucapkan kalimat itu biasanya tidak lagi tertukar.

## Dilatasi yang kita pakai tanpa sadar

Begitu aturan senter ini dipahami, dilatasi muncul di mana-mana. Memperbesar foto di layar ponsel dengan dua jari adalah dilatasi yang pusatnya di antara kedua jari itu. Proyektor di kelas melemparkan gambar kecil di lensa menjadi gambar besar di layar, dan menggeser proyektor menjauhi layar memperbesar faktor skalanya. Peta dan denah adalah dilatasi yang menyusutkan dunia ke selembar kertas, dengan skala sebagai faktor $k$ yang sangat kecil. Bahkan bayangan kita sendiri di dinding, dari lampu di belakang, adalah dilatasi yang pusatnya lampu itu.

Karena itu, di kelas saya urutannya selalu gambar dulu, rumus kemudian: tarik garis dari pusat melewati titik-titik sudut, tandai bayangan pada jarak yang tepat, baru tulis koordinatnya. Garis-garis itu membuat faktor skala terlihat, bukan sekadar terhitung.

## Coba sendiri

Titik $P(4,2)$ didilatasikan dengan pusat $O(0,0)$ dan faktor skala $k = \tfrac32$. Di mana bayangannya, dan bagaimana kedudukannya terhadap titik asal dibandingkan titik semula?

Kedua koordinat dikalikan $\tfrac32$: $P' = \big(4 \times \tfrac32,\ 2 \times \tfrac32\big) = (6,3)$. Bayangannya terletak pada garis yang sama dari titik asal melalui $P$, tetapi satu setengah kali lebih jauh. Kalau faktor skalanya diganti $-\tfrac32$, bayangannya menjadi $(-6,-3)$: sama jauhnya, tetapi menyeberang ke sisi berlawanan.

Lain kali murid bertanya mengapa bayangan senter membesar, jangan buru-buru membuka rumus. Tanyakan dulu di mana titik pusatnya. Dari satu titik itulah seluruh gambar — yang membesar, menyusut, atau terbalik — bisa dijelaskan.
