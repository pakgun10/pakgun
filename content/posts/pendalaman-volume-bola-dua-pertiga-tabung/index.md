---
weight: 1
title: "Dua Pertiga Tabung: Mengapa Volume Bola Empat Pertiga Pi r Kubik"
date: 2026-12-12T08:01:00+07:00
draft: false
authors: ["Gunanto"]
description: "Pendalaman volume bola: mengapa rumusnya empat pertiga pi r kubik, dilihat dari setengah bola yang ternyata sama dengan tabung dikurangi kerucut."
featuredImage: "featured-image.webp"
tags: ["Bola", "Volume", "Pendalaman", "Kelas IX"]
categories: ["Matematika"]

math:
  enable: true
---

Di antara semua rumus bangun ruang, volume bola adalah yang paling sering membuat murid saya berhenti menulis. Bukan karena hitungannya sulit, melainkan karena rumusnya tampak datang dari langit: ada $\pi$, ada pangkat tiga, lalu ada pecahan $\frac{4}{3}$ yang entah dari mana. Tabung mudah dibayangkan — luas alas kali tinggi. Kerucut masih bisa diterima — sepertiga tabung, dan kita pernah mengisinya dengan beras untuk membuktikan. Tetapi bola? Tidak ada alas, tidak ada tinggi, permukaannya melengkung ke segala arah.

Hari ini kita bedah pecahan $\frac{4}{3}$ itu. Kabar baiknya: kita tidak memerlukan alat baru. Cukup tabung dan kerucut yang sudah kita kenal, ditambah satu gagasan sederhana tentang irisan.

<!--more-->

## Mulai dari setengah bola

Ambil bola berjari-jari $r$, lalu belah tepat di tengahnya. Kita peroleh setengah bola — seperti mangkuk terbalik — dengan tinggi $r$ dan alas lingkaran berjari-jari $r$. Sekarang bayangkan dua bangun pendamping yang ukurannya sengaja disamakan: sebuah tabung berjari-jari $r$ dan tinggi $r$, serta sebuah kerucut berjari-jari $r$ dan tinggi $r$ yang puncaknya di bawah dan alasnya di atas.

Klaimnya begini: volume setengah bola sama dengan volume tabung dikurangi volume kerucut. Jika klaim ini benar, sisanya tinggal hitungan:

$$V_{\text{setengah bola}} = \pi r^2 \cdot r - \frac{1}{3}\pi r^2 \cdot r = \frac{2}{3}\pi r^3$$

Lalu bola utuh adalah dua kali lipatnya, yaitu $\frac{4}{3}\pi r^3$. Jadi seluruh misteri $\frac{4}{3}$ sebenarnya adalah dua kali $\frac{2}{3}$, dan $\frac{2}{3}$ itu adalah $1 - \frac{1}{3}$: satu tabung penuh dikurangi sepertiga kerucut. Pertanyaannya tinggal satu: mengapa setengah bola sama dengan tabung dikurangi kerucut?

## Iris setipis mungkin

Jawabannya terlihat kalau ketiga bangun itu kita iris mendatar pada ketinggian yang sama. Misalkan kita mengiris pada jarak $x$ dari alas. Pada setengah bola, irisan itu berbentuk lingkaran. Jari-jarinya bisa dicari dengan Pythagoras: titik pada permukaan bola berjarak $r$ dari pusat, dan ketinggiannya $x$, sehingga jari-jari irisan adalah $\sqrt{r^2 - x^2}$. Luas irisannya $\pi(r^2 - x^2)$.

Pada tabung, irisan di ketinggian mana pun selalu sama: lingkaran berjari-jari $r$, luasnya $\pi r^2$. Pada kerucut yang puncaknya di bawah, irisan pada ketinggian $x$ adalah lingkaran berjari-jari $x$ — karena kerucut melebar sebanding dengan ketinggiannya, dari nol di puncak sampai $r$ di atas. Luasnya $\pi x^2$.

Sekarang perhatikan: luas irisan tabung dikurangi luas irisan kerucut adalah $\pi r^2 - \pi x^2 = \pi(r^2 - x^2)$. Persis sama dengan luas irisan setengah bola, pada setiap ketinggian, tanpa kecuali. Di alas ($x = 0$) kerucut belum mengambil apa-apa dan irisan bola masih selebar tabung. Di puncak ($x = r$) kerucut mengambil seluruhnya dan irisan bola menyusut jadi titik. Di tengah-tengah, keduanya berkurang dengan laju yang persis sama.

## Tumpukan irisan yang sama luasnya

Di sinilah gagasan kuncinya, yang sering disebut prinsip Cavalieri: dua bangun yang irisannya sama luas pada setiap ketinggian pasti sama volumenya. Alasannya masuk akal untuk murid sekalipun — bayangkan setumpuk kartu atau setumpuk koin. Menggeser tumpukan itu menyamping tidak mengubah volumenya, karena setiap lapisan tetap sama. Volume hanyalah jumlah seluruh irisan tipisnya.

Maka setengah bola dan "tabung yang dikeruk kerucut" mempunyai volume yang sama, karena setiap irisan mendatarnya sama luas. Ini bukan pendekatan atau kira-kira; ini kesamaan yang tepat. Archimedes, lebih dari dua ribu tahun lalu, membuktikan hal yang sama dengan caranya sendiri dan begitu bangga pada hasilnya sampai-sampai ia meminta gambar bola di dalam tabung diukir di batu nisannya.

Ada bentuk lain dari hasil ini yang menurut saya lebih mudah diingat murid: bola utuh mengisi tepat dua pertiga tabung yang membungkusnya pas — tabung berjari-jari $r$ dan tinggi $2r$. Volume tabung pembungkus itu $2\pi r^3$, dan dua pertiganya adalah $\frac{4}{3}\pi r^3$. Jadi setiap kali melihat bola, bayangkan tabung pasnya, lalu ambil dua pertiganya.

## Contoh angka dan jebakan yang sering muncul

Misalkan sebuah bola berjari-jari 3 cm. Volumenya $\frac{4}{3} \times \pi \times 27 = 36\pi \approx 113{,}04 \text{ cm}^3$. Tabung pembungkusnya berjari-jari 3 cm dan tinggi 6 cm, volumenya $\pi \times 9 \times 6 = 54\pi \approx 169{,}65 \text{ cm}^3$. Memang $113{,}04$ adalah dua pertiga dari $169{,}65$ — murid bisa memeriksanya sendiri dengan kalkulator, dan pemeriksaan kecil seperti ini membuat rumus terasa masuk akal, bukan hafalan.

Dua jebakan yang paling sering saya temui: pertama, memakai diameter sebagai jari-jari. Karena $r$ dipangkatkan tiga, kesalahan ini membuat jawaban delapan kali terlalu besar — bukan dua kali. Kedua, tertukar dengan luas permukaan bola, $4\pi r^2$, yang tidak punya pecahan dan pangkatnya dua. Cara membedakannya: volume selalu berpangkat tiga karena mengukur isi, luas permukaan berpangkat dua karena mengukur kulit. Kalau murid ingat cerita tabung dikurangi kerucut, ia juga ingat bahwa $\frac{4}{3}$ itu milik volume.

## Kegiatan kecil: tuang dan buktikan

Kegiatan yang selalu berhasil di kelas saya sederhana saja. Siapkan bola plastik belah atau mangkuk setengah bola, tabung dan kerucut transparan yang jari-jari dan tingginya sama dengan jari-jari bola, lalu beras atau air. Isi kerucut sampai penuh, tuangkan ke dalam tabung, lalu isi setengah bola sampai penuh dan tuangkan juga. Tabung akan terisi tepat sampai bibirnya. Murid yang tadinya menganggap $\frac{4}{3}$ sebagai angka ajaib tiba-tiba melihatnya bekerja dengan tangan sendiri.

Rumus yang dipahami asalnya tidak mudah hilang. Murid boleh lupa bunyi persisnya, tetapi selama ia ingat setengah bola adalah tabung dikurangi kerucut, ia bisa menurunkan sendiri $\frac{4}{3}\pi r^3$ di kertas coretan. Dan menurut saya, itulah bedanya menghafal matematika dengan memilikinya.
