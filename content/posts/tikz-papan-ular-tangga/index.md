---
title: "Papan Ular Tangga dengan TikZ: Polanya Bisa Dibaca"
date: 2026-12-01T14:30:00+07:00
draft: false
authors: ["Gunanto"]
description: "Menggambar papan ular tangga 10x10 dengan TikZ dan memakainya untuk membahas pola bilangan, peluang, dan petak yang bermakna di kelas matematika."
featuredImage: "featured-image.webp"
tags: ["TikZ", "LaTeX", "papan ular tangga", "pola bilangan", "peluang"]
categories: ["Matematika"]
math:
  enable: true
---

Ada satu permainan yang hampir semua murid saya kenal sebelum mereka tahu apa itu barisan bilangan: ular tangga. Anak-anak bisa memainkannya di kampung halaman mereka tanpa pernah menyadari bahwa papan itu sesungguhnya adalah peta bilangan yang tertata dengan aturan tertentu. Waktu saya tanya di kelas VII, "Petak nomor 12 itu di sebelah mana petak 11?" jawaban mereka ramai, tapi saat saya tunjukkan papan sungguhan, beberapa anak terdiam sejenak lalu berkata, "Lho, kok petaknya mutar?"

Mutar. Itu kata yang tepat. Penomoran papan ular tangga berjalan naik ke kanan di baris pertama, lalu berbalik arah di baris kedua, dan berbalik lagi di baris ketiga. Pola seperti ini dalam matematika kita kenal sebagai penomoran *boustrophedon* -- dari bahasa Yunani yang berarti "seperti jalan lembu saat membajak", maju lalu mundur, mundur lalu maju. Anak-anak yang sudah terbiasa dengan bidang koordinat biasanya menomori baris demi baris dengan arah yang sama. Papan ular tangga justru menolak kebiasaan itu. Justru di situlah daya tariknya.

![](papan-diagram.png)

*Papan ular tangga 10x10 yang digambar dengan TikZ. Tangga kuning menghubungkan petak 4 ke petak 25; ular merah menjatuhkan pemain dari petak 48 ke petak 16.*

## Kenapa papan ini pantas digambar serius

Saya jujur saja: menggambar papan ular tangga di papan tulis itu melelahkan. Seratus petak, garisnya harus lurus, nomor harus tertata. Kalau saya gambar asal-asalan, siswa justru belajar dari papan yang kacau. Maka papan ini masuk daftar gambar yang menurut saya wajib dibuat dengan TikZ dan disimpan: sekali digambar dengan benar, bisa saya pakai tahun demi tahun, untuk kelas mana pun.

Tapi ada alasan kedua yang lebih penting. TikZ memaksa saya jujur pada koordinat. Petak nomor 12 tidak bisa saya taruh seenaknya; dia harus benar-benar berada di kolom dan baris yang sesuai dengan aturan penomoran. Kalau aturannya saya tulis salah, nomornya langsung berantakan dan saya ketahuan. Gambar TikZ seperti ini seperti alat pemverifikasi aturan yang saya tulis.

Aturannya begini: baris paling bawah berisi 1 sampai 10 dari kiri ke kanan. Baris kedua berisi 11 sampai 20 dari kanan ke kiri. Baris ketiga kembali dari kiri ke kanan, dan seterusnya. Secara matematis, nomor pada kolom ke-$c$ dan baris ke-$r$ (keduanya mulai dari 0) adalah

$$
n = 10r + \begin{cases} c+1 & \text{jika } r \text{ genap} \\ 10-c & \text{jika } r \text{ ganjil} \end{cases}
$$

Rumus kecil ini ternyata menjadi bahan diskusi yang bagus di kelas. Anak-anak yang terbiasa dengan pertanyaan "bagian mana yang membedakan?" bisa melihat bahwa arah baris itulah yang memerlukan dua cabang.

## Bagian-bagian kode TikZ yang saya andalkan

Inti dari papan ini hanya tiga perintah utama. Pertama, kotak petak dengan grid:

```latex
\fill[boardcell] (0,0) rectangle (10,10);
\foreach \i in {0,...,10} {
  \draw[cellline] (\i,0) -- (\i,10);
  \draw[cellline] (0,\i) -- (10,\i);
}
```

Kedua, penomoran dengan rumus boustrophedon di atas, yang saya terjemahkan langsung ke dalam `\pgfmathtruncatemacro`:

```latex
\pgfmathtruncatemacro{\n}{\r*10
  + ifthenelse(mod(\r,2)==0, \c+1, 10-\c)}
```

Yang paling saya suka dari potongan ini adalah `ifthenelse`. Siswa yang lihat kode TikZ saya (saya sering menampilkan potongan kodenya di proyektor) langsung bisa membaca: kalau barisnya genap, nomornya naik; kalau ganjil, nomornya turun. Kode itu mengucapkan aturan dengan suara sendiri, bukan saya yang menjelaskan panjang lebar.

Ketiga, tangga dan ular. Tangga hanya dua garis paralel yang dihubungkan anak-anak tangga dengan `\foreach`, sedangkan ular saya buat dari kurva Bezier yang berkelok:

```latex
\draw[snkcol, line width=1.8pt]
  (7.6,4.5) .. controls (8.6,3.6) and (5.4,3.0) .. (4.5,1.7);
```

Kurva kontrol seperti ini adalah hal yang tidak bisa saya buat asal di kertas lipat. TikZ memberi dua titik kontrol, dan saya cukup memutar angkanya sampai kelokan ularnya terasa "berkelok tapi tidak nyasar". Anak-anak yang melihatnya biasanya langsung mengenali bentuknya sebagai ular, meski hanya garis dan satu kepala titik.

## Yang terjadi di kelas

Perencanaan awal saya memang sederhana: pakai papan ini sebagai media untuk diskusi peluang. Kalau kelereng kita lempar ke petak mana saja secara acak, peluang jatuh di petak yang punya tangga atau ular berapa? Tapi kelas punya rencana sendiri.

Salah seorang anak -- saya masih ingat wajahnya, dia yang biasanya paling awal selesai mengerjakan soal -- mengangkat tangan dan bertanya, "Pak, kalau kita di petak 47 terus dapat tangga ke 25, itu bagus atau jelek?" Saya bilang itu jelek, artinya mundur. Dia lanjut, "Kalau begitu tangga yang di petak 25 itu nanti, kalau kita maju ke sana, kita naik lagi ke 25 juga ya?" Dan di situ kelas mulai ramai dengan diskusi tentang tangga dan ular yang bertemu: bagian mana yang menang? Aturannya gimana kalau bisa dua-duanya?

Saya tidak punya jawaban formal untuk itu, karena papan yang saya gambar memang saya sengaja hanya kasih satu tangga dan satu ular. Tapi pertanyaan anak-anak itu menjadi pemicu diskusi paling hidup di hari itu. Anak-anak mulai mengusulkan posisi tangga dan ular sendiri: mereka mau tangga yang mendekat ke petak akhir supaya menang, tapi juga ular yang menjatuhkan pesaing. Saya jadi sadar bahwa papan yang digambar rapi itu bukan cuma media jawaban, tapi media untuk menimbulkan pertanyaan.

## Yang papan ini ajarkan tentang bilangan

Ada satu hal lagi yang saya perhatikan di kelas itu. Anak-anak yang terbiasa dengan papan ular tangga ternyata punya intuisi tentang perpindahan baris yang bagus. Mereka tahu bahwa dari petak 10, satu langkah berarti masuk baris kedua dan arahnya berbalik. Intuisi ini, kalau kita sadari, mirip dengan perhitungan modulo: nomor baris dari petak $n$ adalah $\lfloor (n-1)/10 \rfloor$, dan posisi di dalam barisnya adalah sisa pembagian $(n-1)$ dengan 10. Murid yang bisa menghitung petak 57 ada di baris mana saja, sebenarnya sedang berlatih pembagian dan sisa tanpa menyadarinya.

Untuk murid yang lebih maju, saya biasa menantang mereka dengan pertanyaan arah terbalik: kalau nomor petaknya 73, di kolom keberapa dia berada, dan arah barisnya bagaimana? Ini soal kecil, tapi latihan menalar dua langkah: hitung barisnya dulu, tentukan arahnya, baru posisinya. Langkah yang sama persis dengan kebiasaan menyelesaikan soal cerita yang baik -- baca, pilah, hitung.

## Penutup: papan yang bisa dibaca, bukan papan yang mengarang

Saya kadang merasa bahwa tugas guru matematika sebagian besar adalah menghindari gambar yang mengarang. Gambar papan asal-asalan itu mengarang: nomor tidak tertata, tangga menyambung petak yang salah, ular berkelok di mana saja. Anak-anak yang melihatnya tidak akan protes, tapi diam-diam mereka belajar dari gambar yang tidak jujur itu.

Papan ular tangga yang digambar dengan TikZ ini bukan cuma media permainan. Dia adalah gambar yang jujur pada aturannya: setiap petak di tempat yang benar, setiap tangga menghubungkan nomor yang benar, setiap ular berkelok mulai dan berakhir di nomor yang benar. Dan karena jujur itu, papan ini jadi bisa dibaca -- oleh saya, oleh murid saya, dan oleh siapa pun yang memakai berkas TikZ-nya untuk kebutuhan kelasnya sendiri.

> 📎 **Berkas TikZ lengkap:** [tikz-papan-ular-tangga.tex](tex/tikz-papan-ular-tangga.tex) -- siap kompilasi (butuh paket `tikz` dan `\usetikzlibrary{calc}`).